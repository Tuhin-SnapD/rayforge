# flake8: noqa: E402
"""UI tests for the document Sidebar container."""

import gi

gi.require_version("Gtk", "4.0")

from unittest.mock import MagicMock

import pytest
from gi.repository import Gtk

from rayforge.doceditor.tree.sidebar import Sidebar


@pytest.mark.ui
def test_measure_allows_shrinking_to_minimum_with_usable_natural_width():
    sidebar = Sidebar(MagicMock())

    minimum, natural, _, _ = sidebar.measure(Gtk.Orientation.HORIZONTAL, -1)

    assert minimum == Sidebar._MIN_WIDTH
    assert natural >= Sidebar._NATURAL_WIDTH
