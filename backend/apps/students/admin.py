
from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'full_name',
        'enrollment_number',
        'department',
        'year',
        'room_number',
    )

    search_fields = ('full_name', 'enrollment_number', 'email')
    list_filter = ('department', 'year', 'gender')

