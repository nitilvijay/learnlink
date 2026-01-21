from django.contrib import admin
from .models import Subject, Topic, Resource


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'semester']
    list_filter = ['semester']
    search_fields = ['name', 'code']


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ['name', 'subject']
    list_filter = ['subject__semester', 'subject']
    search_fields = ['name']


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ['title', 'resource_type', 'topic', 'uploaded_by', 'upload_date', 'rating', 'is_important']
    list_filter = ['resource_type', 'is_important', 'upload_date', 'topic__subject__semester']
    search_fields = ['title', 'description']
    readonly_fields = ['upload_date']
