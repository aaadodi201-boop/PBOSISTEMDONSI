from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

console = Console()

def menu():
    panel = Panel.fit(
        """[bold cyan]SISTEM DONASI[/bold cyan]

[bold yellow]1.[/bold yellow] Tambah Donatur
[bold yellow]2.[/bold yellow] Tambah Donasi
[bold yellow]3.[/bold yellow] Lihat Donatur
[bold yellow]4.[/bold yellow] Lihat Donasi
[bold yellow]5.[/bold yellow] Keluar
""", title="[bold green]Menu[/bold green]"
    )
    console.print(panel)
    choice = Prompt.ask("Pilih menu", choices=["1","2","3","4","5"])
    return choice
