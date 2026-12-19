from rest_framework import serializers
from .models import LeaveApplication


class LeaveApplicationSerializer(serializers.ModelSerializer):

    class Meta:
        model = LeaveApplication
        fields = '__all__'
        read_only_fields = [
            'student',
            'status',
            'warden_remarks',
            'applied_at',
            'updated_at'
        ]

    def validate(self, data):
        departure = data.get('departure_date')
        returning = data.get('expected_return_date')

        if departure and returning and returning <= departure:
            raise serializers.ValidationError({
                'expected_return_date':
                'Return date must be after departure date.'
            })

        return data
