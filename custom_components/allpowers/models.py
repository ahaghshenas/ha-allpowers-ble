"""The Allpowers BLE integration models."""
from __future__ import annotations

from dataclasses import dataclass

from allpowers_ble import AllpowersBLE

from .coordinator import AllpowersBLECoordinator


@dataclass
class AllpowersBLEData:
    """Data for the Allpowers BLE integration."""

    title: str
    device: AllpowersBLE
    coordinator: AllpowersBLECoordinator
