import json
import os
import urllib.request
from datetime import datetime, timezone

API_KEY = os.environ.get("FOOTBALL_DATA_API_KEY", "").strip()
TEAM_ID = 86  # Real Madrid CF
OUTPUT_FILE = "matches.json"


def fetch_json(url):
    req = urllib.request.Request(
        url,
        headers={"X-Auth-Token": API_KEY, "User-Agent": "Mozilla/5.0"}
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    if not API_KEY:
        raise RuntimeError("Missing FOOTBALL_DATA_API_KEY secret.")

    finished = fetch_json(
        f"https://api.football-data.org/v4/teams/{TEAM_ID}/matches?status=FINISHED&limit=5"
    ).get("matches", [])

    scheduled = fetch_json(
        f"https://api.football-data.org/v4/teams/{TEAM_ID}/matches?status=SCHEDULED,TIMED&limit=5"
    ).get("matches", [])

    matches = []

    for m in finished[-2:]:
        ft = m.get("score", {}).get("fullTime", {})
        matches.append({
            "competition": m.get("competition", {}).get("name", "Football"),
            "date": m.get("utcDate"),
            "home": m.get("homeTeam", {}).get("shortName") or m.get("homeTeam", {}).get("name"),
            "away": m.get("awayTeam", {}).get("shortName") or m.get("awayTeam", {}).get("name"),
            "homeScore": ft.get("home"),
            "awayScore": ft.get("away")
        })

    for m in scheduled[:3]:
        matches.append({
            "competition": m.get("competition", {}).get("name", "Football"),
            "date": m.get("utcDate"),
            "home": m.get("homeTeam", {}).get("shortName") or m.get("homeTeam", {}).get("name"),
            "away": m.get("awayTeam", {}).get("shortName") or m.get("awayTeam", {}).get("name")
        })

    payload = {
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "matches": matches
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
        f.write("\n")

    print(f"Saved {len(matches)} matches to {OUTPUT_FILE}.")


if __name__ == "__main__":
    main()
