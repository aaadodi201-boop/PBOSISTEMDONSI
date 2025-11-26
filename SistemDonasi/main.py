from donasi_pkg.database import initialize_db
from donasi_pkg.sistem import DonasiSistem
from donasi_pkg.tampilan import menu
from rich.console import Console
from rich.prompt import Prompt

console = Console()

def main():
    initialize_db()
    sistem = DonasiSistem()
    
    while True:
        choice = menu()
        if choice == "1":
            nama = Prompt.ask("Nama Donatur")
            email = Prompt.ask("Email (opsional)", default="")
            sistem.tambah_donatur(nama, email)
        elif choice == "2":
            sistem.lihat_donatur()
            id_donatur = int(Prompt.ask("Masukkan ID Donatur"))
            jumlah = float(Prompt.ask("Jumlah Donasi"))
            sistem.tambah_donasi(id_donatur, jumlah)
        elif choice == "3":
            sistem.lihat_donatur()
        elif choice == "4":
            sistem.lihat_donasi()
        elif choice == "5":
            sistem.close()
            console.print("[bold red]Keluar dari program[/bold red]")
            break

if __name__ == "__main__":
    main()
