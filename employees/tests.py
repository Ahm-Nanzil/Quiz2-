from django.urls import reverse
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token

class SummaryTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='test', password='test123')
        self.token, _ = Token.objects.get_or_create(user=self.user)

    def test_health(self):
        url = reverse('health')
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json().get('status'), 'ok')
