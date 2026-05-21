def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_mood_crud_and_analytics(client, auth_headers):
    create_response = client.post(
        "/api/moods/",
        json={
            "user_id": 1,
            "mood_level": "happy",
            "emotion": "calm",
            "stress_level": 3,
            "notes": "Solid day",
        },
        headers=auth_headers,
    )
    assert create_response.status_code == 201
    mood_id = create_response.json()["id"]

    get_response = client.get(f"/api/moods/{mood_id}", headers=auth_headers)
    assert get_response.status_code == 200
    assert get_response.json()["mood_level"] == "happy"

    update_response = client.put(
        f"/api/moods/{mood_id}",
        json={"stress_level": 5, "notes": "More stressful later"},
        headers=auth_headers,
    )
    assert update_response.status_code == 200
    assert update_response.json()["stress_level"] == 5

    list_response = client.get("/api/moods/user/1", headers=auth_headers)
    assert list_response.status_code == 200
    assert len(list_response.json()) == 1

    analytics_response = client.get(
        "/api/moods/user/1/analytics?days=7", headers=auth_headers
    )
    assert analytics_response.status_code == 200
    assert analytics_response.json()["total_entries"] == 1

    delete_response = client.delete(f"/api/moods/{mood_id}", headers=auth_headers)
    assert delete_response.status_code == 200


def test_trigger_crud_and_pattern_analysis(client, auth_headers):
    create_response = client.post(
        "/api/triggers/",
        json={
            "user_id": 1,
            "name": "Work deadlines",
            "trigger_type": "stressor",
            "impact_level": 8,
        },
        headers=auth_headers,
    )
    assert create_response.status_code == 201
    trigger_id = create_response.json()["id"]

    for stress_after in (8, 7):
        log_response = client.post(
            f"/api/triggers/{trigger_id}/log",
            json={
                "stress_level_before": 4,
                "stress_level_after": stress_after,
                "location": "Office",
            },
            headers=auth_headers,
        )
        assert log_response.status_code == 200

    patterns_response = client.post(
        "/api/triggers/user/1/analyze-patterns?days=30", headers=auth_headers
    )
    assert patterns_response.status_code == 200
    assert patterns_response.json()["patterns_found"] >= 1

    delete_response = client.delete(
        f"/api/triggers/{trigger_id}", headers=auth_headers
    )
    assert delete_response.status_code == 200


def test_journal_crud(client, auth_headers):
    prompt_response = client.post(
        "/api/journal/prompts/",
        json={"prompt": "What felt meaningful today?", "category": "reflection"},
        headers=auth_headers,
    )
    assert prompt_response.status_code == 201

    create_response = client.post(
        "/api/journal/",
        json={
            "user_id": 1,
            "title": "Daily reflection",
            "content": "Today was productive.",
            "tags": ["work", "gratitude"],
        },
        headers=auth_headers,
    )
    assert create_response.status_code == 201
    entry_id = create_response.json()["id"]
    assert create_response.json()["tags"] == ["work", "gratitude"]

    update_response = client.put(
        f"/api/journal/{entry_id}",
        json={"category": "reflection", "tags": ["updated"]},
        headers=auth_headers,
    )
    assert update_response.status_code == 200
    assert update_response.json()["tags"] == ["updated"]

    stats_response = client.get(
        "/api/journal/user/1/statistics", headers=auth_headers
    )
    assert stats_response.status_code == 200
    assert stats_response.json()["total_entries"] == 1

    delete_response = client.delete(
        f"/api/journal/{entry_id}", headers=auth_headers
    )
    assert delete_response.status_code == 200


def test_goal_crud(client, auth_headers):
    create_response = client.post(
        "/api/goals/",
        json={
            "user_id": 1,
            "title": "Meditate daily",
            "category": "mental",
            "progress": 25,
            "milestones": ["Buy timer", "Meditate 5 days"],
        },
        headers=auth_headers,
    )
    assert create_response.status_code == 201
    goal_id = create_response.json()["id"]
    assert create_response.json()["milestones"] == ["Buy timer", "Meditate 5 days"]

    update_response = client.put(
        f"/api/goals/{goal_id}",
        json={"progress": 100, "status": "completed"},
        headers=auth_headers,
    )
    assert update_response.status_code == 200
    assert update_response.json()["progress"] == 100

    list_response = client.get("/api/goals/?user_id=1", headers=auth_headers)
    assert list_response.status_code == 200
    assert len(list_response.json()) == 1

    stats_response = client.get(
        "/api/goals/user/1/statistics", headers=auth_headers
    )
    assert stats_response.status_code == 200
    assert stats_response.json()["completed_goals"] == 1

    delete_response = client.delete(f"/api/goals/{goal_id}", headers=auth_headers)
    assert delete_response.status_code == 200


def test_reminder_crud(client, auth_headers):
    create_response = client.post(
        "/api/reminders/",
        json={
            "user_id": 1,
            "title": "Drink water",
            "scheduled_time": "09:00",
            "frequency": "daily",
            "priority": 2,
        },
        headers=auth_headers,
    )
    assert create_response.status_code == 201
    reminder_id = create_response.json()["id"]

    test_response = client.post(
        f"/api/reminders/{reminder_id}/test", headers=auth_headers
    )
    assert test_response.status_code == 200

    upcoming_response = client.get(
        "/api/reminders/user/1/upcoming?hours=48", headers=auth_headers
    )
    assert upcoming_response.status_code == 200
    assert upcoming_response.json()["count"] >= 1

    update_response = client.put(
        f"/api/reminders/{reminder_id}",
        json={"scheduled_time": "10:30", "is_active": False},
        headers=auth_headers,
    )
    assert update_response.status_code == 200
    assert update_response.json()["scheduled_time"] == "10:30"
    assert update_response.json()["is_active"] is False

    delete_response = client.delete(
        f"/api/reminders/{reminder_id}", headers=auth_headers
    )
    assert delete_response.status_code == 200
