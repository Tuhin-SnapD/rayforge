"""Tests for the spindle head selection VarSet variable."""

from unittest.mock import MagicMock, patch

import pytest
from cnc_essentials.spindle_head_var import SpindleHeadVar

from rayforge.core.capability import MachineCapability

_CONTEXT_PATH = "rayforge.core.varset.headchoicevar.get_context"


def _head(uid, name):
    head = MagicMock()
    head.uid = uid
    head.name = name
    head.machine_capability = MachineCapability.MILL
    return head


def _context():
    machine = MagicMock()
    machine.heads = [
        _head("uid-1kw", "1kW Spindle"),
        _head("uid-2kw", "2kW Spindle"),
    ]
    context = MagicMock()
    context.machine = machine
    return context


def _make_var(**kwargs):
    with patch(_CONTEXT_PATH, return_value=_context()):
        return SpindleHeadVar(**kwargs)


def test_stored_uid_passes_validation():
    """A recipe stores the head UID, while the choices are head names."""
    var = _make_var()
    var.value = "uid-2kw"
    var.validate()


def test_display_name_passes_validation():
    var = _make_var()
    var.value = "2kW Spindle"
    var.validate()


def test_initial_name_is_stored_as_uid():
    var = _make_var(value="2kW Spindle")
    assert var.value == "uid-2kw"


def test_unknown_head_is_rejected():
    var = _make_var()
    var.value = "no-such-head"
    with pytest.raises(ValueError):
        var.validate()
