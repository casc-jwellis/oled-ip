#!/usr/bin/env python3
"""Show the Raspberry Pi's IP address on a 0.91" 128x32 SSD1306 I2C OLED."""
import socket
import subprocess
import time

from luma.core.interface.serial import i2c
from luma.core.render import canvas
from luma.oled.device import ssd1306
from PIL import ImageFont

I2C_PORT = 1          # /dev/i2c-1 (GPIO2 = SDA, GPIO3 = SCL)
I2C_ADDRESS = 0x3C    # most 0.91" modules; some use 0x3D
REFRESH_SECONDS = 10
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_SIZE = 18        # bigger = larger text; shrinks automatically if a line won't fit
WIDTH, HEIGHT = 128, 32


def get_ip():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except OSError:
        pass
    try:
        ips = subprocess.check_output(["hostname", "-I"], text=True).split()
        if ips:
            return ips[0]
    except Exception:
        pass
    return "No network"


def fit_font(text, size):
    """Largest font (up to `size`) that fits `text` across the screen."""
    try:
        while size > 8:
            font = ImageFont.truetype(FONT_PATH, size)
            if font.getlength(text) <= WIDTH:
                return font
            size -= 1
        return ImageFont.truetype(FONT_PATH, size)
    except OSError:
        return ImageFont.load_default()


def main():
    device = ssd1306(i2c(port=I2C_PORT, address=I2C_ADDRESS), width=WIDTH, height=HEIGHT)
    hostname = socket.gethostname()

    try:
        while True:
            ip = get_ip()
            with canvas(device) as draw:
                draw.text((0, -3), hostname, font=fit_font(hostname, FONT_SIZE), fill="white")
                draw.text((0, 15), ip, font=fit_font(ip, FONT_SIZE), fill="white")
            time.sleep(REFRESH_SECONDS)
    except KeyboardInterrupt:
        device.clear()


if __name__ == "__main__":
    main()
