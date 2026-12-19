
from django.urls import path
from .views import (
    LeaveApplicationListCreateView,
    MyLeaveApplicationsView,
    LeaveApplicationDetailView,
    PendingLeaveApplicationsView,
    ApproveLeaveApplicationView,
    RejectLeaveApplicationView,
)

urlpatterns = [
    path('', LeaveApplicationListCreateView.as_view()),
    path('my-leaves/', MyLeaveApplicationsView.as_view()),
    path('pending/', PendingLeaveApplicationsView.as_view()),
    path('<int:pk>/', LeaveApplicationDetailView.as_view()),
    path('<int:pk>/approve/', ApproveLeaveApplicationView.as_view()),
    path('<int:pk>/reject/', RejectLeaveApplicationView.as_view()),
]
