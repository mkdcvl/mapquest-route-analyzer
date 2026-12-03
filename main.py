
from mapquest_api import get_route
from webex_api import send_trip_summary
from ui import (
    display_welcome,
    get_user_input,
    display_route,
    display_error,
    display_notification_status,
    prompt_another_route,
)


def main():
    display_welcome()

    while True:
        try:
            origin, destination, unit = get_user_input()

            # Retrieve route from MapQuest
            route = get_route(origin, destination, unit)

            # Display route information
            display_route(route)

            # Send trip summary to Webex
            sent = send_trip_summary(route)

            # Display notification result
            display_notification_status(sent)

        except (ValueError, RuntimeError) as error:
            display_error(str(error))

        if not prompt_another_route():
            break


if __name__ == "__main__":
    main()
