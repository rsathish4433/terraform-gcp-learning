# Learning Journey Web UI

The web interface provides a generic browser-based way to enter the same records
used by the existing CLI. It reads and writes `learning_progress.db`, so records
created in either interface appear in both.

## Start the app

```bash
python3 -m pip install -r requirements.txt
python3 web_app.py
```

Open <http://127.0.0.1:5000>.

The original CLI remains available:

```bash
python3 tracker.py progress
python3 interactive_tracker.py
```

## Customize the app

The interface uses generic learning terminology by default. Set environment
variables before starting it to change its branding or storage location:

```bash
export TRACKER_APP_TITLE="My 100-Day Challenge"
export TRACKER_APP_SUBTITLE="Build a project and learn something every day."
export TRACKER_DB_PATH="$HOME/my-challenge.db"
python3 web_app.py
```

Optional runtime settings:

- `TRACKER_HOST` (default `127.0.0.1`)
- `TRACKER_PORT` (default `5000`)
- `TRACKER_DEBUG=true` enables Flask debug mode
- `TRACKER_SECRET_KEY` should be set when the app is exposed beyond local use

The app supports daily progress, exercises, resources, notes, and commit entries.
