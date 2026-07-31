"""Allpowers BLE integration switch platform."""

from .ble_lib import AllpowersBLE

from homeassistant.components.switch import SwitchEntity, SwitchEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .coordinator import AllpowersBLECoordinator
from .models import AllpowersBLEData

AC_DESCRIPTION = SwitchEntityDescription(
    key="ac_on",
    translation_key="ac_on",
    name="AC Output",
)

DC_DESCRIPTION = SwitchEntityDescription(
    key="dc_on",
    translation_key="dc_on",
    name="DC Output",
)

LIGHT_DESCRIPTION = SwitchEntityDescription(
    key="light_on",
    translation_key="light_on",
    name="Light",
)

SWITCH_DESCRIPTIONS = [
    AC_DESCRIPTION,
    DC_DESCRIPTION,
    LIGHT_DESCRIPTION,
]


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the platform for Allpowers."""
    data: AllpowersBLEData = entry.runtime_data
    async_add_entities(
        AllpowersBLESwitch(
            data.coordinator,
            data.device,
            entry.title,
            description,
        )
        for description in SWITCH_DESCRIPTIONS
    )


class AllpowersBLESwitch(CoordinatorEntity[AllpowersBLECoordinator], SwitchEntity):
    """Generic switch for Allpowers."""

    _attr_has_entity_name = True

    def __init__(
        self,
        coordinator: AllpowersBLECoordinator,
        device: AllpowersBLE,
        name: str,
        description: SwitchEntityDescription,
    ) -> None:
        """Initialize the switch."""
        super().__init__(coordinator)
        self._coordinator = coordinator
        self._device = device
        self._key = description.key
        self.entity_description = description
        self._attr_unique_id = f"{device.address}_{self._key}"
        self._attr_device_info = DeviceInfo(
            name=name,
            connections={(dr.CONNECTION_BLUETOOTH, device.address)},
        )
        self._attr_is_on = getattr(self._device, self._key)

    @callback
    def _handle_coordinator_update(self) -> None:
        """Handle updated data from the coordinator."""
        self._attr_is_on = getattr(self._device, self._key)
        self.async_write_ha_state()

    @property
    def available(self) -> bool:
        """Unavailable if coordinator isn't connected."""
        return self._coordinator.connected and super().available

    async def async_turn_on(self, **kwargs) -> None:
        """Turn the switch on."""
        if self._key == "ac_on":
            await self._device.set_ac(True)
        elif self._key == "dc_on":
            await self._device.set_dc(True)
        elif self._key == "light_on":
            await self._device.set_torch(True)
        self._attr_is_on = True
        self.async_write_ha_state()

    async def async_turn_off(self, **kwargs) -> None:
        """Turn the switch off."""
        if self._key == "ac_on":
            await self._device.set_ac(False)
        elif self._key == "dc_on":
            await self._device.set_dc(False)
        elif self._key == "light_on":
            await self._device.set_torch(False)
        self._attr_is_on = False
        self.async_write_ha_state()
