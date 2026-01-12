# lateshow-phase-4-code-challenge
# Late Show API

This is a Flask API for the Late Show TV program.
It manages episodes, guests, and appearances with ratings.

# Setup

1. Install dependencies and activate virtual environment:

pipenv install
pipenv shell


2. Run migrations:

pipenv run flask --app server/app.py db init
pipenv run flask --app server/app.py db migrate -m "create tables"
pipenv run flask --app server/app.py db upgrade


3. Seed the database:

pipenv run python server/seed.py


4. Start the server:

pipenv run python server/app.py


Server runs at: http://127.0.0.1:5555

# API Routes

GET /episodes → list all episodes

GET /episodes/:id → get one episode with appearances

GET /guests → list all guests

POST /appearances → create new appearance with rating (1–5)

# Example POST /appearances

Request body:

{
    "rating": 5,
    "episode_id": 2,
    "guest_id": 3
}


Success returns the new appearance with nested episode and guest.

Invalid rating returns:

{
    "errors": ["validation errors"]
}


# Author: Abdirahman Sheikh