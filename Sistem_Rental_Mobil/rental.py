from rich.console import Console
from rich.table import Table

class Rental:
    def __init__(self):
        self.daftar_mobil = []
        self.daftar_pelanggan = []

    def tambah_mobil(self, mobil):
        self.daftar_mobil.append(mobil)

    def tambah_pelanggan(self, pelanggan):
        self.daftar_pelanggan.append(pelanggan)

    def tampilkan_semua_mobil(self):
        console = Console()
        console.print("\n[bold yellow]🚘 Daftar Mobil Tersedia di Rental:[/bold yellow]")

        # Buat tabel dengan header berwarna
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("No", justify="center", style="cyan")
        table.add_column("Merk", style="bold white")
        table.add_column("Model", style="green")
        table.add_column("Tahun", justify="center", style="bright_blue")
        table.add_column("Status", justify="center", style="bold")

        # Tambahkan data mobil ke tabel
        for i, mobil in enumerate(self.daftar_mobil, 1):
            status_color = "[green]Tersedia[/green]" if mobil.status == "Tersedia" else "[red]Disewa[/red]"
            table.add_row(str(i), mobil.merk, mobil.model, str(mobil.tahun), status_color)

        # Tampilkan tabel
        console.print(table)