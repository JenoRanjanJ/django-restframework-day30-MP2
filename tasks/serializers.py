# tasks/serializers.py
from rest_framework import serializers
from .models import Task
from datetime import date

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "title", "description", "status", "due_date", "created_at"]

    def validate_due_date(self, value):
        if value and value < date.today():
            raise serializers.ValidationError("due_date cannot be in the past.")
        return value
