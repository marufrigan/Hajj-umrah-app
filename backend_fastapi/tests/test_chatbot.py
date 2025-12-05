"""
Tests for chatbot endpoints
"""
import pytest
from fastapi import status


def test_chatbot_message_english(client):
    """Test chatbot with English message"""
    response = client.post(
        "/chatbot/message",
        json={
            "message": "Where is my tent?",
            "language": "en"
        }
    )
    assert response.status_code == status.HTTP_200_OK
    assert "response" in response.json()
    assert "detected_language" in response.json()
    assert "intent" in response.json()
    assert response.json()["intent"] == "find_tent"


def test_chatbot_message_bangla(client):
    """Test chatbot with Bangla message"""
    response = client.post(
        "/chatbot/message",
        json={
            "message": "আমার তাবু কোথায়?",
            "language": "bn"
        }
    )
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["detected_language"] == "bn"
    assert response.json()["intent"] == "find_tent"


def test_chatbot_message_auto_detect(client):
    """Test chatbot with auto language detection"""
    response = client.post(
        "/chatbot/message",
        json={
            "message": "أين خيمتي؟"  # Arabic: Where is my tent?
        }
    )
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["detected_language"] in ["ar", "ur"]
    assert "response" in response.json()


def test_chatbot_water_intent(client):
    """Test chatbot water finding intent"""
    response = client.post(
        "/chatbot/message",
        json={
            "message": "Where can I find water?",
            "language": "en"
        }
    )
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["intent"] == "find_water"


def test_chatbot_emergency_intent(client):
    """Test chatbot emergency intent"""
    response = client.post(
        "/chatbot/message",
        json={
            "message": "I need emergency help",
            "language": "en"
        }
    )
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["intent"] == "emergency"


def test_chatbot_ritual_intent(client):
    """Test chatbot ritual help intent"""
    response = client.post(
        "/chatbot/message",
        json={
            "message": "How do I perform Tawaf?",
            "language": "en"
        }
    )
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["intent"] == "help_ritual"

