
from mapquest_api import get_route
from ui import (
    display_welcome,
    get_user_input,
    display_route,
    display_error,
    prompt_another_route,
)


def main():
    """Coordinates the MapQuest Route Analyzer application."""

    display_welcome()

    while True:
        try:
            # Collect user inputs through Bea's UI
            origin, destination, unit = get_user_input()

            # Retrieve route using Neri's MapQuest API
            route = get_route(origin, destination, unit)

            # Display the actual route through Bea's UI
            display_route(route)

        except (ValueError, RuntimeError) as error:
            display_error(str(error))

        # Ask if the user wants to analyze another route
        if not prompt_another_route():
            break


if __name__ == "__main__":
    main()
