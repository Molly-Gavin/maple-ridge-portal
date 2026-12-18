# AbstractUser is Django's built in user, with username, password, email, and more
from django.contrib.auth.models import AbstractUser
from django.db import models


# Our user is Django's normal user plus one extra field: role
class User(AbstractUser):

    # The two kinds of accounts in the portal
    # The first value is saved in the database, the second is shown on screen
    class Role(models.TextChoices):
        PATIENT = "patient", "Patient"
        STAFF = "staff", "Staff"

    # Every account gets a role; new accounts are patients unless we say otherwise
    role = models.CharField(
        max_length=10,
        choices=Role.choices,
        default=Role.PATIENT,
    )

    # Shortcut so later code can ask: is this person a patient?
    @property
    def is_patient(self):
        return self.role == self.Role.PATIENT

    # Shortcut for clinic staff (nurses, front desk, doctors)
    # Named is_clinic_staff because Django already uses is_staff for admin page access
    @property
    def is_clinic_staff(self):
        return self.role == self.Role.STAFF