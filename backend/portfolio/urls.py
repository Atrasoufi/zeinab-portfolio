from django.urls import path

from . import views

urlpatterns = [
    path('health/', views.health, name='health'),
    path('profile/', views.profile, name='profile'),
    path('skills/', views.SkillList.as_view(), name='skill-list'),
    path('projects/', views.ProjectList.as_view(), name='project-list'),
    path('contact/', views.ContactCreate.as_view(), name='contact-create'),
]
