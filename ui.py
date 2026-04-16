from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns

console = Console()

# logo looks dope though
def show_logo():
    logo = """
      █████╗ ███████╗████████╗██╗  ██╗███████╗██████╗
     ██╔══██╗██╔════╝╚══██╔══╝██║  ██║██╔════╝██╔══██╗
     ███████║█████╗     ██║   ███████║█████╗  ██████╔╝
     ██╔══██║██╔══╝     ██║   ██╔══██║██╔══╝  ██╔══██╗
     ██║  ██║███████╗   ██║   ██║  ██║███████╗██║  ██║
     ╚═╝  ╚═╝╚══════╝   ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
    """

    console.print(Panel.fit(
        logo,
        border_style="cyan"
    ))

    console.print("[cyan]AETHER[/cyan]  [dim]space cli[/dim]\n")


def show_iss(data):
    lat, lon = data

    console.print(Panel(
        f"{lat}\n{lon}",
        title="ISS POSITION",
        border_style="blue"
    ))


def show_astronauts(astros):
    table = Table(title="ASTRONAUTS")

    table.add_column("Name")
    table.add_column("Craft")

    for a in astros:
        table.add_row(a["name"], a["craft"])

    console.print(table)


def show_apod(data):
    console.print(Panel(
        f"{data['title']}\n{data['date']}\n\n"
        f"{data['desc'][:300]}...\n\n"
        f"{data['url']}",
        title="APOD",
        border_style="yellow"
    ))


def show_dashboard(iss, astros, events):
    iss_panel = Panel(
        f"{iss[0]}\n{iss[1]}",
        title="ISS",
        border_style="blue"
    )

    astro_panel = Panel(
        "\n".join([a["name"] for a in astros[:3]]),
        title=f"ASTRONAUTS ({len(astros)})",
        border_style="magenta"
    )

    event_panel = Panel(
        "\n".join(events),
        title="EVENTS",
        border_style="red"
    )
    # prints the panels
    console.print(Panel(
        Columns([iss_panel, astro_panel]),
        title="AETHER",
        border_style="cyan"
    ))

    console.print(event_panel)