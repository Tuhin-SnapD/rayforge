"""Tests for the window shortcut table."""

import gi

gi.require_version("Gtk", "4.0")

from gi.repository import Gtk  # noqa: E402

from rayforge.ui_gtk.actions import SHORTCUTS  # noqa: E402


def get_accels(action_name):
    """Return every accelerator bound to the given action."""
    spec = SHORTCUTS[action_name]
    if isinstance(spec, str):
        return (spec,)
    return tuple(spec)


def test_remove_binds_both_delete_keys():
    """
    On Mac keyboards the key labelled delete sends BackSpace, while
    Delete only arrives with Fn. Both must trigger Remove.
    """
    accels = get_accels("win.remove")
    assert "Delete" in accels
    assert "BackSpace" in accels


def test_every_shortcut_parses():
    for action_name in SHORTCUTS:
        for accel in get_accels(action_name):
            trigger = Gtk.ShortcutTrigger.parse_string(accel)
            assert trigger is not None, (action_name, accel)
