from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Profile, Project, Skill
from .serializers import (
    ContactMessageSerializer, ProfileSerializer, ProjectSerializer, SkillSerializer,
)


@api_view(['GET'])
def health(request):
    return Response({'status': 'ok'})


@api_view(['GET'])
def profile(request):
    current = Profile.objects.first()
    return Response(ProfileSerializer(current).data if current else {})


class SkillList(generics.ListAPIView):
    queryset = Skill.objects.order_by('pk')
    serializer_class = SkillSerializer


class ProjectList(generics.ListAPIView):
    queryset = Project.objects.order_by('pk')
    serializer_class = ProjectSerializer


class ContactCreate(generics.CreateAPIView):
    serializer_class = ContactMessageSerializer
    throttle_scope = 'contact'
