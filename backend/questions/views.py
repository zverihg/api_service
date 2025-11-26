from __future__ import annotations

from django.shortcuts import get_object_or_404
from rest_framework import generics

from .models import Answer, Question
from .serializers import (
    AnswerCreateSerializer,
    AnswerSerializer,
    QuestionDetailSerializer,
    QuestionSerializer,
)


class QuestionListCreateView(generics.ListCreateAPIView):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer


class QuestionDetailView(generics.RetrieveDestroyAPIView):
    queryset = Question.objects.prefetch_related("answers")
    serializer_class = QuestionDetailSerializer


class AnswerCreateView(generics.CreateAPIView):
    serializer_class = AnswerCreateSerializer

    def get_question(self) -> Question:
        if not hasattr(self, "_question"):
            self._question = get_object_or_404(Question, pk=self.kwargs["question_id"])
        return self._question

    def perform_create(self, serializer: AnswerCreateSerializer) -> None:
        serializer.save(question=self.get_question())

    def get_serializer_context(self) -> dict:
        context = super().get_serializer_context()
        context["question"] = self.get_question()
        return context


class AnswerDetailView(generics.RetrieveDestroyAPIView):
    queryset = Answer.objects.all()
    serializer_class = AnswerSerializer


