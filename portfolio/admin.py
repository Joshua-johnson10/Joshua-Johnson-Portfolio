from django.contrib import admin
from .models import Project

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'order', 'featured']
    list_filter = ['category', 'featured']
    search_fields = ['title', 'summary']
    prepopulated_fields = {'slug': ('title',)}

admin.site.site_header = 'Joshua Johnson · Portfolio'
admin.site.site_title = 'Portfolio administration'
