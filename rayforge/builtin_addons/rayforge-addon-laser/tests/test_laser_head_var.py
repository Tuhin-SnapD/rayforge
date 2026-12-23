"""Tests for the laser head selection VarSet variable."""

from unittest.mock import MagicMock, patch

import pytest
from laser_essentials.laser_head_var import LaserHeadVar

from rayforge.core.capability import MachineCapability

_CONTEXT_PATH = "rayforge.core.varset.headchoicevar.get_context"


def _head(uid, name):
    head = MagicMock()
    head.uid = uid
    head.name = name
    head.machine_capability = MachineCapability.LASER
    return head


def _context():
    machine = MagicMock()
    machine.heads = [
        _head("uid-10w", "10W Laser"),
        _head("uid-40w", "40W Laser"),
    ]
    context = MagicMock()
    context.machine = machine
    return context


def _make_var(**kwargs):
    with patch(_CONTEXT_PATH, return_value=_context()):
        return LaserHeadVar(**kwargs)


def test_stored_uid_passes_validation():
    """A recipe stores the head UID, while the choices are head names."""
    var = _make_var()
    var.value = "uid-40w"
    var.validate()


def test_display_name_passes_validation():
    var = _make_var()
    var.value = "40W Laser"
    var.validate()


def test_initial_name_is_stored_as_uid():
    var = _make_var(value="40W Laser")
    assert var.value == "uid-40w"


def test_unknown_head_is_rejected():
    var = _make_var()
    var.value = "no-such-head"
    with pytest.raises(ValueError):
        var.validate()
