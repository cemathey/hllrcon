from importlib import import_module
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .factions import AnyFaction, HLLFaction, HLLVFaction
    from .game_modes import (
        AnyGameMode,
        GameModeScale,
        HLLGameMode,
        HLLVGameMode,
    )
    from .layers import (
        AnyLayer,
        HLLLayer,
        HLLVLayer,
        TimeOfDay,
        Weather,
    )
    from .layouts import (
        AnyLayout,
        Grid,
        HardCaptureZone,
        HLLLayout,
        HLLVLayout,
        Objective,
        Sector,
        SoftCaptureZone,
    )
    from .loadouts import (
        HLLLoadout,
        HLLLoadoutId,
        HLLLoadoutItem,
        HLLVLoadoutItem,
    )
    from .maps import AnyMap, CardinalDirection, HLLMap, HLLVMap, Orientation
    from .roles import AnyRole, HLLRole, HLLVRole, RoleType
    from .teams import AnyTeam, HLLTeam, HLLVTeam
    from .vehicles import (
        AnyVehicle,
        AnyVehicleSeat,
        HLLVehicle,
        HLLVehicleSeat,
        HLLVVehicle,
        HLLVVehicleSeat,
        VehicleSeatType,
        VehicleType,
    )
    from .weapons import (
        AnyWeapon,
        HLLVWeapon,
        HLLWeapon,
        WeaponType,
    )

__all__ = (
    "AnyFaction",
    "AnyGameMode",
    "AnyLayer",
    "AnyLayout",
    "AnyMap",
    "AnyRole",
    "AnyTeam",
    "AnyVehicle",
    "AnyVehicleSeat",
    "AnyWeapon",
    "CardinalDirection",
    "GameModeScale",
    "Grid",
    "HLLFaction",
    "HLLGameMode",
    "HLLLayer",
    "HLLLayout",
    "HLLLoadout",
    "HLLLoadoutId",
    "HLLLoadoutItem",
    "HLLMap",
    "HLLRole",
    "HLLTeam",
    "HLLVFaction",
    "HLLVGameMode",
    "HLLVLayer",
    "HLLVLayout",
    "HLLVLoadoutItem",
    "HLLVMap",
    "HLLVRole",
    "HLLVTeam",
    "HLLVVehicle",
    "HLLVVehicleSeat",
    "HLLVWeapon",
    "HLLVehicle",
    "HLLVehicleSeat",
    "HLLWeapon",
    "HardCaptureZone",
    "Objective",
    "Orientation",
    "RoleType",
    "Sector",
    "SoftCaptureZone",
    "TimeOfDay",
    "VehicleSeatType",
    "VehicleType",
    "WeaponType",
    "Weather",
)

# Each of these submodules is large (thousands of lines of generated data
# tables) and otherwise fully self-contained, so we only import the one that
# actually owns a requested name instead of eagerly importing all of them.
#
# Keep this in sync with __all__ and the TYPE_CHECKING imports above: when a
# name is added to a submodule and should be public, add it to all three
# (TYPE_CHECKING import, __all__, and this mapping to its submodule's file
# name without ".py"); when a name or submodule is removed, remove it from
# all three. A name missing from this mapping raises AttributeError on
# access even if it's still listed in __all__.
_SUBMODULE_BY_NAME = {
    "AnyFaction": "factions",
    "HLLFaction": "factions",
    "HLLVFaction": "factions",
    "AnyGameMode": "game_modes",
    "GameModeScale": "game_modes",
    "HLLGameMode": "game_modes",
    "HLLVGameMode": "game_modes",
    "AnyLayer": "layers",
    "HLLLayer": "layers",
    "HLLVLayer": "layers",
    "TimeOfDay": "layers",
    "Weather": "layers",
    "AnyLayout": "layouts",
    "Grid": "layouts",
    "HardCaptureZone": "layouts",
    "HLLLayout": "layouts",
    "HLLVLayout": "layouts",
    "Objective": "layouts",
    "Sector": "layouts",
    "SoftCaptureZone": "layouts",
    "HLLLoadout": "loadouts",
    "HLLLoadoutId": "loadouts",
    "HLLLoadoutItem": "loadouts",
    "HLLVLoadoutItem": "loadouts",
    "AnyMap": "maps",
    "CardinalDirection": "maps",
    "HLLMap": "maps",
    "HLLVMap": "maps",
    "Orientation": "maps",
    "AnyRole": "roles",
    "HLLRole": "roles",
    "HLLVRole": "roles",
    "RoleType": "roles",
    "AnyTeam": "teams",
    "HLLTeam": "teams",
    "HLLVTeam": "teams",
    "AnyVehicle": "vehicles",
    "AnyVehicleSeat": "vehicles",
    "HLLVehicle": "vehicles",
    "HLLVehicleSeat": "vehicles",
    "HLLVVehicle": "vehicles",
    "HLLVVehicleSeat": "vehicles",
    "VehicleSeatType": "vehicles",
    "VehicleType": "vehicles",
    "AnyWeapon": "weapons",
    "HLLVWeapon": "weapons",
    "HLLWeapon": "weapons",
    "WeaponType": "weapons",
}


def __getattr__(name: str) -> object:
    submodule_name = _SUBMODULE_BY_NAME.get(name)
    if submodule_name is None:
        msg = f"module {__name__!r} has no attribute {name!r}"
        raise AttributeError(msg)
    submodule = import_module(f".{submodule_name}", __name__)
    value = getattr(submodule, name)
    globals()[name] = value
    return value


def __dir__() -> list[str]:
    return sorted(set(globals()) | set(__all__))
