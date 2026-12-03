# Module Interface Contract

All developers must follow the agreed function names,
parameters, and return values to ensure compatibility
between application modules.

## Neri - mapquest_api.py

Function:
get_route(origin, destination, unit)

Parameters:
- origin: string
- destination: string
- unit: "k" for kilometers, "m" for miles

Returns:
- A route dictionary following the standard format below.
- Raises RuntimeError if route retrieval fails.

## Bea - ui.py

Functions:
- get_user_input()
- display_route(route)
- display_error(message)
- display_notification_status(success)

get_user_input() must return:
(origin, destination, unit)

The unit must be either "k" or "m".

## Maxine - webex_api.py

Function:
send_trip_summary(route)

Parameters:
- route: dictionary

Returns:
- True if the message was sent successfully.
- False if the notification failed.

## Standard Route Dictionary

All modules must use the following format:

```python
route = {
    "origin": "Manila",
    "destination": "Quezon City",
    "distance": 12.5,
    "unit": "km",
    "travel_time": "00:30:00",
    "directions": [
        {
            "instruction": "Turn right",
            "distance": 0.5
        }
    ]
}
```

Notes:
- The values above are sample data only.
- Distance must be numeric.
- Display units must be "km" or "mi".
- Travel time must use HH:MM:SS format.
- Directions must be a list.
- API credentials must be stored in .env.
- Webex notifications must only be triggered after
  successful route retrieval.

## Julia - QA and DevOps

Unit tests will follow this interface contract.
Any changes to the agreed format must be communicated to all team members before implementation.