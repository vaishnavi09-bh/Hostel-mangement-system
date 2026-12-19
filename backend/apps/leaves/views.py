
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

from .models import LeaveApplication
from .serializers import LeaveApplicationSerializer


def is_warden(user):
    return (
        user.is_staff or
        getattr(user, 'role', '').lower() in ['admin', 'warden']
    )


class LeaveApplicationListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if is_warden(request.user):
            leaves = LeaveApplication.objects.all()
        else:
            leaves = LeaveApplication.objects.filter(
                student=request.user
            )

        serializer = LeaveApplicationSerializer(
            leaves.order_by('-applied_at'), many=True
        )
        return Response(serializer.data)

    def post(self, request):
        serializer = LeaveApplicationSerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save(student=request.user)
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class MyLeaveApplicationsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        leaves = LeaveApplication.objects.filter(
            student=request.user
        ).order_by('-applied_at')

        serializer = LeaveApplicationSerializer(
            leaves, many=True
        )
        return Response(serializer.data)


class LeaveApplicationDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        leave = get_object_or_404(
            LeaveApplication, pk=pk
        )

        if leave.student != request.user and not is_warden(request.user):
            return Response(
                {"error": "You are not allowed to view this application."},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = LeaveApplicationSerializer(leave)
        return Response(serializer.data)


class PendingLeaveApplicationsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if not is_warden(request.user):
            return Response(
                {"error": "Only admin or warden can view pending leaves."},
                status=status.HTTP_403_FORBIDDEN
            )

        leaves = LeaveApplication.objects.filter(
            status='Pending'
        ).order_by('-applied_at')

        serializer = LeaveApplicationSerializer(
            leaves, many=True
        )
        return Response(serializer.data)


class ApproveLeaveApplicationView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        if not is_warden(request.user):
            return Response(
                {"error": "Only admin or warden can approve leaves."},
                status=status.HTTP_403_FORBIDDEN
            )

        leave = get_object_or_404(
            LeaveApplication, pk=pk
        )

        if leave.status != 'Pending':
            return Response(
                {"error": "This application has already been processed."},
                status=status.HTTP_400_BAD_REQUEST
            )

        leave.status = 'Approved'
        leave.warden_remarks = request.data.get(
            'warden_remarks', ''
        )
        leave.save()

        return Response({
            "message": "Leave application approved successfully.",
            "data": LeaveApplicationSerializer(leave).data
        })


class RejectLeaveApplicationView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        if not is_warden(request.user):
            return Response(
                {"error": "Only admin or warden can reject leaves."},
                status=status.HTTP_403_FORBIDDEN
            )

        leave = get_object_or_404(
            LeaveApplication, pk=pk
        )

        if leave.status != 'Pending':
            return Response(
                {"error": "This application has already been processed."},
                status=status.HTTP_400_BAD_REQUEST
            )

        leave.status = 'Rejected'
        leave.warden_remarks = request.data.get(
            'warden_remarks', ''
        )
        leave.save()

        return Response({
            "message": "Leave application rejected.",
            "data": LeaveApplicationSerializer(leave).data
        })

