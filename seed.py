import csv
from config import db, app
from models import Episode, Guest, Appearance

def seed():
    with app.app_context():
        # Clear existing data
        Appearance.query.delete()
        Episode.query.delete()
        Guest.query.delete()
        db.session.commit()

        # --- Seed Episodes ---
        episodes_data = [
            {"number": 1, "date": "1/11/99"},
            {"number": 2, "date": "1/12/99"},
            {"number": 3, "date": "1/13/99"}
        ]
        episodes = [Episode(**ep) for ep in episodes_data]
        db.session.add_all(episodes)

        # --- Seed Guests ---
        guests_data = [
            {"name": "Michael J. Fox", "occupation": "actor"},
            {"name": "Sandra Bernhard", "occupation": "comedian"},
            {"name": "Tracey Ullman", "occupation": "television actress"}
        ]
        guests = [Guest(**guest) for guest in guests_data]
        db.session.add_all(guests)
        db.session.commit()  # Commit to get IDs

        # --- Seed Appearances ---
        appearances_data = [
            {"episode_id": 1, "guest_id": 1, "rating": 4},
            {"episode_id": 2, "guest_id": 2, "rating": 5},
            {"episode_id": 2, "guest_id": 3, "rating": 3}
        ]
        appearances = [Appearance(**ap) for ap in appearances_data]
        db.session.add_all(appearances)
        db.session.commit()

        print("Database seeded successfully!")

if __name__ == "__main__":
    seed()
