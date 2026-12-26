from django.conf import settings
from django.core.validators import RegexValidator
from django.db import models


class StudentProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='student_profile',
    )

    full_name = models.CharField(max_length=150)

    roll_number = models.CharField(max_length=30, unique=False)

    enrollment_number = models.CharField(
        max_length=11,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^\d{11}$',
                message='Enrollment number must contain exactly 11 digits.'
            )
        ]
    )

    course = models.CharField(max_length=100)
    year_or_semester = models.CharField(max_length=20)

    room_number = models.CharField(max_length=20, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    guardian_name = models.CharField(max_length=150, blank=True)
    guardian_phone = models.CharField(max_length=20, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['roll_number']

    def __str__(self):
        return f'{self.roll_number} - {self.full_name}'

    @property
    def is_active(self):
        return self.user.is_active