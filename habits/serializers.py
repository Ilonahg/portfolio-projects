from rest_framework import serializers
from datetime import timedelta
from .models import Habit


class HabitSerializer(serializers.ModelSerializer):
    """
   Serializer for the Habit model

   Responsible for validating and transforming habit data between the model
   and JSON format for the API
    """

    class Meta:
        """Meta-class defining the model and serializer fields"""
        model = Habit
        fields = "__all__"
        read_only_fields = ("user",)

    def validate_time_to_complete(self, value):
        """
Validates that the habit execution time does not exceed 2 minutes

Converts a '00:02:00' formatted string into a timedelta and performs validation
        """
        if isinstance(value, str):
            try:
                hours, minutes, seconds = map(int, value.split(":"))
                value = timedelta(hours=hours, minutes=minutes, seconds=seconds)
            except Exception:
                raise serializers.ValidationError(
                    "Invalid execution time format. Use HH:MM:SS format"
                )

        if value > timedelta(minutes=2):
            raise serializers.ValidationError(
                "Execution time cannot exceed 2 minutes"
            )
        return value
