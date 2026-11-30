from enum import Enum


class BusType(Enum):
    """Enumeration of all supported bus types

    :cvar onetoM: One master at a time
    :cvar NtoM: Parallel (N to M)
    :cvar AXI: AXI
    """

    onetoM = "onetoM"
    NtoM = "NtoM"
    AXI = "AXI"
