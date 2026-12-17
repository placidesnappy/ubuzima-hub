# Ubuzima Hub

A Django project and application built from the **Ubuzima Hub** description in `../ubuzimahub.pdf`.
It lives in its own folder so the original learning project (`myproject` / `myapp`) stays untouched.

The site is an **educational health-information hub**: it explains conditions in a clear structure,
shows authoritative sources, and points people toward legitimate organizations. It does not diagnose,
treat or replace advice from a qualified healthcare professional.

## What is included

### Health information

- **Category → Condition** (one-to-many) and **Organization ↔ Condition** (many-to-many).
- A searchable, filterable condition directory (`Q()` search plus category filter).
- Ten structured guide sections: quick overview, symptoms, causes, risk factors, effects and
  complications, prevention, misconceptions & facts, deeper understanding, when to seek
  professional help, and sources.
- A `Reference` model for authoritative sources (WHO, CDC, ministries of health, etc.) linked to
  each condition.
- Richer organization records: country, location, website, phone, description, services offered
  and linked conditions.

### Bilingual interface and content (English / Kinyarwanda)

- Django i18n with `LocaleMiddleware`, a `set_language` endpoint and EN/RW buttons in the navbar.
- All interface text is translated through `locale/rw/LC_MESSAGES/django.po`.
- Condition, category and organization text also switches language: editors add Kinyarwanda
  versions in a JSON field, e.g.

  ```json
  {"rw": {"name": "Malariya", "summary": "Indwara iterwa na parasite..."}}
  ```

  The `content_tags.tr` template filter selects the Kinyarwanda value when that language is
  active and falls back to the original English otherwise. Search also checks the Kinyarwanda
  JSON values.

### Interface

- A modern health-dashboard design in `ubuzima/static/ubuzima/style.css`: responsive navigation,
  hero, stat cards, category tiles, condition cards, a sticky detail sidebar, accessible forms,
  tables and a consistent disclaimer.
- Shared `base.html` with blocks, a language switcher, and the educational-only notice in the
  footer.

### Learning scope

The basics still use what was practised in `myapp`: function-based views, `render`, `redirect`,
`get_object_or_404`, `ModelForm`, `save(commit=False)` + `save_m2m()`, `select_related`, URL names,
`include()`, SQLite, admin and `TestCase`. The added i18n, JSON translations, custom template filter
and static design system go a step further, as requested. Quizzes, streaks, achievements and
rankings remain future stages, as the PDF itself describes.

## Run it

```bash
cd ubuzima_hub
../venv/bin/python manage.py migrate
../venv/bin/python seed_data.py
../venv/bin/python manage.py test
../venv/bin/python manage.py runserver
```

Open http://127.0.0.1:8000/ . Use the **EN / RW** buttons to switch language. Create a superuser
with `createsuperuser` to edit content in `/admin/`, or use the Add/Edit buttons on the site.

If you change any `{% trans %}` strings in templates, update `locale/rw/LC_MESSAGES/django.po`
and then rebuild the compiled catalogue:

```bash
../venv/bin/python compile_translations.py
```

`gettext` tools are not installed in this environment, so `compile_translations.py` writes the
`.mo` file directly from the `.po` source.

## Seed data

`seed_data.py` is safe to rerun and currently loads:

- 4 categories (infectious, respiratory, chronic, digestive),
- 8 bilingual condition guides (malaria, flu, asthma, hypertension, type 2 diabetes, diarrhoea,
  tuberculosis and COVID-19), each with 2 sources,
- 4 organizations (Rwanda Ministry of Health, Rwanda Biomedical Centre, WHO and UNICEF Rwanda).

Rerunning it refreshes those seeded records rather than duplicating them.

## Structure

```
ubuzima_hub/
├── manage.py
├── requirements.txt
├── seed_data.py                    # bilingual example content
├── compile_translations.py         # .po -> .mo without gettext
├── db.sqlite3
├── locale/rw/LC_MESSAGES/          # Kinyarwanda catalogue
├── ubuzima_project/                # settings, urls, wsgi, asgi
└── ubuzima/                        # the Ubuzima Hub application
    ├── models.py                   # Category, Condition, Reference, Organization
    ├── forms.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    ├── tests.py
    ├── templatetags/content_tags.py
    ├── static/ubuzima/style.css
    ├── migrations/
    └── templates/ubuzima/
```
