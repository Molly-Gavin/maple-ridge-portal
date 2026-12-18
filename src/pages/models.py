from django.db import models


# One row in this table = one doctor or nurse practitioner at the clinic
class Provider(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)

    # Letters after the name, such as MD, DO, or NP
    credentials = models.CharField(max_length=20)

    # Job title, such as Family Physician
    title = models.CharField(max_length=100)

    # A short paragraph about the provider; blank=True makes it optional
    bio = models.TextField(blank=True)

    # Yes or no; new providers are marked as accepting patients unless changed
    accepting_new_patients = models.BooleanField(default=True)

    # How each provider shows up in the admin and in dropdown lists
    def __str__(self):
        return f"{self.first_name} {self.last_name}, {self.credentials}"