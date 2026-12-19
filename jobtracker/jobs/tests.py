from django.contrib.auth.models import User
from django.test import TestCase

from .models import Job


class JobTests(TestCase):
    def setUp(self):
        self.asha = User.objects.create_user("asha", password="pass-12345")
        self.ravi = User.objects.create_user("ravi", password="pass-12345")
        self.job = Job.objects.create(
            user=self.asha, company="Acme", role="Developer", applied_on="2026-12-01"
        )

    def test_login_required(self):
        self.assertEqual(self.client.get("/").status_code, 302)

    def test_add_job(self):
        self.client.login(username="asha", password="pass-12345")
        data = {"company": "Globex", "role": "Intern", "status": "applied", "applied_on": "2026-12-02"}
        self.client.post("/add/", data)
        self.assertEqual(Job.objects.filter(user=self.asha).count(), 2)

    def test_cannot_edit_others_job(self):
        self.client.login(username="ravi", password="pass-12345")
        self.assertEqual(self.client.get(f"/{self.job.pk}/edit/").status_code, 404)

    def test_api_shows_only_own_jobs(self):
        self.client.login(username="ravi", password="pass-12345")
        self.assertEqual(self.client.get("/api/jobs/").json(), [])
