from datetime import datetime
from donasi_pkg.database import create_connection
from rich.console import Console
from rich.table import Table

console = Console()

class DonasiSistem:
    def __init__(self):
        self.conn = create_connection()
        self.cursor = self.conn.cursor()

    def tambah_donatur(self, nama, email):
        self.cursor.execute("INSERT INTO donatur (nama, email) VALUES (?, ?)", (nama, email))
        self.conn.commit()
        console.print(f"[green]Donatur {nama} berhasil ditambahkan![/green]")

    def tambah_donasi(self, id_donatur, jumlah):
        tanggal = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.cursor.execute("INSERT INTO donasi (id_donatur, jumlah, tanggal) VALUES (?, ?, ?)",
                            (id_donatur, jumlah, tanggal))
        self.conn.commit()
        console.print(f"[green]Donasi sebesar {jumlah} berhasil ditambahkan![/green]")

    def lihat_donatur(self):
        self.cursor.execute("SELECT * FROM donatur")
        data = self.cursor.fetchall()
        table = Table(title="Daftar Donatur")
        table.add_column("ID", justify="right")
        table.add_column("Nama", justify="left")
        table.add_column("Email", justify="left")
        for row in data:
            table.add_row(str(row[0]), row[1], row[2] if row[2] else "-")
        console.print(table)

    def lihat_donasi(self):
        self.cursor.execute("""
        SELECT d.id_donasi, dr.nama, d.jumlah, d.tanggal 
        FROM donasi d
        JOIN donatur dr ON d.id_donatur = dr.id_donatur
        """)
        data = self.cursor.fetchall()
        table = Table(title="Daftar Donasi")
        table.add_column("ID Donasi", justify="right")
        table.add_column("Nama Donatur", justify="left")
        table.add_column("Jumlah", justify="right")
        table.add_column("Tanggal", justify="center")
        for row in data:
            table.add_row(str(row[0]), row[1], f"{row[2]:.2f}", row[3])
        console.print(table)

    def close(self):
        self.conn.close()
