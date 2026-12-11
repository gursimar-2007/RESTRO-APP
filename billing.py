
from decimal import Decimal
import random
import string
from datetime import datetime
import time
import sys

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box
from rich.text import Text

console = Console()


def slow_print(text, delay=0.01):
    for char in str(text):
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def id_maker():
    id_alpha = random.choice(string.ascii_uppercase)
    id_num = random.randint(100, 999)
    return f"{id_alpha}{id_num}"


def receipt(cart, order_id, customer_name):

    current_time = datetime.now()
    total = Decimal("0.00")

    # Calculate total
    for item, details in cart.items():
        price = details["price"]
        quantity = details["quantity"]
        total += price * quantity

    # GST calculations
    cgst = total * Decimal("0.025")
    sgst = total * Decimal("0.025")
    grand_total = total + cgst + sgst

    # Clear previous terminal content
    console.print()

    # Restaurant heading
    console.print(
        Panel(
            "[bold bright_yellow]H A M E R Z Z Z[/bold bright_yellow]\n"
            "[white]RESTAURANT & FOOD SERVICES[/white]\n"
            "[dim]Thank you for dining with us![/dim]",
            border_style="bright_yellow",
            box=box.DOUBLE,
            padding=(1, 3),
            expand=False
        ),
        justify="center"
    )

    # Order information
    info = Table(
        show_header=False,
        box=box.SIMPLE,
        padding=(0, 1)
    )

    info.add_column("Field", style="cyan")
    info.add_column("Details", style="bold white")

    info.add_row("Order ID", order_id)
    info.add_row("Customer", customer_name.title())
    info.add_row("Date", current_time.strftime("%d %b %Y"))
    info.add_row("Time", current_time.strftime("%I:%M:%S %p"))

    console.print(info)

    # Ordered items
    items_table = Table(
        title="ORDER DETAILS",
        box=box.ROUNDED,
        border_style="bright_yellow",
        header_style="bold bright_yellow"
    )

    items_table.add_column("Item", style="white")
    items_table.add_column("Qty", justify="center", style="cyan")
    items_table.add_column("Price", justify="right", style="green")
    items_table.add_column("Subtotal", justify="right", style="bold green")

    for item, details in cart.items():

        price = details["price"]
        quantity = details["quantity"]
        subtotal = price * quantity

        items_table.add_row(
            item.title(),
            str(quantity),
            f"₹{price:.2f}",
            f"₹{subtotal:.2f}"
        )

    console.print(items_table)

    # Billing summary
    billing = Table(
        show_header=False,
        box=box.SIMPLE,
        padding=(0, 2)
    )

    billing.add_column("Description", style="white")
    billing.add_column("Amount", justify="right", style="green")

    billing.add_row("Subtotal", f"₹{total:.2f}")
    billing.add_row("CGST (2.5%)", f"₹{cgst:.2f}")
    billing.add_row("SGST (2.5%)", f"₹{sgst:.2f}")

    console.print(billing)

    # Grand total
    console.print(
        Panel(
            f"[bold bright_green]GRAND TOTAL: ₹{grand_total:.2f}[/bold bright_green]",
            border_style="bright_green",
            padding=(1, 2),
            expand=False
        ),
        justify="center"
    )

    # Footer
    console.print(
        Panel(
            "[bold bright_yellow]THANK YOU FOR ORDERING![/bold bright_yellow]\n"
            "[dim]We hope to serve you again.[/dim]",
            border_style="bright_yellow",
            padding=(1, 2),
            expand=False
        ),
        justify="center"
    )
