"""The laser-head selection VarSet variable."""

from collections.abc import Callable
from gettext import gettext as _
from typing import Any

from rayforge.core.capability import MachineCapability
from rayforge.core.varset import HeadChoiceVar


class LaserHeadVar(HeadChoiceVar):
    """A HeadChoiceVar restricted to the machine's laser heads."""

    def __init__(
        self,
        key: str = "selected_head_uid",
        label: str = _("Laser Head"),
        description: str | None = None,
        default: str | None = None,
        value: str | None = None,
        *,
        visible_when: "Callable[[dict[str, Any]], bool] | None" = None,
        sensitive_when: "Callable[[dict[str, Any]], bool] | None" = None,
    ):
        """
        Initializes a new LaserHeadVar instance.

        Args:
            key: The unique machine-readable identifier.
            label: The human-readable name for the UI.
            description: A longer, human-readable description.
            default: The default value (a laser head UID).
            value: The initial value. If provided, it overrides the default.
            visible_when: Optional callable that receives a dict of all
                          current var values in the widget and returns True
                          when this var's row should be visible.
            sensitive_when: Optional callable that receives a dict of all
                            current var values in the widget and returns
                            True when this var's row should be interactive.
        """
        super().__init__(
            key=key,
            label=label,
            capability=MachineCapability.LASER,
            description=description,
            default=default,
            value=value,
            visible_when=visible_when,
            sensitive_when=sensitive_when,
        )
