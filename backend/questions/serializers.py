from __future__ import annotations

from django.utils.translation import gettext_lazy as _
from rest_framework import serializers

from .models import Answer, Question


class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ("id", "text", "created_at")
        read_only_fields = ("id", "created_at")

    def validate_text(self, value: str) -> str:
        if not value or not value.strip():
            raise serializers.ValidationError(_("Question text cannot be empty."))
        return value


class AnswerSerializer(serializers.ModelSerializer):
    question_id = serializers.PrimaryKeyRelatedField(
        source="question", read_only=True
    )

    class Meta:
        model = Answer
        fields = ("id", "question_id", "user_id", "text", "created_at")
        read_only_fields = ("id", "question_id", "created_at")


class QuestionDetailSerializer(QuestionSerializer):
    answers = AnswerSerializer(many=True, read_only=True)

    class Meta(QuestionSerializer.Meta):
        fields = QuestionSerializer.Meta.fields + ("answers",)


class AnswerCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ("id", "user_id", "text", "created_at")
        read_only_fields = ("id", "created_at")

    def validate_text(self, value: str) -> str:
        if not value or not value.strip():
            raise serializers.ValidationError(_("Answer text cannot be empty."))
        return value


