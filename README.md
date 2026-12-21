# Garmin API Starter

Get your own Garmin data out of Garmin Connect, using Garmin's free Personal API.
This is the first step of my "build my own fitness coach" series.

You do not need to be a programmer to follow this. Each step tells you exactly what to click or type.

---

## What you need

- A Garmin watch and a Garmin Connect account
- A Mac (Windows notes are included where steps differ)
- About 20 minutes

---

## Step 1: Get your Garmin Personal API key

1. Go to connect.garmin.com in your browser and sign in.
2. Open Settings, then Personal API Key (near the bottom of the list).
3. Click Create Key.
4. Copy the key straight away and save it in a password manager.

Your key is like a password to your Garmin account. Never share it, post it, or paste it into a chat.
If you lose it, delete it in Garmin and create a new one.

---

## Step 2: Install the tools (one time only)

1. Python: download and install it from python.org/downloads.
2. VS Code (optional, for viewing the files): download it from code.visualstudio.com.
   On a Mac, drag it into your Applications folder after downloading.

To check Python installed, open Terminal (Cmd + Space, type "Terminal") and run:

    python3 --version

You should see a version number such as Python 3.13.

---

## Step 3: Download this project

1. At the top of this page, click the green Code button, then Download ZIP.
2. Unzip it and move the folder somewhere easy, such as your Documents folder.
3. In Terminal, go into the folder (change the path if you put it elsewhere):

       cd ~/Documents/garmin-api-starter-main

---

## Step 4: Set up the project

Run these one at a time:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

On Windows, use `.venv\Scripts\activate` instead of the `source` line.

You will see `(.venv)` at the start of the line. That means the project's tools are active.
Run the `source` line again whenever you open a new Terminal window.

---

## Step 5: Add your key safely

**Mac:** run this, then paste your key when asked and press Enter. Nothing will appear as you paste; that is normal.

    read -s "?Paste your Garmin key: " KEY && echo "GARMIN_API_KEY=$KEY" > .env && unset KEY && chmod 600 .env && echo "Saved"

**Windows (or if the command above does not work):**

1. In the project folder, make a copy of `.env.example` and name the copy `.env`.
2. Open `.env` in VS Code or Notepad and paste your key after the equals sign, with no spaces or quote marks:

       GARMIN_API_KEY=your-key-here

3. Save and close the file.

Either way, your key is saved in a private file called `.env` on your own computer. It is never uploaded anywhere.

---

## Step 6: Test the connection

    python garmin_client.py

If you see `Token OK`, you are connected to your Garmin data.

---

## If something goes wrong

- 401 Unauthorized: the key was copied incorrectly, pasted twice, or deleted in Garmin. Repeat Step 5, pasting once. If it still fails, create a new key in Garmin.
- command not found: python: try `python3 garmin_client.py` instead.
- No module named requests: you are not in the project's environment. Run `source .venv/bin/activate`, then try again.

---

## Notes

- This is a personal project and is not affiliated with Garmin.
- Your API key is like a password. Keep it in `.env` only, and never share it or commit it.
- More steps (pulling runs, sleep and heart rate) are coming as the series continues.
