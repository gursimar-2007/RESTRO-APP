
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table
from rich import box

console = Console()


def welcome_screen():
    console.clear()

    title = Text()
    title.append("RESTRO", style="bold bright_yellow")
    title.append("\nRESTAURANT ORDERING SYSTEM", style="bold white")

    console.print(
        Panel(
            title,
            border_style="bright_yellow",
            padding=(2, 8),
            box=box.DOUBLE
        )
    )

    console.print(
        "[dim]Good food. Great experience.[/dim]\n",
        justify="center"
    )


def show_categories(categories):
    table = Table(
        title="FOOD CATEGORIES",
        box=box.ROUNDED,
        border_style="bright_yellow"
    )

    table.add_column("No.", style="cyan", justify="center")
    table.add_column("Category", style="bold white")

    for index, category in enumerate(categories, start=1):
        table.add_row(str(index), category.title())

    console.print(table)


def show_menu(items):
    table = Table(
        title="AVAILABLE MENU",
        box=box.ROUNDED,
        border_style="green"
    )

    table.add_column("No.", style="cyan", justify="center")
    table.add_column("Food Item", style="bold white")
    table.add_column("Price", style="green", justify="right")

    for index, (item_id, item_name, price) in enumerate(items, start=1):
        table.add_row(str(index), item_name.title(), f"₹{price}")

    console.print(table)


def success(message):
    console.print(f"[bold green]✓ {message}[/bold green]")


def error(message):
    console.print(f"[bold red]✗ {message}[/bold red]")
