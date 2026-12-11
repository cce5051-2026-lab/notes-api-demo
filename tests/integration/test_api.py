def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_then_read_note(client):
    created = client.post("/notes", json={"title": " Buy milk ", "body": "2 litres"})
    assert created.status_code == 201
    note_id = created.json()["id"]

    response = client.get(f"/notes/{note_id}")
    assert response.status_code == 200
    assert response.json() == {"id": note_id, "title": "Buy milk", "body": "2 litres"}


def test_long_title_is_rejected(client):
    response = client.post("/notes", json={"title": "a" * 101})
    assert response.status_code == 422


def test_missing_note_gives_404(client):
    response = client.get("/notes/999")
    assert response.status_code == 404
