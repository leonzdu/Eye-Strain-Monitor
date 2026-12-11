# Eye Strain Monitor

A real-time computer vision application powered by OpenCV that combines face and eye detection to estimate blinks and track blink rate to monitor eye strain in real time, with video processed entirely on device through iPhone Continuity Camera for accessibility.

## Run

Requires Python 3.10+ and a webcam.

### macOS / Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python eye_strain_monitor.py
```

### Windows

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe eye_strain_monitor.py
```

Press **q** in the camera window to quit.
