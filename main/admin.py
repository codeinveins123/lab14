
from django.contrib import admin
from .models import Client, Category, Product

admin.site.register(Client)
admin.site.register(Category)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}

