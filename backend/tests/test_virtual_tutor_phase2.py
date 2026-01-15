import datetime

import pytest

from app.virtual_tutor import recommend_remediation


class FakeUser:
    def __init__(self, id_):
        self.id = id_


class FakeSP:
    def __init__(self, module_name, score, last_active=None):
        self.module_name = module_name
        self.progress_percentage = score
        self.progress = score
        self.last_active = last_active or datetime.datetime.utcnow()
        self.updated_at = self.last_active


def test_remedial_plan_low_score(monkeypatch):
    """Score below 60 should return a Remedial Plan recommendation."""
    fake = FakeSP("module-1", 59)

    def _stub(session, user_id):
        return [fake]

    monkeypatch.setattr("app.virtual_tutor.crud.get_student_progress_for_user", _stub)

    user = FakeUser("user-1")
    res = recommend_remediation(session=None, user=user)
    assert isinstance(res, list) and len(res) == 1
    assert res[0]["recommendation"] == "Remedial Plan"


def test_advanced_challenge_high_score(monkeypatch):
    """Score above 85 should return an Advanced Challenge recommendation."""
    fake = FakeSP("module-2", 90)

    def _stub(session, user_id):
        return [fake]

    monkeypatch.setattr("app.virtual_tutor.crud.get_student_progress_for_user", _stub)

    user = FakeUser("user-2")
    res = recommend_remediation(session=None, user=user)
    assert isinstance(res, list) and len(res) == 1
    assert res[0]["recommendation"] == "Advanced Challenge"
