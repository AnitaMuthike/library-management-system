from django.contrib.auth.models import AbstractUser

from django.db import models

class User(AbstractUser):
    """
    Custom user model fo the library system, with a role foe access control
    f
    """
    class Role(models.TextChoices):
        ADMIN = "admin", "Admin"
        LIBRARIAN = "librarian", "Librarian"
        MEMBER = "member", "Member"

    email = models.EmailField(unique=True)
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.MEMBER,
    )
    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"{self.username}({self.get_role_display()})"
    @property
    def is_admin(self):
        return self.role == self.Role.ADMIN

    @property
    def is_librarian(self):
        return self.role == self.Role.LIBRARIAN

    @property
    def is_member(self):
        return self.role == self.Role.MEMBER