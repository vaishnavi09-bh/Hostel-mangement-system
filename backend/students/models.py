from django.db import models
from django.conf import settings
from django.core.validators import RegexValidator


class StudentProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='student_profile'
    )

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

    roll_number = models.CharField(max_length=30)

    def __str__(self):
        return self.enrollment_number