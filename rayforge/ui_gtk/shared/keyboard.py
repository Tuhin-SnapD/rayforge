import sys

from gi.repository import Gdk

if sys.platform == "darwin":
    PRIMARY_MODIFIER_MASK = Gdk.ModifierType(0)
    for mask_name in ("META_MASK", "SUPER_MASK", "MOD2_MASK"):
        mask = getattr(Gdk.ModifierType, mask_name, None)
        if mask is not None:
            PRIMARY_MODIFIER_MASK |= mask
    if PRIMARY_MODIFIER_MASK == 0:
        PRIMARY_MODIFIER_MASK = Gdk.ModifierType.CONTROL_MASK
    PRIMARY_ACCEL = "<Meta>"
    PRIMARY_KEY_NAME = "Cmd"
else:
    PRIMARY_MODIFIER_MASK = Gdk.ModifierType.CONTROL_MASK
    PRIMARY_ACCEL = "<Primary>"
    PRIMARY_KEY_NAME = "Ctrl"


def is_primary_modifier(state: Gdk.ModifierType) -> bool:
    return bool(state & PRIMARY_MODIFIER_MASK)


def is_primary_keyval(keyval: int) -> bool:
    if sys.platform == "darwin":
        command_key = getattr(Gdk, "KEY_Command", None)
        primary_keys = [
            Gdk.KEY_Meta_L,
            Gdk.KEY_Meta_R,
            Gdk.KEY_Super_L,
            Gdk.KEY_Super_R,
        ]
        if command_key is not None:
            primary_keys.append(command_key)
        return keyval in primary_keys
    return keyval in (Gdk.KEY_Control_L, Gdk.KEY_Control_R)


# A shortcut specification is either a single accelerator string or a tuple
# of accelerators that all trigger the same action.
ShortcutSpec = str | tuple[str, ...]


def iter_accels(spec: ShortcutSpec) -> tuple[str, ...]:
    """Return every accelerator string in a shortcut specification."""
    if isinstance(spec, str):
        return (spec,)
    return tuple(spec)


def display_accel(spec: ShortcutSpec) -> str:
    """Return the accelerator to show for a shortcut specification."""
    return iter_accels(spec)[0]
