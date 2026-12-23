"""Tests for HeadChoiceVar, the shared machine-head selection Var."""

from unittest.mock import MagicMock, patch

import pytest

from rayforge.core.capability import MachineCapability
from rayforge.core.varset.headchoicevar import HeadChoiceVar

_CONTEXT_PATH = "rayforge.core.varset.headchoicevar.get_context"


def _head(uid, name, capability):
    head = MagicMock()
    head.uid = uid
    head.name = name
    head.machine_capability = capability
    return head


def _context():
    machine = MagicMock()
    machine.heads = [
        _head("uid-laser", "Laser", MachineCapability.LASER),
        _head("uid-spindle", "Spindle", MachineCapability.MILL),
    ]
    context = MagicMock()
    context.machine = machine
    return context


def _make_var(**kwargs):
    with patch(_CONTEXT_PATH, return_value=_context()):
        return HeadChoiceVar(
            key="selected_head_uid",
            label="Head",
            capability=MachineCapability.LASER,
            **kwargs,
        )


def test_only_matching_capability_is_offered():
    var = _make_var()
    assert var.choices == ["Laser"]
    assert var.uid_to_name_map == {"uid-laser": "Laser"}


def test_stored_uid_passes_validation():
    """The value is stored as a UID, while the choices are head names."""
    var = _make_var()
    var.value = "uid-laser"
    var.validate()


def test_display_name_passes_validation():
    var = _make_var()
    var.value = "Laser"
    var.validate()


def test_initial_name_is_stored_as_uid():
    var = _make_var(value="Laser")
    assert var.value == "uid-laser"


def test_unknown_head_is_rejected():
    var = _make_var()
    var.value = "no-such-head"
    with pytest.raises(ValueError):
        var.validate()


def test_display_and_value_mapping():
    var = _make_var()
    assert var.get_display_for_value("uid-laser") == "Laser"
    assert var.get_value_for_display("Laser") == "uid-laser"
    assert var.get_display_for_value(None) is None
    assert var.get_value_for_display(None) is None
