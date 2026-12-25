from django.contrib import admin
from .models import StudentProfile


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('enrollment_number', 'roll_number', 'user')
    search_fields = ('enrollment_number', 'roll_number', 'user__username')