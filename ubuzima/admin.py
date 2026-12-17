from django.contrib import admin

from .models import Category, Condition, Organization, Reference

admin.site.register(Category)
admin.site.register(Condition)
admin.site.register(Organization)
admin.site.register(Reference)
