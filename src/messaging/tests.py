# TestCase gives each test a fresh, empty test database, separate from your real one
from django.test import TestCase
# reverse builds a web address from a URL name, such as "inbox"
from django.urls import reverse

from accounts.models import User

from .models import Message, Thread


class MessagingAccessTests(TestCase):

    # setUp runs before EVERY test, so each test starts with the same data
    def setUp(self):
        # create_user hashes the password the same way real sign ups do
        self.patient = User.objects.create_user(
            username="pat1", password="testpass123", role=User.Role.PATIENT
        )
        self.other_patient = User.objects.create_user(
            username="pat2", password="testpass123", role=User.Role.PATIENT
        )
        self.staff = User.objects.create_user(
            username="staff1", password="testpass123", role=User.Role.STAFF
        )

        # One conversation that belongs to pat1
        self.thread = Thread.objects.create(patient=self.patient, subject="Refill question")
        Message.objects.create(thread=self.thread, sender=self.patient, body="Hello from pat1")

        # Web address of that conversation, for example /portal/messages/1/
        self.thread_url = reverse("thread_detail", args=[self.thread.pk])

    # Every test name starts with test_ so Django knows to run it

    def test_logged_out_user_is_sent_to_login(self):
        # self.client is a fake browser that lives inside the test
        response = self.client.get(reverse("inbox"))
        # 302 means redirect
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_patient_can_view_own_thread(self):
        self.client.login(username="pat1", password="testpass123")
        response = self.client.get(self.thread_url)
        self.assertEqual(response.status_code, 200)
        # assertContains checks that this text shows up on the page
        self.assertContains(response, "Hello from pat1")

    def test_patient_cannot_view_another_patients_thread(self):
        # The most important test: pat2 must not read pat1's messages
        self.client.login(username="pat2", password="testpass123")
        response = self.client.get(self.thread_url)
        self.assertEqual(response.status_code, 404)

    def test_patient_inbox_shows_only_own_threads(self):
        self.client.login(username="pat2", password="testpass123")
        response = self.client.get(reverse("inbox"))
        self.assertNotContains(response, "Refill question")

    def test_staff_can_view_any_thread(self):
        self.client.login(username="staff1", password="testpass123")
        response = self.client.get(self.thread_url)
        self.assertEqual(response.status_code, 200)

    def test_patient_can_start_new_thread(self):
        self.client.login(username="pat1", password="testpass123")
        # post sends a form, the same as clicking Send Message
        response = self.client.post(
            reverse("new_thread"),
            {"subject": "Billing question", "body": "I have a question about my bill."},
        )
        # A successful send redirects to the new conversation
        self.assertEqual(response.status_code, 302)
        # The database should now hold 2 threads: the one from setUp plus this one
        self.assertEqual(Thread.objects.count(), 2)

    def test_empty_message_is_rejected(self):
        self.client.login(username="pat1", password="testpass123")
        response = self.client.post(reverse("new_thread"), {"subject": "", "body": ""})
        # 200 means the form page came back with errors, not a redirect
        self.assertEqual(response.status_code, 200)
        # Nothing new was saved
        self.assertEqual(Thread.objects.count(), 1)

    def test_staff_cannot_start_new_thread(self):
        self.client.login(username="staff1", password="testpass123")
        self.client.post(
            reverse("new_thread"),
            {"subject": "Staff thread", "body": "This should not be saved."},
        )
        self.assertEqual(Thread.objects.count(), 1)

    def test_staff_reply_is_saved(self):
        self.client.login(username="staff1", password="testpass123")
        self.client.post(self.thread_url, {"body": "Your refill is ready."})
        # The thread should now have 2 messages: the patient's and the staff reply
        self.assertEqual(self.thread.messages.count(), 2)