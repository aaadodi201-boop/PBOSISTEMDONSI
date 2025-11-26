class Pelanggan:
    def __init__(self, nama, id_pelanggan):
        self.nama = nama
        self.id_pelanggan = id_pelanggan
        self.mobil_disewa = []

    def sewa_mobil(self, mobil):
        mobil.sewa()
        self.mobil_disewa.append(mobil)

    def kembalikan_mobil(self, mobil):
        mobil.kembalikan()
        self.mobil_disewa.remove(mobil)
