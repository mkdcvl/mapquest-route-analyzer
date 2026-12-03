from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

console = Console()


def display_welcome():
    """Displays the application banner."""
    console.print()
    console.rule("[bold cyan]MAPQUEST ROUTE ANALYZER[/bold cyan]", style="cyan")
    console.print()


def get_user_input():
    """Prompts for origin, destination, and unit selection with validation."""
    while True:
        origin = console.input("[bold white]Starting location:[/bold white] ").strip()
        if origin:
            break
        display_error("Starting location cannot be empty. Please try again.")

    while True:
        destination = console.input("[bold white]Destination:[/bold white] ").strip()
        if destination:
            break
        display_error("Destination cannot be empty. Please try again.")

    console.print("\n[bold cyan]SELECT DISTANCE UNIT[/bold cyan]")
    console.print("[1] Metric — Kilometers")
    console.print("[2] English — Miles")

    while True:
        choice = console.input("[bold white]Enter your choice:[/bold white] ").strip()
        if choice == "1":
            unit = "k"
            unit_label = "Metric (km)"
            break
        elif choice == "2":
            unit = "m"
            unit_label = "English (mi)"
            break
        else:
            display_error("Invalid selection. Please enter 1 for Metric or 2 for English.")

    console.print(f"\n[dim]Unit: {unit_label}[/dim]")
    return origin, destination, unit


def display_route(route):
    """Displays the Trip Summary and Turn-by-Turn Directions in colored Rich tables."""
    console.print("\n[bold green]✓ Route successfully retrieved[/bold green]\n")

    unit = route.get("unit", "km")

    # 1. Trip Summary Table (Issue #10)
    summary_table = Table(
        title="[bold cyan]TRIP SUMMARY[/bold cyan]",
        box=box.ROUNDED,
        border_style="cyan",
        show_header=False,
        expand=True,
    )
    summary_table.add_column("Field", style="bold white", justify="left")
    summary_table.add_column("Value", style="bold yellow", justify="right")

    summary_table.add_row("Origin", str(route.get("origin", "N/A")))
    summary_table.add_row("Destination", str(route.get("destination", "N/A")))
    summary_table.add_row("Distance", f"{route.get('distance', 0):.2f} {unit}")
    summary_table.add_row("Travel time", str(route.get("travel_time", "N/A")))
    summary_table.add_row("Route type", str(route.get("route_type", "Fastest")))

    console.print(summary_table)
    console.print()

    # 2. Turn-by-Turn Directions Table (Issue #10)
    directions = route.get("directions", [])
    if directions:
        dir_table = Table(
            title="[bold magenta]TURN-BY-TURN DIRECTIONS[/bold magenta]",
            box=box.SIMPLE_HEAVY,
            border_style="magenta",
            expand=True,
        )
        dir_table.add_column("#", style="cyan", justify="center", width=5)
        dir_table.add_column("Instruction", style="white", justify="left")
        dir_table.add_column("Distance", style="green", justify="right", width=15)

        for idx, step in enumerate(directions, start=1):
            dir_table.add_row(
                str(idx),
                str(step.get("instruction", "")),
                f"{step.get('distance', 0):.2f} {unit}",
            )

        console.print(dir_table)
        console.print()


def display_error(message):
    """Displays a formatted red error message."""
    console.print(f"[bold red]✖ Error:[/bold red] [red]{message}[/red]")


def display_warning(message):
    """Displays a formatted yellow warning message."""
    console.print(f"[bold yellow]⚠ Warning:[/bold yellow] [yellow]{message}[/yellow]")


def display_notification_status(success):
    """Displays whether the Webex trip summary was sent."""
    if success:
        console.print("[bold green]✓ Trip summary sent to Webex successfully.[/bold green]\n")
    else:
        display_warning("Failed to send trip summary to Webex.")


def prompt_another_route():
    """Asks the user if they want to analyze another route."""
    while True:
        again = console.input("[bold white]Analyze another route? [Y/N]:[/bold white] ").strip().lower()
        if again in ("y", "yes"):
            return True
        elif again in ("n", "no"):
            console.print("[bold cyan]Exiting MapQuest Route Analyzer. Goodbye![/bold cyan]")
            return False
        display_error("Please enter Y or N.")


# Local test block using the team's agreed sample dictionary
if __name__ == "__main__":
    sample_route = {
        "origin": "Cainta, Rizal",
        "destination": "UST, Manila",
        "distance": 16.40,
        "unit": "km",
        "travel_time": "00:45:00",
        "route_type": "Fastest",
        "directions": [
            {"instruction": "Turn right", "distance": 0.5},
            {"instruction": "Continue straight", "distance": 2.0},
        ],
    }

    display_welcome()
    origin, destination, unit = get_user_input()
    display_route(sample_route)
    display_notification_status(True)
    prompt_another_route()