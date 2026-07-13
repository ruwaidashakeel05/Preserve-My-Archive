# Memory Archive

A small Flask app for archiving places worth remembering &mdash; a photo, a place name, and a memory note. Inspired by preservemy.world, without the 3D reconstruction part: just the "submit a memory, browse the archive" core.

## What it does

- **Home feed** &mdash; browse all submitted memories as cards (image, place name, note excerpt, date)
- **Search** &mdash; filter the feed by place name
- **Add a memory** &mdash; form with place name, location, date, a note, and an optional photo
- **Detail page** &mdash; full view of one memory, with a delete option
- **SQLite database** &mdash; one `memory` table, no external DB server needed
- **Sample data** &mdash; `seed.py` adds 6 example memories with real (free-license) Unsplash photos, so the feed isn't empty on first run

## Setup

1. Create a virtual environment (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. (Optional) Add sample memories so the feed isn't empty on first launch:
   ```bash
   python3 seed.py
   ```
   Adds 6 sample entries with real Unsplash photos. Safe to re-run &mdash; it skips place names already in the archive.

4. Run the app:
   ```bash
   python3 app.py
   ```

5. Open your browser to **http://127.0.0.1:5000**

The database file `archive.db` and uploaded images are created automatically on first run, inside this folder.

## Project structure

```
memory_archive/
├── app.py                 # Flask app: routes + the Memory model
├── requirements.txt
├── static/
│   ├── css/style.css       # all styling
│   └── uploads/            # uploaded photos land here
└── templates/
    ├── base.html            # shared layout, nav, search bar
    ├── index.html           # home feed
    ├── upload.html          # add-a-memory form
    └── detail.html          # single memory view
```

## Notes / easy next steps

- Right now anyone can delete any entry &mdash; there's no login system. Add Flask-Login if you want real accounts and private entries.
- Max upload size is capped at 8MB in `app.py` (`MAX_CONTENT_LENGTH`).
- To reset the archive, just stop the app and delete `archive.db`. Do this if you ever change what fields `Memory` stores &mdash; SQLite won't auto-update an existing table's columns.
