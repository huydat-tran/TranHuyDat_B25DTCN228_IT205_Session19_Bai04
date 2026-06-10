import pytest
from main import calculate_actual_pay


def test_active_player():
    p = {"name": "Faker", "salary": 5000.0, "status": "Active"}
    assert calculate_actual_pay(p) == 5000.0


def test_benched_player():
    p = {"name": "Ruler", "salary": 6000.0, "status": "Benched"}
    assert calculate_actual_pay(p) == 3000.0


def test_unknown_player():
    p = {"name": "Zeus", "salary": 4000.0}
    assert calculate_actual_pay(p) == 4000.0
