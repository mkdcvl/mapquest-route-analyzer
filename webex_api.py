"""webex_api.py - Sends MapQuest trip summaries to a Webex space (Maxine)."""
import os

import requests
from dotenv import load_dotenv

load_dotenv()

WEBEX_MESSAGES_URL = "https://webexapis.com/v1/messages"
MAX_STEPS = 5  # keep the Webex message short


def format_trip_summary(route):
    """Turn the agreed route dictionary into a Markdown message."""
    unit = route.get("unit", "km")
    lines = [
        "**MapQuest Route Analyzer: Trip Summary**",
        f"- **From:** {route.get('origin', 'N/A')}",
        f"- **To:** {route.get('destination', 'N/A')}",
        f"- **Distance:** {route.get('distance', 0):.2f} {unit}",
        f"- **Travel time:** {route.get('travel_time', 'N/A')}",
    ]
    directions = route.get("directions", [])
    if directions:
        lines.append("")
        lines.append(f"**First {min(len(directions), MAX_STEPS)} directions:**")
        for i, step in enumerate(directions[:MAX_STEPS], start=1):
            lines.append(f"{i}. {step['instruction']} ({step['distance']:.2f} {unit})")
    return "\n".join(lines)


def send_trip_summary(route):
    """POST the trip summary to Webex. Returns True if sent, False otherwise."""
    token = os.getenv("WEBEX_BOT_TOKEN")
    room_id = os.getenv("WEBEX_ROOM_ID")
    if not token or not room_id:
        print("[webex] Missing WEBEX_BOT_TOKEN or WEBEX_ROOM_ID in .env")
        return False

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    payload = {"roomId": room_id, "markdown": format_trip_summary(route)}

    try:
        response = requests.post(
            WEBEX_MESSAGES_URL, headers=headers, json=payload, timeout=10
        )
    except requests.exceptions.Timeout:
        print("[webex] Request timed out")
        return False
    except requests.exceptions.RequestException as error:
        print(f"[webex] Connection error: {error}")
        return False

    if response.status_code == 200:
        return True
    print(f"[webex] Failed ({response.status_code}): {response.text[:200]}")
    return False


if __name__ == "__main__":
    # Quick manual test with the team's sample data
    sample_route = {
        "origin": "Cainta, Rizal",
        "destination": "UST, Manila",
        "distance": 16.40,
        "unit": "km",
        "travel_time": "00:45:00",
        "directions": [
            {"instruction": "Turn right", "distance": 0.5},
            {"instruction": "Continue straight", "distance": 2.0},
        ],
    }
    print("Sent!" if send_trip_summary(sample_route) else "Not sent.")