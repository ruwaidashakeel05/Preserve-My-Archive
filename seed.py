"""
Populates the archive with sample memory entries, using real photos hotlinked
from Unsplash (each one verified as free to use under the Unsplash License).
No image files are downloaded or stored locally -- the app just points at
the Unsplash CDN URL directly, same as any <img src="https://..."> tag.

Usage:
    python seed.py
"""

from app import app, db, Memory

# Each "image_url" is a real, verified-free Unsplash photo. Query params
# (w, h, fit, q) resize/crop them to a consistent 800x600 card size.
UNSPLASH_PARAMS = "?w=800&h=600&fit=crop&q=80"

SAMPLE_MEMORIES = [
    {
        "place_name": "Grandmother's Courtyard",
        "location": "Lahore, Pakistan",
        "note": "The marble was always cool under bare feet, even in June. "
                "We ate breakfast out here every Sunday until the house was sold in 2021. "
                "The neem tree in the corner is probably gone by now too.",
        "memory_date": "1998 - 2021",
        "image_url": "https://images.unsplash.com/photo-1714992889850-a8b1109c2a87" + UNSPLASH_PARAMS,
    },
    {
        "place_name": "Old Town Bakery",
        "location": "Konya, Turkey",
        "note": "Three generations ran this place before the street was widened for the new tram line. "
                "The smell of simit at 6am is the first thing I think of when someone says 'home'.",
        "memory_date": "Closed 2023",
        "image_url": "https://images.unsplash.com/photo-1752564077696-3fb6585217c5" + UNSPLASH_PARAMS,
    },
    {
        "place_name": "Fairy Meadows Trailhead",
        "location": "Nanga Parbat, Pakistan",
        "note": "The path used to fork right at the old wooden bridge. After the flood, "
                "the bridge is gone and hikers now cross half a kilometre downstream.",
        "memory_date": "Before the 2022 floods",
        "image_url": "https://images.unsplash.com/photo-1767729328144-cef54df86ee6" + UNSPLASH_PARAMS,
    },
    {
        "place_name": "Room 214, Lycee Building",
        "location": "Nice, France",
        "note": "Every desk had initials carved into it going back to the 1970s. "
                "The renovation this summer is replacing all the furniture. "
                "A small thing to miss, but I'll miss it.",
        "memory_date": "2015 - 2024",
        "image_url": "https://images.unsplash.com/photo-1635424239131-32dc44986b56" + UNSPLASH_PARAMS,
    },
    {
        "place_name": "Riverside Ghat",
        "location": "Varanasi, India",
        "note": "My grandfather taught me to swim off these steps. The stone is worn smooth "
                "in a shape you can only get from a hundred years of bare feet and prayer.",
        "memory_date": "Ongoing, since childhood",
        "image_url": "https://images.unsplash.com/photo-1741484730838-d8cc2e4a9bf4" + UNSPLASH_PARAMS,
    },
    {
        "place_name": "Wadi Rum Desert Camp",
        "location": "Wadi Rum, Jordan",
        "note": "We slept under more stars than I'd ever seen, in a tent that's since been "
                "replaced by a permanent eco-lodge. Progress, but the sky felt bigger back then.",
        "memory_date": "Spring 2019",
        "image_url": "https://images.unsplash.com/photo-1762254973786-89bdaccce33b" + UNSPLASH_PARAMS,
    },
]


def seed():
    with app.app_context():
        db.create_all()
        added = 0
        for entry in SAMPLE_MEMORIES:
            exists = Memory.query.filter_by(place_name=entry["place_name"]).first()
            if exists:
                continue

            db.session.add(Memory(
                place_name=entry["place_name"],
                location=entry["location"],
                note=entry["note"],
                memory_date=entry["memory_date"],
                image_filename=entry["image_url"],  # full URL stored directly
            ))
            added += 1
        db.session.commit()
        print(f"Added {added} sample memories with Unsplash photos (skipped {len(SAMPLE_MEMORIES) - added} already present).")
        print(f"Total memories in archive: {Memory.query.count()}")


if __name__ == "__main__":
    seed()
