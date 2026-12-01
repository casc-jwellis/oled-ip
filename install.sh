#!/usr/bin/env bash
# Set up the venv and a systemd service that starts the OLED IP display at boot.
set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"
RUN_USER="${SUDO_USER:-$USER}"

python3 -m venv "$DIR/venv"
"$DIR/venv/bin/pip" install --upgrade luma.oled

sudo tee /etc/systemd/system/oled-ip.service > /dev/null <<UNIT
[Unit]
Description=Show IP address on OLED
After=network-online.target
Wants=network-online.target

[Service]
ExecStart=$DIR/venv/bin/python $DIR/oled_ip.py
Restart=on-failure
User=$RUN_USER

[Install]
WantedBy=multi-user.target
UNIT

sudo systemctl daemon-reload
sudo systemctl enable --now oled-ip
systemctl --no-pager status oled-ip
