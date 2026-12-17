
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.translation import get_language

from .forms import CategoryForm, ConditionForm, OrganizationForm, ReferenceForm
from .models import Category, Condition, Organization, Reference


# ============================================================
# HOME PAGE
# ============================================================

def home(request):
    context = {
        "condition_count": Condition.objects.count(),
        "category_count": Category.objects.count(),
        "organization_count": Organization.objects.count(),
        "reference_count": Reference.objects.count(),

        # Newest conditions first
        "recent_conditions": Condition.objects.select_related(
            "category"
        ).order_by("-created_at")[:6],

        "categories": Category.objects.all()[:8],
        "organizations": Organization.objects.all()[:3],
    }

    return render(request, "ubuzima/home.html", context)


# ============================================================
# CATEGORY FUNCTIONS
# One-to-Many: Category -> Conditions
# ============================================================

def category_list(request):
    categories = Category.objects.all()

    return render(
        request,
        "ubuzima/category_list.html",
        {"categories": categories}
    )


def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)

    conditions = category.conditions.select_related("category")

    context = {
        "category": category,
        "conditions": conditions,
    }

    return render(request, "ubuzima/category_detail.html", context)


def category_create(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("category_list")

    else:
        form = CategoryForm()

    return render(
        request,
        "ubuzima/category_form.html",
        {"form": form, "action": "Create"}
    )


def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == "POST":
        form = CategoryForm(request.POST, instance=category)

        if form.is_valid():
            form.save()
            return redirect("category_detail", pk=category.pk)

    else:
        form = CategoryForm(instance=category)

    context = {
        "form": form,
        "action": "Update",
        "category": category,
    }

    return render(request, "ubuzima/category_form.html", context)


def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == "POST":
        category.delete()
        return redirect("category_list")

    return render(
        request,
        "ubuzima/category_delete.html",
        {"category": category}
    )


# ============================================================
# CONDITION FUNCTIONS
# List, Search and Category Filtering
# ============================================================

def condition_list(request):

    # Load conditions together with their categories
    conditions = Condition.objects.select_related("category")

    query = request.GET.get("q", "").strip()
    category_id = request.GET.get("category", "")

    # Detect the currently selected language
    language = (get_language() or "en").lower().split("-")[0]

    if query:

        # Search original English content
        matches = (
            Q(name__icontains=query)
            | Q(summary__icontains=query)
            | Q(symptoms__icontains=query)
        )

        # Search Kinyarwanda or French translations
        if language in ("rw", "fr"):

            matches |= Q(
                **{
                    f"translations__{language}__name__icontains": query
                }
            )

            matches |= Q(
                **{
                    f"translations__{language}__summary__icontains": query
                }
            )

            matches |= Q(
                **{
                    f"translations__{language}__symptoms__icontains": query
                }
            )

        # Apply the search results
        conditions = conditions.filter(matches)

    # Filter conditions by selected category
    if category_id.isdigit():
        conditions = conditions.filter(
            category_id=int(category_id)
        )

    context = {
        "conditions": conditions,
        "categories": Category.objects.all(),
        "query": query,
        "category_id": category_id,
        "selected_category": category_id,
    }

    return render(
        request,
        "ubuzima/condition_list.html",
        context
    )


def condition_detail(request, pk):

    condition = get_object_or_404(
        Condition.objects.select_related("category"),
        pk=pk
    )

    context = {
        "condition": condition,

        # Organizations providing services related to this condition
        "organizations": condition.organizations.all(),

        # Authoritative references for this condition
        "references": condition.reference_list.all(),
    }

    return render(
        request,
        "ubuzima/condition_detail.html",
        context
    )


def condition_create(request):

    if request.method == "POST":
        form = ConditionForm(request.POST)

        if form.is_valid():
            condition = form.save()

            return redirect(
                "condition_detail",
                pk=condition.pk
            )

    else:
        form = ConditionForm()

    return render(
        request,
        "ubuzima/condition_form.html",
        {"form": form, "action": "Add"}
    )


def condition_update(request, pk):

    condition = get_object_or_404(Condition, pk=pk)

    if request.method == "POST":
        form = ConditionForm(
            request.POST,
            instance=condition
        )

        if form.is_valid():
            form.save()

            return redirect(
                "condition_detail",
                pk=condition.pk
            )

    else:
        form = ConditionForm(instance=condition)

    context = {
        "form": form,
        "action": "Update",
        "condition": condition,
    }

    return render(
        request,
        "ubuzima/condition_form.html",
        context
    )


def condition_delete(request, pk):

    condition = get_object_or_404(Condition, pk=pk)

    if request.method == "POST":

        # Remember category before deleting the condition
        category_id = condition.category.pk

        condition.delete()

        return redirect(
            "category_detail",
            pk=category_id
        )

    return render(
        request,
        "ubuzima/condition_delete.html",
        {"condition": condition}
    )


# ============================================================
# REFERENCE FUNCTIONS
# Authoritative sources for health conditions
# ============================================================

def reference_create(request, condition_pk):

    condition = get_object_or_404(
        Condition,
        pk=condition_pk
    )

    if request.method == "POST":
        form = ReferenceForm(request.POST)

        if form.is_valid():

            reference = form.save(commit=False)

            # Connect reference to the condition
            reference.condition = condition

            reference.save()

            return redirect(
                "condition_detail",
                pk=condition.pk
            )

    else:
        form = ReferenceForm()

    context = {
        "form": form,
        "condition": condition,
    }

    return render(
        request,
        "ubuzima/reference_form.html",
        context
    )


def reference_delete(request, pk):

    reference = get_object_or_404(
        Reference,
        pk=pk
    )

    if request.method == "POST":

        # Remember the condition before deleting
        condition_id = reference.condition.pk

        reference.delete()

        return redirect(
            "condition_detail",
            pk=condition_id
        )

    return render(
        request,
        "ubuzima/reference_delete.html",
        {"reference": reference}
    )


# ============================================================
# ORGANIZATION FUNCTIONS
# Many-to-Many: Organization <-> Condition
# ============================================================

def organization_list(request):

    organizations = Organization.objects.all()

    return render(
        request,
        "ubuzima/organization_list.html",
        {"organizations": organizations}
    )


def organization_detail(request, pk):

    organization = get_object_or_404(
        Organization,
        pk=pk
    )

    conditions = organization.conditions.select_related(
        "category"
    )

    context = {
        "organization": organization,
        "conditions": conditions,
    }

    return render(
        request,
        "ubuzima/organization_detail.html",
        context
    )


def organization_create(request):

    if request.method == "POST":
        form = OrganizationForm(request.POST)

        if form.is_valid():

            organization = form.save(commit=False)

            organization.save()

            # Save selected conditions in the Many-to-Many relationship
            form.save_m2m()

            return redirect(
                "organization_detail",
                pk=organization.pk
            )

    else:
        form = OrganizationForm()

    return render(
        request,
        "ubuzima/organization_form.html",
        {"form": form, "action": "Add"}
    )


def organization_update(request, pk):

    organization = get_object_or_404(
        Organization,
        pk=pk
    )

    if request.method == "POST":
        form = OrganizationForm(
            request.POST,
            instance=organization
        )

        if form.is_valid():

            form.save()

            return redirect(
                "organization_detail",
                pk=organization.pk
            )

    else:
        form = OrganizationForm(instance=organization)

    context = {
        "form": form,
        "action": "Update",
        "organization": organization,
    }

    return render(
        request,
        "ubuzima/organization_form.html",
        context
    )


def organization_delete(request, pk):

    organization = get_object_or_404(
        Organization,
        pk=pk
    )

    if request.method == "POST":

        organization.delete()

        return redirect("organization_list")

    return render(
        request,
        "ubuzima/organization_delete.html",
        {"organization": organization}
    )
