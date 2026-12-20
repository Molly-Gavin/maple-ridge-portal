# settings.AUTH_USER_MODEL points to our custom User in accounts/models.py
from django.conf import settings
from django.db import models


# A Thread is one conversation, like an email chain with one subject
class Thread(models.Model):
    # The patient this conversation belongs to
    # ForeignKey means "connected to one row in another table"
    # CASCADE means if the patient is deleted, their threads are deleted too
    patient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="threads",
    )
    subject = models.CharField(max_length=200)

    # auto_now_add fills in the time once, when the thread is created
    created_at = models.DateTimeField(auto_now_add=True)

    # auto_now updates the time every time the thread is saved
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        # Newest activity first; the minus sign means "reverse order"
        ordering = ["-updated_at"]

    def __str__(self):
        return f"{self.subject} ({self.patient.username})"


# A Message is one note inside a thread
class Message(models.Model):
    # related_name="messages" lets us write thread.messages.all() later
    thread = models.ForeignKey(Thread, on_delete=models.CASCADE, related_name="messages")

    # Whoever wrote this message: the patient or a staff member
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Oldest first, so the conversation reads top to bottom
        ordering = ["created_at"]

    def __str__(self):
        return f"Message from {self.sender.username}"