import pytest

from app.rules import can_publish


@pytest.mark.parametrize(
    ("owner_id", "user_id", "role", "esperado"),
    [
        (5, 5, "editor", True),
        (5, 9, "admin", True),
        (5, 9, "editor", False),
        (5, 9, "viewer", False),
    ],
)
def test_can_publish(owner_id: int, user_id: int, role: str, esperado: bool):
    assert can_publish(owner_id, user_id, role) is esperado
