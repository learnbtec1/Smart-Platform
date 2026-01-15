import json
from types import SimpleNamespace


def _override_current_user(app, role: str = "admin", user_id: int = 1):
    """Override `get_current_user` dependency for tests.

    role: 'admin' | 'teacher' | 'student'
    """
    import app.deps as deps

    if role == "admin":
        obj = SimpleNamespace(id=user_id, is_superuser=True, is_teacher=False)
    elif role == "teacher":
        obj = SimpleNamespace(id=user_id, is_superuser=False, is_teacher=True)
    else:
        obj = SimpleNamespace(id=user_id, is_superuser=False, is_teacher=False)
    app.dependency_overrides[deps.get_current_user] = lambda: obj


def test_create_and_get_material(client):
    _override_current_user(client.app)
    payload = {
        "title": "Intro to Algebra",
        "description": "Basic algebra module",
        "content": "Variables, equations, and expressions",
    }

    # create
    r = client.post("/api/v1/learning-materials/", json=payload)
    assert r.status_code in (200, 201)
    data = r.json()
    assert data["title"] == payload["title"]
    lm_id = data["id"]

    # get
    r2 = client.get(f"/api/v1/learning-materials/{lm_id}")
    assert r2.status_code == 200
    got = r2.json()
    assert got["id"] == lm_id
    assert got["content"] == payload["content"]


def test_list_update_delete_material(client):
    _override_current_user(client.app, role="teacher", user_id=2)
    # create two
    for i in range(2):
        client.post(
            "/api/v1/learning-materials/",
            json={"title": f"Module {i}", "description": "x", "content": "y"},
        )

    r = client.get("/api/v1/learning-materials/?skip=0&limit=10")
    assert r.status_code == 200
    items = r.json()
    assert isinstance(items, list)
    assert len(items) >= 2

    # update first
    first = items[0]
    lm_id = first["id"]
    r2 = client.put(
        f"/api/v1/learning-materials/{lm_id}",
        json={"title": "Updated Title", "description": "z", "content": "updated"},
    )
    assert r2.status_code == 200
    updated = r2.json()
    assert updated["title"] == "Updated Title"

    # delete
    r3 = client.delete(f"/api/v1/learning-materials/{lm_id}")
    assert r3.status_code == 200
    assert r3.json().get("deleted") is True


def test_student_cannot_modify_material(client):
    # create a material as teacher
    _override_current_user(client.app, role="teacher", user_id=10)
    r = client.post(
        "/api/v1/learning-materials/",
        json={"title": "Teacher Module", "description": "desc", "content": "content"},
    )
    assert r.status_code in (200, 201)
    lm = r.json()
    lm_id = lm["id"]

    # now act as a student and attempt update/delete
    _override_current_user(client.app, role="student", user_id=99)
    r2 = client.put(
        f"/api/v1/learning-materials/{lm_id}",
        json={"title": "Bad Update", "description": "x", "content": "y"},
    )
    assert r2.status_code == 403

    r3 = client.delete(f"/api/v1/learning-materials/{lm_id}")
    assert r3.status_code == 403
