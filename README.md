# raspotify-squishbox

Raspotify Customisations / Integration for my Squishbox Zero boards.

# Setup Steps

1. Image device, run `sudo apt-update -y && sudo-apt-upgrade -y`

2. Setup soundcard by modifying `/boot/firmware/config.txt`:

```txt
# dtparam=audio=on
dtparam=i2c_arm=on
dtoverlay=hifiberry-dac
```

3. Setup I2C display

```bash
sudo raspi-config # I2C enable
sudo apt-get install python3-pip
sudo apt-get install python3-pil
sudo apt-get install python3-numpy
sudo pip3 install adafruit-circuitpython-ssd1306 --break-system-packages
```

4. Install Raspotify

```bash
sudo apt-get -y install curl && curl -sL https://dtcooper.github.io/raspotify/install.sh | sh
```

5. Apply Raspotify config to `/etc/raspotify/conf`

6. Modify Systemd service to unproctect `proc` (`/usr/lib/systemd/system/raspotify.service`)

7. Add listener scripts

- `chmod +x librespot-event.sh`.
- place both `librespot-event.sh` and `librespot-display.py` under `/usr/bin`.

6. Enable RAM overlayFS
