import pytest
import requests
from django.test import Client
from events.models import Event
from unittest.mock import patch


@pytest.fixture
def api_client():
    return Client()


@pytest.mark.django_db
def test_event_list_returns_all_events(api_client):
    # Create test data
    Event.objects.create(
        usgs_id="test001",
        magnitude=5.0,
        place="Test Place",
        time="2024-01-01T00:00:00Z",
        longitude=0.0,
        latitude=0.0,
        detail_url="https://example.com",
    )

    response = api_client.get("/api/events/")

    assert response.status_code == 200
    data = response.json()
    assert len(data["events"]) == 1
    assert data["events"][0]["magnitude"] == 5.0


@pytest.mark.django_db
@patch("events.views.fetch_live_earthquakes")
def test_live_returns_data(mock_fetch, api_client):
    mock_fetch.return_value = [{"id": "test", "magnitude": 5.0, "place": "Test"}]

    response = api_client.get("/api/earthquakes/live/")

    assert response.status_code == 200
    assert len(response.json()["earthquakes"]) == 1


@pytest.mark.django_db
def test_event_detail_returns_correct_event(api_client):
    Event.objects.create(
        usgs_id="test001",
        magnitude=5.0,
        place="Test Place",
        time="2024-01-01T00:00:00Z",
        longitude=0.0,
        latitude=0.0,
        detail_url="https://example.com",
    )

    response = api_client.get("/api/events/test001/")

    assert response.status_code == 200
    data = response.json()
    assert data["event"]["id"] == "test001"
    assert data["event"]["magnitude"] == 5.0


@pytest.mark.django_db
def test_missing_events_return_404(api_client):
    response = api_client.get("/api/events/doesnotexist/")

    assert response.status_code == 404
    assert response.json()["error"] == "Event not found"


@pytest.mark.django_db
@patch("events.views.fetch_live_earthquakes")
def test_live_returns_503_on_USGS_failure(mock_fetch, api_client):
    mock_fetch.side_effect = requests.exceptions.ConnectionError()

    response = api_client.get("/api/earthquakes/live/")

    assert response.status_code == 503
