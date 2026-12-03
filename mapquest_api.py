
import os
import requests
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

# MapQuest API configuration
MAPQUEST_API_KEY = os.getenv("MAPQUEST_API_KEY")

BASE_URL = "https://www.mapquestapi.com/directions/v2/route"


def get_route(origin, destination, unit):
    """
    Retrieve route information from the MapQuest Directions API.

    Parameters:
        origin (str): Starting location.
        destination (str): Destination location.
        unit (str): "k" for kilometers or "m" for miles.

    Returns:
        dict: Standard route dictionary following API_CONTRACT.md.

    Raises:
        ValueError: If the input parameters are invalid.
        RuntimeError: If route retrieval fails.
    """

    # 1. Validate user inputs
    if not isinstance(origin, str) or not origin.strip():
        raise ValueError("Starting location cannot be empty.")

    if not isinstance(destination, str) or not destination.strip():
        raise ValueError("Destination cannot be empty.")

    if unit not in ("k", "m"):
        raise ValueError("Unit must be 'k' for kilometers or 'm' for miles.")

    # 2. Check API credentials
    if not MAPQUEST_API_KEY:
        raise RuntimeError("MapQuest API key is missing. Check your .env file.")

    # 3. Prepare GET request parameters
    params = {
        "key": MAPQUEST_API_KEY,
        "from": origin.strip(),
        "to": destination.strip(),
        "unit": unit
    }

    try:
        # 4. Send GET request to MapQuest
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        # 5. Parse JSON response
        data = response.json()

        # Check MapQuest API response status
        info = data.get("info", {})

        if info.get("statuscode") != 0:
            messages = info.get("messages", [])
            error_message = "; ".join(messages) if messages else "Route retrieval failed."
            raise RuntimeError(error_message)

        route_data = data.get("route")

        if not route_data:
            raise RuntimeError("No route information was returned.")

        # 6. Extract turn-by-turn directions
        directions = []

        for leg in route_data.get("legs", []):
            for maneuver in leg.get("maneuvers", []):
                directions.append({
                    "instruction": maneuver.get("narrative", ""),
                    "distance": float(maneuver.get("distance", 0))
                })

        # 7. Extract route information
        distance = float(route_data.get("distance", 0))

        travel_time = route_data.get("formattedTime")

        if not travel_time:
            total_seconds = int(route_data.get("time", 0))
            hours, remainder = divmod(total_seconds, 3600)
            minutes, seconds = divmod(remainder, 60)
            travel_time = f"{hours:02}:{minutes:02}:{seconds:02}"

        # 8. Return the standard route dictionary
        return {
            "origin": origin.strip(),
            "destination": destination.strip(),
            "distance": distance,
            "unit": "km" if unit == "k" else "mi",
            "travel_time": travel_time,
            "directions": directions
        }

    
    except requests.exceptions.Timeout as error:
        raise RuntimeError(
            "MapQuest API request timed out."
        ) from error

    except requests.exceptions.HTTPError as error:
        raise RuntimeError(
            f"MapQuest HTTP error: {error}"
        ) from error

    except requests.exceptions.ConnectionError as error:
        raise RuntimeError(
            "Unable to connect to MapQuest. Check your internet connection."
        ) from error

    # Handle invalid JSON BEFORE the general RequestException
    except requests.exceptions.JSONDecodeError as error:
        raise RuntimeError(
            "MapQuest returned an invalid JSON response."
        ) from error

    # Catch other request-related errors last
    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"MapQuest request failed: {error}"
        ) from error

