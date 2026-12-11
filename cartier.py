
from decimal import Decimal

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

console = Console()


def display_cart(cart, order_id):

    if not cart:
        console.print(
            Panel(
                "[yellow]Your cart is currently empty![/yellow]",
                border_style="yellow"
            )
        )
        return

    total = Decimal("0.00")

    console.print()

    console.print(
        Panel(
            f"[bold bright_yellow]🛒 YOUR CART[/bold bright_yellow]\n"
            f"[white]ORDER ID: {order_id}[/white]",
            border_style="bright_yellow",
            box=box.DOUBLE,
            expand=False
        ),
        justify="center"
    )

    # Cart items table
    table = Table(
        title="ORDER SUMMARY",
        box=box.ROUNDED,
        border_style="bright_yellow",
        header_style="bold bright_yellow"
    )

    table.add_column("Food Item", style="bold white")
    table.add_column("Quantity", justify="center", style="cyan")
    table.add_column("Price", justify="right", style="green")
    table.add_column("Subtotal", justify="right", style="bold green")

    for item, details in cart.items():

        price = details["price"]
        quantity = details["quantity"]
        subtotal = price * quantity

        total += subtotal

        table.add_row(
            item.title(),
            str(quantity),
            f"₹{price:.2f}",
            f"₹{subtotal:.2f}"
        )

    console.print(table)

    # GST calculations
    cgst = total * Decimal("0.025")
    sgst = total * Decimal("0.025")
    grand_total = total + cgst + sgst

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

    console.print(
        Panel(
            f"[bold bright_green]GRAND TOTAL: ₹{grand_total:.2f}[/bold bright_green]",
            border_style="bright_green",
            expand=False
        ),
        justify="center"
    )


def add_to_cart(cart, item_id, item, price):

    if item in cart:
        cart[item]["quantity"] += 1

    else:
        cart[item] = {
            "item_id": item_id,
            "price": price,
            "quantity": 1
        }

    console.print(
        f"[bold green]✓ {item.title()} added to cart![/bold green]"
    )


def remove_from_cart(cart, order_id):

    if not cart:
        console.print("[yellow]Your cart is empty![/yellow]")
        return

    display_cart(cart, order_id)

    item = input("\nEnter the food item you want to remove: ").strip().lower()

    if item in cart:
        del cart[item]

        console.print(
            f"[bold green]✓ {item.title()} removed from your cart.[/bold green]"
        )

    else:
        console.print(
            "[bold red]✗ Item not found in your cart.[/bold red]"
        )
