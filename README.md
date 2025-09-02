# lastfm-auto-scrobbler

This script allows you to safely upload large numbers of scrobbles to your Last.fm account using the official API. It supports batching, delays, and dynamic timestamps to avoid rate limits.

---

## Features

- Upload thousands of tracks in batches  
- Automatically sets unique timestamps for each scrobble  
- Supports uploading 500 unique artists or 10k songs  
- Safe delays between batches to avoid rate limiting  
- Fully compatible with your main Last.fm account  

---

## Requirements

- Python 3.10+  
- `requests` library  

Install `requests` if you don’t have it:

```bash
pip install requests

 1️⃣ Get an API Key and Secret MAKE SURE NEVER TO SHARE ANY OF THESE KEYS WITH ANYONE!!!!!!!!!!!!!

Go to Last.fm API page

Log in with your account.

Fill in the app name, description, and website (can be placeholder).

Click Create API account.

Copy your API Key and API Secret — you’ll need them in the next steps.

2️⃣ Get a Token

Open this URL in your browser (replace YOUR_API_KEY with your actual API Key):

https://www.last.fm/api/auth/?api_key=YOUR_API_KEY&cb=http://example.com


Log in with your Last.fm account if prompted.

Click Authorize to allow the app access.

After authorization, the page will redirect to the callback URL (http://example.com/?token=YOUR_TOKEN) — the token parameter in the URL is your token.

Example URL: http://example.com/?token=abc123 → abc123 is your token.

3️⃣ Exchange the Token for a Session Key

Make a POST request (or use a small Python snippet) to the Last.fm API method auth.getSession using your API Key, API Secret, and the token you just got.

Example in Python:

import hashlib
import requests

API_KEY = "YOUR_API_KEY"
API_SECRET = "YOUR_API_SECRET"
TOKEN = "YOUR_TOKEN"

# Generate API signature
params = {
    "api_key": API_KEY,
    "method": "auth.getSession",
    "token": TOKEN,
}
sig_str = "".join(f"{k}{params[k]}" for k in sorted(params)) + API_SECRET
api_sig = hashlib.md5(sig_str.encode("utf-8")).hexdigest()

# Make the request
response = requests.get(
    "http://ws.audioscrobbler.com/2.0/",
    params={**params, "api_sig": api_sig, "format": "json"}
)

print(response.json())


The response will contain your session key:

{
    "session": {
        "name": "yourusername",
        "key": "YOUR_SESSION_KEY",
        "subscriber": 0
    }
}


Copy the key value — this is your SESSION_KEY to paste into your script.

Then add your keys into the designated area of the script

NEXT
Create a Text File

Open a text editor:

Windows: Notepad or Notepad++

Mac: TextEdit (plain text mode)

Linux: gedit, nano, etc.

Save the file as something like:

lilpeep_10k.txt

3️⃣ Format Each Line

Each line should follow this structure:

TIMESTAMP::Artist::Track::Album


TIMESTAMP: Unix timestamp (integer). Can start anywhere; the script will handle updates.

Artist: Artist name

Track: Song name

Album: Album name

Example:

1746894202::Lil Peep::Star Shopping::Come Over When You’re Sober
1746894233::Lil Peep::Awful Things::Come Over When You’re Sober
1746894264::Lil Peep::Benz Truck::Come Over When You’re Sober


Tip: Keep one song per line.

4️⃣ Repeat for All Songs

Add as many lines as you want (e.g., 10,000 for large uploads).

Make sure no line is empty.

5️⃣ Save the File

Make sure it’s saved in plain text (.txt)

Example: lilpeep_10k.txt

Place it in the same folder as your bulk_scrobble.py script.

6️⃣ Optional: Generate Automatically (Python Example)

If you want to generate a large file automatically with placeholders:

with open("lilpeep_10k.txt", "w", encoding="utf-8") as f:
    for i in range(1, 10001):
        f.write(f"{1746894200+i}::Lil Peep::Song {i}::Album {i}\n")


This will create 10,000 lines with fake song names.

You can replace Song {i} and Album {i} with real titles if desired.

Once your .txt is ready, you can use it directly with your script:

FILENAME = "lilpeep_10k.txt"


Make sure these files are in the same folder and next open cmd and type -python bulk_scrobble.py- (no dashes)
Enjoy!!!
