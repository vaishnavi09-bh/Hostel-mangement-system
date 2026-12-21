from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Member 1 - Authentication
    path('accounts/', include('accounts.urls')),

    # Member 3 - Student Management
    path('api/students/', include('apps.students.urls')),

    # Member 3 - Leave Management
    path('api/leaves/', include('apps.leaves.urls')),
]