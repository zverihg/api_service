from __future__ import annotations

from uuid import uuid4

import pytest
from rest_framework.test import APIClient

from questions.models import Answer, Question


@pytest.fixture
def client() -> APIClient:
    return APIClient()


@pytest.mark.django_db
def test_create_question_and_list(client: APIClient) -> None:
    response = client.post("/questions/", {"text": "What is Django?"}, format="json")
    assert response.status_code == 201
    data = response.json()
    assert data["text"] == "What is Django?"

    list_response = client.get("/questions/")
    assert list_response.status_code == 200
    assert len(list_response.json()) == 1


@pytest.mark.django_db
def test_question_detail_returns_answers(client: APIClient) -> None:
    question = Question.objects.create(text="First question")
    Answer.objects.create(question=question, user_id=uuid4(), text="First answer")
    Answer.objects.create(question=question, user_id=uuid4(), text="Second answer")

    response = client.get(f"/questions/{question.id}/")
    assert response.status_code == 200
    payload = response.json()
    assert payload["id"] == question.id
    assert len(payload["answers"]) == 2


@pytest.mark.django_db
def test_answer_creation_requires_existing_question(client: APIClient) -> None:
    response = client.post(
        "/questions/999/answers/",
        {"user_id": str(uuid4()), "text": "ghost answer"},
        format="json",
    )
    assert response.status_code == 404


@pytest.mark.django_db
def test_delete_question_cascades_answers(client: APIClient) -> None:
    question = Question.objects.create(text="Cascade? yes")
    Answer.objects.create(question=question, user_id=uuid4(), text="child answer")

    delete_response = client.delete(f"/questions/{question.id}/")
    assert delete_response.status_code == 204
    assert Answer.objects.count() == 0


