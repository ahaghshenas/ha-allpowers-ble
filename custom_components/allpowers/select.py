"""Allpowers BLE integration select platform."""

from .ble_lib import AllpowersBLE

from homeassistant.components.select import SelectEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .coordinator import AllpowersBLECoordinator
from .models import AllpowersBLEData


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the platform for Allpowers."""
    data: AllpowersBLEData = entry.runtime_data
    async_add_entities(
        [
            AllpowersFrequencySelect(
                data.coordinator,
                data.device,
                entry.title,
            )
        ]
    )


class AllpowersFrequencySelect(
    CoordinatorEntity[AllpowersBLECoordinator], SelectEntity
):
    """Frequency selector for the AC output."""

    _attr_has_entity_name = True
    _attr_translation_key = "ac_frequency_select"
    _attr_options = ["50", "60"]

    def __init__(
        self,
        coordinator: AllpowersBLECoordinator,
        device: AllpowersBLE,
        name: str,
    ) -> None:
        """Initialize the select."""
        super().__init__(coordinator)
        self._coordinator = coordinator
        self._device = device
        self._attr_unique_id = f"{device.address}_ac_frequency_select"
        self._attr_device_info = DeviceInfo(
            name=name,
            connections={(dr.CONNECTION_BLUETOOTH, device.address)},
        )
        self._attr_current_option = str(
            getattr(self._device, "ac_frequency_hz", 50)
        )

    @callback
    def _handle_coordinator_update(self) -> None:
        """Handle updated data from the coordinator."""
        freq_hz = getattr(self._device, "ac_frequency_hz", 50)
        self._attr_current_option = str(int(freq_hz) if freq_hz else 50)
        self.async_write_ha_state()

    @property
    def available(self) -> bool:
        """Unavailable if coordinator isn't connected."""
        return self._coordinator.connected and super().available

    async def async_select_option(self, option: str) -> None:
        """Change the selected option."""
        hz = int(option)
        await self._device.set_ac_frequency(hz)
        self._attr_current_option = option
        self.async_write_ha_state()
