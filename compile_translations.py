"""Compile the Kinyarwanda .po catalogue into a .mo file without gettext.

Django looks for compiled catalogues in locale/<lang>/LC_MESSAGES/django.mo.
On this machine the gettext tools (msgfmt) are not installed, so this small
script writes the binary .mo file directly from the source .po file.

Usage:  python compile_translations.py 
"""

import ast
import struct
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def parse_po(path):
    """Return {msgid: msgstr} for a simple .po file (no plurals/fuzzy entries)."""
    catalog = {}
    msgid = msgstr = None
    state = None
    fuzzy = False

    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line.startswith("#"):
            fuzzy = fuzzy or "fuzzy" in line
            continue
        if not line:
            if msgid is not None and not fuzzy:
                catalog[msgid] = msgstr or ""
            msgid = msgstr = None
            state = None
            fuzzy = False
            continue
        if line.startswith("msgid "):
            msgid = ast.literal_eval(line[6:])
            state = "id"
        elif line.startswith("msgstr "):
            msgstr = ast.literal_eval(line[7:])
            state = "str"
        elif line.startswith('"') and line.endswith('"'):
            chunk = ast.literal_eval(line)
            if state == "id":
                msgid += chunk
            elif state == "str":
                msgstr += chunk

    if msgid is not None and not fuzzy:
        catalog[msgid] = msgstr or ""
    return catalog


def write_mo(catalog, target):
    """Write a little-endian GNU MO file."""
    entries = sorted(
        (key.encode("utf-8"), value.encode("utf-8"))
        for key, value in catalog.items()
        if value
    )
    count = len(entries)

    ids_blob = b""
    strs_blob = b""
    key_offsets = []  # (length, offset relative to ids_blob)
    value_offsets = []  # (length, offset relative to strs_blob)
    for key, value in entries:
        key_offsets.append((len(key), len(ids_blob)))
        value_offsets.append((len(value), len(strs_blob)))
        ids_blob += key + b"\0"
        strs_blob += value + b"\0"

    key_table_start = 28
    value_table_start = key_table_start + count * 8
    ids_start = value_table_start + count * 8
    strs_start = ids_start + len(ids_blob)

    # MO tables store absolute file offsets, not offsets into the blob.
    keys = [(length, ids_start + offset) for length, offset in key_offsets]
    values = [(length, strs_start + offset) for length, offset in value_offsets]

    header = struct.pack(
        "<7I",
        0x950412DE,  # magic
        0,  # format version
        count,
        key_table_start,
        value_table_start,
        0,  # hash table size
        0,  # hash table offset
    )
    key_table = b"".join(struct.pack("<2I", length, offset) for length, offset in keys)
    value_table = b"".join(
        struct.pack("<2I", length, offset) for length, offset in values
    )

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(header + key_table + value_table + ids_blob + strs_blob)
    return count


def main():
    for po_path in BASE_DIR.glob("locale/*/LC_MESSAGES/django.po"):
        mo_path = po_path.with_suffix(".mo")
        count = write_mo(parse_po(po_path), mo_path)
        print(f"Compiled {po_path.relative_to(BASE_DIR)} -> {mo_path.name} ({count} messages)")


if __name__ == "__main__":
    main()
