import requests
import time
import hashlib

API_KEY = "Your api key"
API_SECRET = "api secret"
SESSION_KEY = "session key"
FILENAME = "Your text file"

def sign(params):
    keys = "".join(f"{k}{params[k]}" for k in sorted(params) if k != "format")
    return hashlib.md5((keys + API_SECRET).encode("utf-8")).hexdigest()

def scrobble_batch(batch):
    params = {"method": "track.scrobble", "api_key": API_KEY, "sk": SESSION_KEY, "format": "json"}
    for i, (ts, artist, track, album) in enumerate(batch):
        params[f"artist[{i}]"] = artist
        params[f"track[{i}]"] = track
        params[f"timestamp[{i}]"] = ts
        params[f"album[{i}]"] = album
    params["api_sig"] = sign(params)
    r = requests.post("http://ws.audioscrobbler.com/2.0/", data=params)
    print(r.json())

def main():
    with open(FILENAME, "r", encoding="utf-8") as f:
        lines = [line.strip().split("::") for line in f if "::" in line]

    batch, count = [], 0
    for line in lines:
        batch.append(line)
        if len(batch) == 50:  # send every 50
            scrobble_batch(batch)
            count += len(batch)
            print(f"Uploaded {count} scrobbles...")
            batch = []
            time.sleep(7)  # short pause
    if batch:
        scrobble_batch(batch)
        count += len(batch)
        print(f"Uploaded {count} scrobbles...")

if __name__ == "__main__":
    main()
