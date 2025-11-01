# @file librespot-display.py
# @author James Bennion-Pedley
# @brief CLI for listening to Raspotify messages
# @date 29/03/2025
#
# @copyright Copyright (c) 2025

# ---------------------------------- Imports --------------------------------- #

import argparse
import os

import board
import digitalio
from PIL import Image, ImageDraw, ImageFont

import adafruit_ssd1306

# --------------------------------- Constants -------------------------------- #

__version__ = "0.0.1"
script_dir = os.path.dirname(os.path.realpath(__file__))


WIDTH = 128
HEIGHT = 32
BORDER = 5

# --------------------------------- Helpers ---------------------------------- #


def clear():
    i2c = board.I2C()  # uses board.SCL and board.SDA
    oled_reset = digitalio.DigitalInOut(board.D4)
    oled = adafruit_ssd1306.SSD1306_I2C(WIDTH, HEIGHT, i2c, addr=0x3C, reset=oled_reset)

    oled.fill(0)
    oled.show()


def display(text):
    i2c = board.I2C()  # uses board.SCL and board.SDA
    oled_reset = digitalio.DigitalInOut(board.D4)
    oled = adafruit_ssd1306.SSD1306_I2C(WIDTH, HEIGHT, i2c, addr=0x3C, reset=oled_reset)
    # Create blank image for drawing.
    # Make sure to create image with mode '1' for 1-bit color.
    image = Image.new("1", (oled.width, oled.height))

    # Get drawing object to draw on image.
    draw = ImageDraw.Draw(image)

    # Draw a white background
    draw.rectangle((0, 0, oled.width, oled.height), outline=255, fill=255)

    # Draw a smaller inner rectangle
    draw.rectangle(
        (BORDER, BORDER, oled.width - BORDER - 1, oled.height - BORDER - 1),
        outline=0,
        fill=0,
    )

    # Load default font.
    font = ImageFont.load_default()

    # Draw Some Text
    bbox = font.getbbox(text)
    (font_width, font_height) = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(
        (oled.width // 2 - font_width // 2, oled.height // 2 - font_height // 2),
        text,
        font=font,
        fill=255,
    )

    # Display image
    oled.image(image)
    oled.show()


# -------------------------------- Entry Point ------------------------------- #


def main(argv=None):
    # Argument parser
    parser = argparse.ArgumentParser(
        description="librespot-display.py v%s - \
        Raspotify Listener"
        % __version__,
        prog="librespot-display",
    )

    parser.add_argument("msg", type=str, help="player event string")

    # Parse argument tree
    nsargs = parser.parse_args(argv)
    args = vars(nsargs)

    if args["msg"] in ["session_connected"]:
        print("Connected")
        display("Connected")
    elif args["msg"] in ["session_disconnected"]:
        print("Disconnected")
        clear()


if __name__ == "__main__":
    main()
