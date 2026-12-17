from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),

    # Categories (organize conditions)
    path("categories/", views.category_list, name="category_list"),
    path("categories/add/", views.category_create, name="category_create"),
    path("categories/<int:pk>/", views.category_detail, name="category_detail"),
    path("categories/<int:pk>/update/", views.category_update, name="category_update"),
    path("categories/<int:pk>/delete/", views.category_delete, name="category_delete"),

    # Conditions (health condition directory)
    path("conditions/", views.condition_list, name="condition_list"),
    path("conditions/add/", views.condition_create, name="condition_create"),
    path("conditions/<int:pk>/", views.condition_detail, name="condition_detail"),
    path("conditions/<int:pk>/update/", views.condition_update, name="condition_update"),
    path("conditions/<int:pk>/delete/", views.condition_delete, name="condition_delete"),
    # Authoritative sources for a condition
    path(
        "conditions/<int:condition_pk>/sources/add/",
        views.reference_create,
        name="reference_create",
    ),
    path("sources/<int:pk>/delete/", views.reference_delete, name="reference_delete"),

    # Organizations (where to get help / services)
    path("organizations/", views.organization_list, name="organization_list"),
    path("organizations/add/", views.organization_create, name="organization_create"),
    path("organizations/<int:pk>/", views.organization_detail, name="organization_detail"),
    path("organizations/<int:pk>/update/", views.organization_update, name="organization_update"),
    path("organizations/<int:pk>/delete/", views.organization_delete, name="organization_delete"),
]
