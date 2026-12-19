
from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Student
        fields = '__all__'

    def validate_phone_number(self, value):
        if not value.isdigit():
            raise serializers.ValidationError(
                "Phone number must contain digits only."
            )

        if len(value) != 10:
            raise serializers.ValidationError(
                "Phone number must contain exactly 10 digits."
            )

        if value.startswith('0'):
            raise serializers.ValidationError(
                "Phone number must not start with 0."
            )

        return value

    def validate_guardian_phone(self, value):
        if not value.isdigit():
            raise serializers.ValidationError(
                "Guardian phone must contain digits only."
            )

        if len(value) != 10:
            raise serializers.ValidationError(
                "Guardian phone must contain exactly 10 digits."
            )

        if value.startswith('0'):
            raise serializers.ValidationError(
                "Guardian phone must not start with 0."
            )

        return value

    def validate_email(self, value):
        if not value.lower().endswith('@gmail.com'):
            raise serializers.ValidationError(
                "Only Gmail addresses are allowed."
            )

        return value
