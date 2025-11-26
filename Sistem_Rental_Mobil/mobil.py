class Mobil:
    def __init__(self, merk, model, tahun):
        self.__merk = merk
        self.__model = model
        self.__tahun = tahun
        self.__tersedia = False  # atribut privat

    # Getter untuk atribut
    @property
    def merk(self):
        return self.__merk

    @property
    def model(self):
        return self.__model

    @property
    def tahun(self):
        return self.__tahun

    # Property status agar bisa diakses di rental.py
    @property
    def status(self):
        return "Tersedia" if self.__tersedia else "Disewa"

    # Method untuk mengubah ketersediaan mobil
    def sewa(self):
        if self.__tersedia:
            self.__tersedia = False
            return True
        return False

    def kembalikan(self):
        self.__tersedia = True

    # Optional: method untuk tampilkan info mobil (pakai rich)
    def tampilkan_info(self):
        from rich.panel import Panel
        from rich import print

        warna_status = "[green]Tersedia[/green]" if self.__tersedia else "[red]Disewa[/red]"
        print(
            Panel.fit(
                f"[bold white]{self.__merk} {self.__model}[/bold white]\n"
                f"Tahun: [cyan]{self.__tahun}[/cyan]\n"
                f"Status: {warna_status}",
                border_style="bright_blue",
                title="Mobil",
            )
        )
