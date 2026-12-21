# garmin-coach

A personal fitness dashboard and coach built on my own Garmin data.

## Setup

1. Create a Garmin Personal API key: Garmin Connect (web) > Settings > Personal API Key.
2. Copy `.env.example` to `.env` and add your key. Never commit `.env`.
3. Create a virtual environment and install requirements:
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
4. Test the connection:
   python garmin_client.py

## Notes

- This is a personal project and is not affiliated with Garmin.
- Your API key is like a password. Keep it in `.env` only, and never share it or commit it.
