from flask import Flask, render_template, Response, jsonify, request
import cv2
import numpy as np
import subprocess
import os
import signal
import json
from datetime import datetime
import logging

app = Flask(__name__)

# Configure logging
logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Global variables
ffmpeg_process = None
light_state = False
last_toggle_time = None
TOGGLE_COOLDOWN = 5  # seconds

def start_ffmpeg_stream():
    global ffmpeg_process
    if ffmpeg_process is None:
        # Adjust resolution and quality as needed
        command = [
            'ffmpeg',
            '-f', 'x11grab',
            '-r', '30',
            '-s', '1920x1080',
            '-i', ':0.0',
            '-f', 'mpegts',
            '-codec:v', 'mpeg1video',
            '-s', '800x600',
            '-b:v', '1000k',
            '-bf', '0',
            '-muxdelay', '0.001',
            'http://localhost:8081/supersecret'
        ]
        ffmpeg_process = subprocess.Popen(command)
        logging.info("FFmpeg stream started")

def stop_ffmpeg_stream():
    global ffmpeg_process
    if ffmpeg_process is not None:
        ffmpeg_process.terminate()
        ffmpeg_process = None
        logging.info("FFmpeg stream stopped")

def toggle_light():
    global light_state, last_toggle_time
    current_time = datetime.now()
    
    if last_toggle_time is not None:
        time_diff = (current_time - last_toggle_time).total_seconds()
        if time_diff < TOGGLE_COOLDOWN:
            return False, f"Please wait {TOGGLE_COOLDOWN - time_diff:.1f} seconds before toggling again"
    
    # TODO: Implement your specific smart light API call here
    # This is a placeholder for the actual implementation
    light_state = not light_state
    last_toggle_time = current_time
    
    logging.info(f"Light toggled to: {light_state}")
    return True, "Light toggled successfully"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(
        'http://localhost:8081/supersecret',
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )

@app.route('/toggle_light', methods=['POST'])
def toggle_light_endpoint():
    success, message = toggle_light()
    return jsonify({
        'success': success,
        'message': message,
        'light_state': light_state
    })

@app.route('/light_state')
def get_light_state():
    return jsonify({'light_state': light_state})

def cleanup():
    stop_ffmpeg_stream()

if __name__ == '__main__':
    try:
        start_ffmpeg_stream()
        app.run(host='0.0.0.0', port=5000, debug=False)
    finally:
        cleanup() 