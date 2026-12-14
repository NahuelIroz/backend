import pytest

from app.rules import (
    can_change_role,
    can_delete,
    can_edit,
    can_manage_users,
    scope_allows_write,
)


def test_scope_allows_write_con_write():
    scope = "read write"
    resultado = scope_allows_write(scope)
    assert resultado is True


def test_scope_allows_write_solo_read():
    assert scope_allows_write("read") is False


def test_can_manage_users_solo_admin():
    assert can_manage_users("admin") is True
    assert can_manage_users("viewer") is False


@pytest.mark.parametrize(
    ("role", "esperado"),
    [
        ("admin", True),
        ("editor", False),
        ("viewer", False),
        ("", False),
    ],
)
def test_can_delete_por_rol(role: str, esperado: bool):
    assert can_delete(role) is esperado


def test_can_edit_dueño_puede():
    assert can_edit(owner_id=5, user_id=5, role="viewer") is True


def test_can_edit_editor_no_puede_sobre_ajeno():
    assert can_edit(owner_id=5, user_id=9, role="editor") is False


def test_scope_no_acepta_write_en_mayusculas():
    assert scope_allows_write("WRITE") is False


def test_scope_vacio_no_permite_write():
    assert scope_allows_write("") is False
