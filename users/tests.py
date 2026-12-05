from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .forms import UserRegistrationForm

PASSWORD = "elrkge23rgber@#$ejrgni45345werr3gbwergjoLWOE345JFNWbhwhbrg"

class UserRegistrationFormTest(TestCase):
    def test_duplicate_email_rejected(self):
        User.objects.create_user("other", email="test@example.com", password=PASSWORD)
        form = UserRegistrationForm(data={
            "username": "testuser",
            "email": "test@example.com",
            "password1": PASSWORD,
            "password2": PASSWORD,
        })
        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)

class RegisterViewTest(TestCase):
    def test_valid_post_creates_user_and_redirects_to_login(self):
        response = self.client.post(reverse("register"), {
            "username": "testuser",
            "email": "test@example.com",
            "password1": PASSWORD,
            "password2": PASSWORD,
        })
        self.assertRedirects(response, reverse("login"))
        self.assertTrue(User.objects.filter(username="testuser").exists())

class LoginProfileTest(TestCase):
    def test_login_success_redirects_to_profile(self):
        User.objects.create_user(username="testuser", password=PASSWORD)
        response = self.client.post(
            reverse("login"), {"username": "testuser", "password": PASSWORD}
        )
        self.assertRedirects(response, reverse("profile"))
        self.assertIn("_auth_user_id", self.client.session)