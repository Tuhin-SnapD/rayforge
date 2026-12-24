# flake8: noqa: E402
"""UI tests for the shared OverflowBar widget."""

import gi

gi.require_version("Gtk", "4.0")

import pytest
from gi.repository import Gtk

from rayforge.ui_gtk.shared.overflow_bar import OverflowBar


def _make_sized_box(width: int) -> Gtk.Box:
    box = Gtk.Box()
    box.set_size_request(width, 24)
    return box


def _visible_rows(bar: OverflowBar) -> list[Gtk.ListBoxRow]:
    rows: list[Gtk.ListBoxRow] = []
    child = bar._overflow_list.get_first_child()
    while child is not None:
        if child.get_visible():
            assert isinstance(child, Gtk.ListBoxRow)
            rows.append(child)
        child = child.get_next_sibling()
    return rows


def _row_button(row: Gtk.ListBoxRow) -> Gtk.Button:
    button = row.get_child()
    assert isinstance(button, Gtk.Button)
    return button


def _row_label(row: Gtk.ListBoxRow) -> str:
    content = _row_button(row).get_child()
    assert isinstance(content, Gtk.Box)
    label = content.get_last_child()
    assert isinstance(label, Gtk.Label)
    return label.get_label()


@pytest.mark.ui
def test_dropping_a_separator_does_not_overflow_an_action():
    bar = OverflowBar(spacing=6)
    first = _make_sized_box(100)
    separator = Gtk.Separator(orientation=Gtk.Orientation.VERTICAL)
    second = _make_sized_box(100)
    bar.append(first, priority=10)
    bar.append(separator, is_separator=True)
    bar.append(second, priority=10)

    window = Gtk.Window()
    window.set_child(bar)
    window.present()
    widths = [
        widget.measure(Gtk.Orientation.HORIZONTAL, -1)[1]
        for widget in (first, separator, second)
    ]
    width = widths[0] + bar._spacing + widths[2]

    bar.do_size_allocate(width, 24, -1)

    assert bar.overflowed_widgets == []
    assert bar.overflow_button.get_visible() is False
    assert first.get_child_visible() is True
    assert second.get_child_visible() is True
    window.destroy()


@pytest.mark.ui
def test_choices_appear_as_rows_in_the_overflow_menu():
    bar = OverflowBar(spacing=6)
    split = _make_sized_box(200)
    choices = [
        ("First Choice", "open-symbolic", "win.first"),
        ("Second Choice", "save-symbolic", "win.second"),
    ]
    bar.append(split, priority=10, choices=choices)

    window = Gtk.Window()
    window.set_child(bar)
    window.present()
    bar.do_size_allocate(10, 24, -1)

    assert bar.is_overflowed(split)
    rows = _visible_rows(bar)
    assert [_row_label(row) for row in rows] == [
        "First Choice",
        "Second Choice",
    ]
    assert [_row_button(row).get_action_name() for row in rows] == [
        "win.first",
        "win.second",
    ]
    window.destroy()
