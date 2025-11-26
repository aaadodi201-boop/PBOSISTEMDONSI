from pelanggan import Pelanggan

class Petugas(Pelanggan): 
    def __init__(self, nama, id_pelanggan, jabatan):
        super().__init__(nama, id_pelanggan)
        self.jabatan = jabatan

    def kelola_mobil(self, mobil):
        print(f"Petugas {self.nama} ({self.jabatan}) sedang memeriksa mobil {mobil._Mobil__merk} {mobil._Mobil__model}.")
