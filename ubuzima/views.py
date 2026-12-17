from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.translation import get_language

from .forms import CategoryForm, ConditionForm, OrganizationForm, ReferenceForm
from .models import Category, Condition, Organization, Reference


def home(request):
    context = {
        "condition_count": Condition.objects.count(),
        "category_count": Category.objects.count(),
        "organization_count": Organization.objects.count(),
        "reference_count": Reference.objects.count(),
        # newest conditions first, for the "Recently added" panel
        "recent_conditions": Condition.objects.select_related("category").order_by(
            "-created_at"
        )[:6],
        "categories": Category.objects.all()[:8],
        "organizations": Organization.objects.all()[:3],
    }
    return render(request, "ubuzima/home.html", context)


# One-to-Many: Category -> Conditions
def category_list(request):
    categories = Category.objects.all()
    return render(request, "ubuzima/category_list.html", {"categories": categories})


def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    conditions = category.conditions.select_related("category")  # reverse access
    context = {"category": category, "conditions": conditions}
    return render(request, "ubuzima/category_detail.html", context)


def category_create(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("category_list")
    else:
        form = CategoryForm()
    return render(request, "ubuzima/category_form.html", {"form": form, "action": "Create"})


def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == "POST":
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect("category_detail", pk=category.pk)
    else:
        form = CategoryForm(instance=category)
    context = {"form": form, "action": "Update", "category": category}
    return render(request, "ubuzima/category_form.html", context)


def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == "POST":
        category.delete()
        return redirect("category_list")
    return render(request, "ubuzima/category_delete.html", {"category": category})


# Condition directory: list, search and filtering
def condition_list(request):
    # select_related("category") loads each condition's category in one query
    conditions = Condition.objects.select_related("category")

    query = request.GET.get("q", "").strip()
    category_id = request.GET.get("category", "")

    if query:
        # Q() gives an OR: match the name OR the overview OR the symptoms
        matches = (
            Q(name__icontains=query)
            | Q(summary__icontains=query)
            | Q(symptoms__icontains=query)
        )
        if (get_language() or "").lower().startswith("rw"):
            # Also search the Kinyarwanda values stored in the JSON field
            matches |= Q(translations__rw__name__icontains=query)
            matches |= Q(translations__rw__summary__icontains=query)
        conditions = conditions.filter(matches)
    if category_id.isdigit():
        conditions = conditions.filter(category_id=int(category_id))

    context = {
        "conditions": conditions,
        "categories": Category.objects.all(),
        "query": query,
        "category_id": category_id,
        "selected_category": category_id,  # used by the template filter dropdown
    }
    return render(request, "ubuzima/condition_list.html", context)


def condition_detail(request, pk):
    condition = get_object_or_404(
        Condition.objects.select_related("category"), pk=pk
    )
    context = {
        "condition": condition,
        # reverse relations: links to services and to authoritative sources
        "organizations": condition.organizations.all(),
        "references": condition.reference_list.all(),
    }
    return render(request, "ubuzima/condition_detail.html", context)


def condition_create(request):
    if request.method == "POST":
        form = ConditionForm(request.POST)
        if form.is_valid():
            condition = form.save()
            return redirect("condition_detail", pk=condition.pk)
    else:
        form = ConditionForm()
    return render(
        request, "ubuzima/condition_form.html", {"form": form, "action": "Add"}
    )


def condition_update(request, pk):
    condition = get_object_or_404(Condition, pk=pk)
    if request.method == "POST":
        form = ConditionForm(request.POST, instance=condition)
        if form.is_valid():
            form.save()
            return redirect("condition_detail", pk=condition.pk)
    else:
        form = ConditionForm(instance=condition)
    context = {"form": form, "action": "Update", "condition": condition}
    return render(request, "ubuzima/condition_form.html", context)


def condition_delete(request, pk):
    condition = get_object_or_404(Condition, pk=pk)
    if request.method == "POST":
        category_id = condition.category.pk  # remember before deleting
        condition.delete()
        return redirect("category_detail", pk=category_id)
    return render(request, "ubuzima/condition_delete.html", {"condition": condition})


# Authoritative sources for a condition
def reference_create(request, condition_pk):
    condition = get_object_or_404(Condition, pk=condition_pk)
    if request.method == "POST":
        form = ReferenceForm(request.POST)
        if form.is_valid():
            reference = form.save(commit=False)
            reference.condition = condition  # set the foreign key from the URL
            reference.save()
            return redirect("condition_detail", pk=condition.pk)
    else:
        form = ReferenceForm()
    context = {"form": form, "condition": condition}
    return render(request, "ubuzima/reference_form.html", context)


def reference_delete(request, pk):
    reference = get_object_or_404(Reference, pk=pk)
    if request.method == "POST":
        condition_id = reference.condition.pk
        reference.delete()
        return redirect("condition_detail", pk=condition_id)
    return render(request, "ubuzima/reference_delete.html", {"reference": reference})


# Many-to-Many: Organization <-> Condition
def organization_list(request):
    organizations = Organization.objects.all()
    return render(
        request, "ubuzima/organization_list.html", {"organizations": organizations}
    )


def organization_detail(request, pk):
    organization = get_object_or_404(Organization, pk=pk)
    conditions = organization.conditions.select_related("category")  # reverse side
    context = {"organization": organization, "conditions": conditions}
    return render(request, "ubuzima/organization_detail.html", context)


def organization_create(request):
    if request.method == "POST":
        form = OrganizationForm(request.POST)
        if form.is_valid():
            organization = form.save(commit=False)  # not saved yet
            organization.save()
            form.save_m2m()  # now save the ticked conditions
            return redirect("organization_detail", pk=organization.pk)
    else:
        form = OrganizationForm()
    return render(
        request, "ubuzima/organization_form.html", {"form": form, "action": "Add"}
    )


def organization_update(request, pk):
    organization = get_object_or_404(Organization, pk=pk)
    if request.method == "POST":
        form = OrganizationForm(request.POST, instance=organization)
        if form.is_valid():
            form.save()  # also updates the many-to-many selections
            return redirect("organization_detail", pk=organization.pk)
    else:
        form = OrganizationForm(instance=organization)
    context = {"form": form, "action": "Update", "organization": organization}
    return render(request, "ubuzima/organization_form.html", context)


def organization_delete(request, pk):
    organization = get_object_or_404(Organization, pk=pk)
    if request.method == "POST":
        organization.delete()
        return redirect("organization_list")
    return render(
        request, "ubuzima/organization_delete.html", {"organization": organization}
    )
