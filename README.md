# Allpowers BLE - Home Assistant Integration

[![hacs_badge](https://img.shields.io/badge/HACS-Custom-orange.svg)](https://github.com/hacs/integration)

A [Home Assistant](https://www.home-assistant.io/) custom integration for **Allpowers portable power stations** that communicate over Bluetooth Low Energy (BLE).

## Supported Devices

- Allpowers S300 (and variants with BLE name matching `AP S*`)

## Features

- Automatic BLE device discovery
- Real-time push updates (no polling)
- 4 sensor entities per device:
  - **Power Import** (W) — incoming power from solar/mains
  - **Power Export** (W) — outgoing power to connected devices
  - **Battery** (%) — current charge percentage
  - **Minutes Remaining** (min) — estimated time remaining based on current load

## Requirements

- Home Assistant 2024.4.0 or newer
- Bluetooth adapter accessible to Home Assistant
- [HACS](https://hacs.xyz/) (for installation via HACS)

## Installation

### Via HACS (recommended)

1. Open HACS in Home Assistant
2. Click the three-dot menu in the top right and select **Custom repositories**
3. Add `https://github.com/madninjaskillz/ha-allpowers-ble` as an **Integration**
4. Search for **Allpowers BLE** in HACS and install it
5. Restart Home Assistant

### Manual

1. Download the latest release
2. Copy the `custom_components/allpowers` folder to your Home Assistant `config/custom_components/` directory
3. Restart Home Assistant

## Configuration

### Automatic discovery

If your Allpowers device is powered on and within Bluetooth range, Home Assistant will automatically discover it and prompt you to set it up via a notification.

### Manual setup

1. Go to **Settings → Devices & Services**
2. Click **+ Add Integration**
3. Search for **Allpowers BLE**
4. Select your device from the list of discovered Bluetooth devices

## Troubleshooting

- Ensure your device is powered on and Bluetooth is enabled on your Home Assistant host
- The device must be within Bluetooth range (typically ~10m)
- Only one device connection at a time is supported per device
- If the integration shows unavailable, try reloading the config entry

## Credits

- Integration author: [@9madninjaskillz](https://github.com/madninjaskillz)
- Python BLE library: [allpowers-ble](https://github.com/madninjaskillz/allpowers-ble)

## License

MIT License
