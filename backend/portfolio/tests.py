from django.core.cache import cache
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import ContactMessage, Profile, Project, Skill


class PortfolioAPITests(APITestCase):
    def setUp(self):
        cache.clear()
        self.profile = Profile.objects.create(
            name_en='Ada Example', name_fa='آدا', short_name_en='Ada',
            short_name_fa='آدا', role_en='Engineer', role_fa='مهندس',
            tagline_en='Builds things', tagline_fa='سازنده', bio_en='Bio',
            bio_fa='زندگی‌نامه', location_en='London', location_fa='لندن',
            email='ada@example.com', github_url='https://github.com/ada',
        )
        self.skill = Skill.objects.create(
            name='Django', category_en='Backend', category_fa='بک‌اند',
            description_en='Web framework', description_fa='چارچوب',
            focus_en='APIs', focus_fa='رابط‌ها',
        )
        self.project = Project.objects.create(
            id='sample-project', title_en='Sample', title_fa='نمونه',
            short_desc_en='Description', short_desc_fa='توضیح',
            status_en='Active', status_fa='فعال', icon_type='chat',
            github_url='https://github.com/example/project',
        )

    def test_health_endpoint(self):
        response = self.client.get(reverse('health'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json(), {'status': 'ok'})

    def test_profile_endpoint_returns_first_profile_or_empty_object(self):
        response = self.client.get(reverse('profile'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name_en'], self.profile.name_en)
        self.assertIn('id', response.data)
        Profile.objects.all().delete()
        self.assertEqual(self.client.get(reverse('profile')).data, {})

    def test_skills_endpoint_returns_serialized_list(self):
        response = self.client.get(reverse('skill-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['name'], self.skill.name)

    def test_projects_endpoint_returns_serialized_list(self):
        response = self.client.get(reverse('project-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data[0]['id'], self.project.pk)
        self.assertEqual(response.data[0]['title_en'], self.project.title_en)

    def test_contact_create_is_write_only_and_private(self):
        payload = {
            'sender_name': 'Visitor', 'sender_email': 'visitor@example.com',
            'message': 'Please contact me.',
        }
        response = self.client.post(reverse('contact-create'), payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(set(response.data), {'created_at'})
        self.assertNotIn('sender_name', response.data)
        self.assertNotIn('sender_email', response.data)
        self.assertNotIn('message', response.data)
        saved = ContactMessage.objects.get()
        self.assertEqual(saved.sender_name, payload['sender_name'])
        self.assertEqual(saved.sender_email, payload['sender_email'])
        self.assertEqual(saved.message, payload['message'])

    def test_contact_validation_returns_400(self):
        for payload in (
            {'sender_email': 'visitor@example.com', 'message': 'Hello'},
            {'sender_name': 'Visitor', 'sender_email': 'not-an-email', 'message': 'Hello'},
            {'sender_name': 'Visitor', 'sender_email': 'visitor@example.com', 'message': ''},
        ):
            with self.subTest(payload=payload):
                response = self.client.post(reverse('contact-create'), payload, format='json')
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_contact_rejects_get(self):
        response = self.client.get(reverse('contact-create'))
        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)

    def test_contact_messages_are_newest_first(self):
        older = ContactMessage.objects.create(
            sender_name='Old', sender_email='old@example.com', message='Old message',
        )
        newer = ContactMessage.objects.create(
            sender_name='New', sender_email='new@example.com', message='New message',
        )
        self.assertEqual(list(ContactMessage.objects.all()), [newer, older])

    def test_contact_throttle_returns_429_after_configured_limit(self):
        cache.clear()
        payload = {
            'sender_name': 'Visitor', 'sender_email': 'visitor@example.com',
            'message': 'Hello',
        }
        for _ in range(5):
            self.assertEqual(
                self.client.post(reverse('contact-create'), payload, format='json').status_code,
                status.HTTP_201_CREATED,
            )
        self.assertEqual(
            self.client.post(reverse('contact-create'), payload, format='json').status_code,
            status.HTTP_429_TOO_MANY_REQUESTS,
        )
        cache.clear()
