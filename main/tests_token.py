from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase


class MobileTokenTests(APITestCase):
    def setUp(self):
        self.owner = User.objects.create_superuser(
            username="mobile-owner", password="test-password"
        )
        self.visitor = User.objects.create_user(
            username="mobile-visitor", password="test-password"
        )
        self.projects = reverse("api:project-list")
        self.experiences = reverse("api:experience-list")
        self.login_url = reverse("api:api_token_auth")
        self.logout_url = reverse("api:api_logout")

    def login(self, username):
        response = self.client.post(self.login_url, {
            "username": username, "password": "test-password",
        }, format="json")
        self.assertEqual(response.status_code, 200)
        token = response.data["token"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        return token

    def test_public_reads_and_guest_write_denial(self):
        for url in [self.projects, self.experiences]:
            self.assertEqual(self.client.get(url).status_code, 200)
            self.assertEqual(self.client.post(url, {}, format="json").status_code, 401)

    def test_owner_token_can_create_and_logout_revokes_token(self):
        token = self.login(self.owner.username)
        response = self.client.post(self.projects, {
            "title": "Mobile project", "description": "Project from Flutter",
            "technology": "Flutter", "project_url": "https://example.com",
        }, format="json")
        self.assertEqual(response.status_code, 201)
        response = self.client.post(self.experiences, {
            "title": "Volunteer", "description": "Community work",
            "category": "volunteer", "ended_at": None, "thumbnail": None,
        }, format="json")
        self.assertEqual(response.status_code, 201)
        detail_url = reverse("api:experience-detail", args=[response.data["id"]])
        self.assertEqual(self.client.get(detail_url).status_code, 200)
        self.assertEqual(self.client.post(self.logout_url).status_code, 204)
        self.assertFalse(Token.objects.filter(key=token).exists())
        self.assertEqual(self.client.post(self.projects, {}, format="json").status_code, 401)

    def test_regular_user_token_does_not_bypass_permissions(self):
        self.login(self.visitor.username)
        self.assertEqual(self.client.post(self.projects, {}, format="json").status_code, 403)
        self.assertEqual(self.client.post(self.experiences, {}, format="json").status_code, 403)

    def test_wrong_password_and_invalid_token(self):
        response = self.client.post(self.login_url, {
            "username": self.owner.username, "password": "wrong",
        }, format="json")
        self.assertEqual(response.status_code, 400)
        self.client.credentials(HTTP_AUTHORIZATION="Token invalid")
        self.assertEqual(self.client.get(self.projects).status_code, 401)
