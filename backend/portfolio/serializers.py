from rest_framework import serializers

from .models import ContactMessage, Profile, Project, Skill


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = (
            'id', 'name_en', 'name_fa', 'short_name_en', 'short_name_fa',
            'role_en', 'role_fa', 'tagline_en', 'tagline_fa', 'bio_en', 'bio_fa',
            'location_en', 'location_fa', 'email', 'github_url', 'linkedin_url',
            'telegram_url',
        )


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = (
            'id', 'name', 'category_en', 'category_fa', 'description_en',
            'description_fa', 'focus_en', 'focus_fa',
        )


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = (
            'id', 'title_en', 'title_fa', 'short_desc_en', 'short_desc_fa',
            'status_en', 'status_fa', 'icon_type', 'tags', 'challenges_en',
            'challenges_fa', 'implementation_details_en',
            'implementation_details_fa', 'endpoints', 'github_url', 'live_url',
        )


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ('sender_name', 'sender_email', 'message', 'created_at')
        extra_kwargs = {
            'sender_name': {'write_only': True},
            'sender_email': {'write_only': True},
            'message': {'write_only': True},
        }
