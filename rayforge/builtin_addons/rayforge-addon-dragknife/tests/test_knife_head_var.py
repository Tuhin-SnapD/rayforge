"""Tests for the knife head selection VarSet variable."""

from unittest.mock import MagicMock, patch

import pytest
from dragknife.knife_head_var import KnifeHeadVar

from rayforge.core.capability import MachineCapability

_CONTEXT_PATH = "rayforge.core.varset.headchoicevar.get_context"


def _head(uid, name, capability=MachineCapability.DRAG_KNIFE):
    head = MagicMock()
    head.uid = uid
    head.name = name
    head.machine_capability = capability
    return head


def _context():
    machine = MagicMock()
    machine.heads = [
        _head("uid-drag", "Drag Knife"),
        _head("uid-tangential", "Tangential Knife"),
    ]
    context = MagicMock()
    context.machine = machine
    return context


def _make_var(**kwargs):
    with patch(_CONTEXT_PATH, return_value=_context()):
        return KnifeHeadVar(capability=MachineCapability.DRAG_KNIFE, **kwargs)


def test_stored_uid_passes_validation():
    """A recipe stores the head UID, while the choices are head names."""
    var = _make_var()
    var.value = "uid-drag"
    var.validate()


def test_display_name_passes_validation():
    var = _make_var()
    var.value = "Drag Knife"
    var.validate()


def test_initial_name_is_stored_as_uid():
    var = _make_var(value="Drag Knife")
    assert var.value == "uid-drag"


def test_unknown_head_is_rejected():
    var = _make_var()
    var.value = "no-such-head"
    with pytest.raises(ValueError):
        var.validate()
