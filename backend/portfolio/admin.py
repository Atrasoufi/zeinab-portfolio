from django.contrib import admin

from .models import ContactMessage, Profile, Project, Skill


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('name_en', 'name_fa', 'email')
    search_fields = list_display


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category_en', 'category_fa')
    search_fields = list_display


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title_en', 'title_fa', 'status_en')
    search_fields = ('title_en', 'title_fa', 'id')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('sender_name', 'sender_email', 'created_at')
    search_fields = ('sender_name', 'sender_email', 'message')
    readonly_fields = ('sender_name', 'sender_email', 'message', 'created_at')
