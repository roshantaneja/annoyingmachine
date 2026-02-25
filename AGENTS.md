# AGENTS.md

## Cursor Cloud specific instructions

### Project overview

Desktop Stream & Light Control — a Python/Flask web app. See `README.md` for general setup. Single service, no monorepo.

### Running the app

```bash
python3 app.py
```

Flask serves on port 5000. The app also spawns an FFmpeg subprocess for desktop streaming.

### Key caveats

- **numpy version**: `requirements.txt` pins `numpy==1.24.3` which is incompatible with Python 3.12+. Install with `pip3 install "numpy>=1.24.3,<2"` instead of strict pin.
- **FFmpeg x11grab**: The app's `start_ffmpeg_stream()` captures display `:0.0`. In the Cloud VM the display is `:1`. FFmpeg will log an error but the Flask server starts and works fine regardless — the light toggle and web UI are fully functional without the video stream.
- **No linter or test suite**: The repo has no configured linter, formatter, or automated tests. Validate changes by running the Flask app and testing endpoints manually (curl or browser).
- **No hot reload**: The app runs with `debug=False`. Restart the process after code changes.

### Testing endpoints

```bash
curl -s http://localhost:5000/light_state
curl -s -X POST http://localhost:5000/toggle_light
curl -s http://localhost:5000/
```
