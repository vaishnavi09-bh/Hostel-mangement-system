
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError


# Phone number validation
phone_validator = RegexValidator(
    regex=r'^[1-9][0-9]{9}$',
    message="Phone number must contain exactly 10 digits and must not start with 0."
)


# Gmail validation
def validate_gmail_email(value):
    if not value.lower().endswith('@gmail.com'):
        raise ValidationError(
            "Please enter a valid Gmail address ending with @gmail.com."
        )


class Student(models.Model):

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    YEAR_CHOICES = [
        ('First Year', 'First Year'),
        ('Second Year', 'Second Year'),
        ('Third Year', 'Third Year'),
        ('Fourth Year', 'Fourth Year'),
    ]

    DEPARTMENT_CHOICES = [
        ('Computer', 'Computer'),
        ('Civil', 'Civil'),
        ('Mechanical', 'Mechanical'),
        ('Electrical', 'Electrical'),
        ('Automobile', 'Automobile'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='student_profile'
    )

    full_name = models.CharField(max_length=150)

    enrollment_number = models.CharField(
        max_length=30,
        unique=True
    )

    phone_number = models.CharField(
        max_length=10,
        validators=[phone_validator]
    )

    email = models.EmailField(
        unique=True,
        validators=[validate_gmail_email]
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    department = models.CharField(
        max_length=20,
        choices=DEPARTMENT_CHOICES
    )

    year = models.CharField(
        max_length=20,
        choices=YEAR_CHOICES
    )

    room_number = models.CharField(max_length=20)

    guardian_name = models.CharField(max_length=150)

    guardian_phone = models.CharField(
        max_length=10,
        validators=[phone_validator]
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.full_name} ({self.enrollment_number})"
