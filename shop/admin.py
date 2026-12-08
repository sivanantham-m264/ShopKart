from django.contrib import admin

# Register your models here.
"""class CategoryAdmin(admin.ModelAdmin):
    list_display=('name', 'image', 'description')
    admin.site.register(Catagory,CategoryAdmin)"""
from .models import *
admin.site.register(Catagory)
admin.site.register(Product)
 