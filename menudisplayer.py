
from database import get_menu
from ui import console, welcome_screen
from rich.table import Table
from rich import box


def display_menu():
    welcome_screen()

    result = get_menu()

    if not result:
        console.print("[yellow]No menu items available.[/yellow]")
        return

    # Group menu items by category
    categories = {}

    for category, item, price in result:
        if category not in categories:
            categories[category] = []

        categories[category].append((item, price))

    console.print("\n[bold bright_yellow]OUR MENU[/bold bright_yellow]\n")

    # Display a separate table for each category
    for category, items in categories.items():

        table = Table(
            title=f"🍽️ {category.upper()}",
            box=box.ROUNDED,
            border_style="bright_yellow",
            header_style="bold bright_yellow"
        )

        table.add_column("No.", style="cyan", justify="center")
        table.add_column("Food Item", style="bold white")
        table.add_column("Price", style="green", justify="right")

        for index, (item, price) in enumerate(items, start=1):
            table.add_row(
                str(index),
                item.title(),
                f"₹{price}"
            )

        console.print(table)
        console.print()

    console.print(
        "[dim]Freshly prepared. Ready to serve.[/dim]",
        justify="center"
    )
