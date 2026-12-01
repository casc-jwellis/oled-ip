# oled-ip

Shows a Raspberry Pi's hostname and IP address on a 0.91" 128×32 SSD1306 I2C OLED display. The display refreshes every 10 seconds, so it catches up if the network connects late or the IP changes.

Built for a Raspberry Pi 5 running Raspberry Pi OS Bookworm.

## Wiring

| OLED | Pi pin |
|------|--------|
| VCC  | 1 (3.3V) |
| GND  | 6 |
| SDA  | 3 (GPIO2) |
| SCL  | 5 (GPIO3) |

## Install

Enable I2C and check that the display shows up (usually at `3c`):

```bash
sudo raspi-config nonint do_i2c 0
sudo apt install -y i2c-tools python3-venv git
i2cdetect -y 1
```

Clone the repo and run the installer. It creates a Python venv, installs `luma.oled`, and sets up a systemd service that starts the display at boot:

```bash
git clone https://github.com/casc-jwellis/oled-ip.git ~/oled-ip
cd ~/oled-ip
./install.sh
```

## Settings

Edit the constants at the top of `oled_ip.py`, then run `sudo systemctl restart oled-ip`:

- `I2C_ADDRESS`: `0x3C` for most modules; some use `0x3D`.
- `FONT_SIZE`: 18 is the largest that fits two lines. Long IPs shrink automatically to fit.
- `FONT_PATH`: use `DejaVuSans-Bold.ttf` for bold text.
- `REFRESH_SECONDS`: how often the IP is checked.

## Service commands

```bash
systemctl status oled-ip
sudo systemctl stop oled-ip
sudo systemctl disable oled-ip
```
