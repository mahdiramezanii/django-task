from django.contrib import admin
from apps.categories.models import Category

# Register your models here.
@admin.register(Category)
class DocumentsAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'slug', 'description', 'parent', 'is_active', 'created_at', 'updated_at')
    
    search_fields = ('title', 'parent')
    
    list_filter = ('is_active', 'created_at', 'updated_at')