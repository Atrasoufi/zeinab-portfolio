from django.db import models


class Profile(models.Model):
    name_en = models.CharField(max_length=150)
    name_fa = models.CharField(max_length=150)
    short_name_en = models.CharField(max_length=100)
    short_name_fa = models.CharField(max_length=100)
    role_en = models.CharField(max_length=150)
    role_fa = models.CharField(max_length=150)
    tagline_en = models.CharField(max_length=255)
    tagline_fa = models.CharField(max_length=255)
    bio_en = models.TextField()
    bio_fa = models.TextField()
    location_en = models.CharField(max_length=150)
    location_fa = models.CharField(max_length=150)
    email = models.EmailField()
    github_url = models.URLField()
    linkedin_url = models.URLField(blank=True)
    telegram_url = models.URLField(blank=True)

    def __str__(self):
        return self.name_en


class Skill(models.Model):
    name = models.CharField(max_length=100)
    category_en = models.CharField(max_length=150)
    category_fa = models.CharField(max_length=150)
    description_en = models.TextField()
    description_fa = models.TextField()
    focus_en = models.TextField()
    focus_fa = models.TextField()

    def __str__(self):
        return self.name


class Project(models.Model):
    id = models.SlugField(primary_key=True, max_length=100)
    title_en = models.CharField(max_length=200)
    title_fa = models.CharField(max_length=200)
    short_desc_en = models.TextField()
    short_desc_fa = models.TextField()
    status_en = models.CharField(max_length=50, choices=[
        ('Active', 'Active'),
        ('Architectural Case Study', 'Architectural Case Study'),
        ('Technical Exploration', 'Technical Exploration'),
    ])
    status_fa = models.CharField(max_length=100)
    icon_type = models.CharField(max_length=20, choices=[
        ('butterfly', 'Butterfly'), ('cart', 'Cart'), ('chat', 'Chat'),
    ])
    tags = models.JSONField(default=list, blank=True)
    challenges_en = models.JSONField(default=list, blank=True)
    challenges_fa = models.JSONField(default=list, blank=True)
    implementation_details_en = models.JSONField(default=list, blank=True)
    implementation_details_fa = models.JSONField(default=list, blank=True)
    endpoints = models.JSONField(default=list, blank=True,
                                 help_text='List of objects with method, path, desc, descFa')
    github_url = models.URLField()
    live_url = models.URLField(blank=True)

    def __str__(self):
        return self.title_en


class ContactMessage(models.Model):
    sender_name = models.CharField(max_length=150)
    sender_email = models.EmailField()
    message = models.TextField(max_length=5000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.sender_name
