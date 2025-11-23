class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

    def ajar_mata_kuliah(self, mata_kuliah):
        return f"Dosen {self.nama} (NIDN: {self.nidn}) mengajar mata kuliah {mata_kuliah}."


# Membuat object dosen
dosen1 = Dosen("Dr. Rahmat Hidayat", "123456789")
dosen2 = Dosen("Siti Nurhaliza, M.Kom", "987654321")

# Memanggil method
print(dosen1.ajar_mata_kuliah("Pemrograman Berorientasi Objek"))
print(dosen2.ajar_mata_kuliah("Kecerdasan Buatan"))
