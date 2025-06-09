# Desktop Stream & Light Control

A Raspberry Pi application that streams your desktop and allows remote control of a smart light.

## Features

- Live desktop streaming
- Remote light control with cooldown period
- Responsive web interface
- Automatic startup on boot

## Prerequisites

- Raspberry Pi (any recent model)
- USB webcam or Pi Camera
- Smart light bulb or smart plug
- Python 3.7 or higher
- FFmpeg

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/desktop-stream.git
   cd desktop-stream
   ```

2. Install system dependencies:
   ```bash
   sudo apt-get update
   sudo apt-get install -y python3-pip ffmpeg
   ```

3. Install Python dependencies:
   ```bash
   pip3 install -r requirements.txt
   ```

4. Set up the systemd service:
   ```bash
   sudo cp desktop-stream.service /etc/systemd/system/
   sudo systemctl daemon-reload
   sudo systemctl enable desktop-stream
   sudo systemctl start desktop-stream
   ```

## Configuration

1. Edit `app.py` to implement your specific smart light API in the `toggle_light()` function.

2. Adjust the video stream settings in `app.py` if needed:
   - Resolution
   - Frame rate
   - Quality

## Usage

1. Access the web interface at `http://<raspberry-pi-ip>:5000`
2. View the desktop stream
3. Use the toggle button to control the light

## Security Notes

- The application runs on port 5000 by default
- Consider setting up a reverse proxy with SSL
- Implement authentication if exposing to the internet
- Keep your smart light API credentials secure

## Troubleshooting

1. Check the logs:
   ```bash
   sudo journalctl -u desktop-stream
   ```

2. Verify FFmpeg installation:
   ```bash
   ffmpeg -version
   ```

3. Check if the service is running:
   ```bash
   sudo systemctl status desktop-stream
   ```

## License

MIT License

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change. 