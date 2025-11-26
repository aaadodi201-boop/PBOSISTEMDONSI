from mobil import Mobil
from pelanggan import Pelanggan
from petugas import Petugas
from rental import Rental


# Inisialisasi sistem rental
rental = Rental()

# Tambah data mobil
mobil1 = Mobil("Toyota", "Avanza", 2021)
mobil2 = Mobil("Honda", "Civic", 2020)
mobil3 = Mobil("Daihatsu", "Xenia", 2022)

# Tambah pelanggan dan petugas
pelanggan1 = Pelanggan("Dodi", "C001")
petugas1 = Petugas("Ayu", "P001", "Admin")

# Masukkan ke sistem rental
rental.tambah_mobil(mobil1)
rental.tambah_mobil(mobil2)
rental.tambah_mobil(mobil3)
rental.tambah_pelanggan(pelanggan1)
rental.tambah_pelanggan(petugas1)

# Tampilkan data mobil
rental.tampilkan_semua_mobil()

# Pelanggan menyewa dan mengembalikan mobil
pelanggan1.sewa_mobil(mobil1)
pelanggan1.kembalikan_mobil(mobil1)

# Petugas mengelola mobil
petugas1.kelola_mobil(mobil2)

