from django.conf import settings
from django.db import models

class Kategori(models.Model):
    nama = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nama

class Barang(models.Model):
    KONDISI_CHOICES = [("baik", "Baik"), ("perlu_cek", "Perlu Dicek"), ("rusak", "Rusak")]
    kode_aset = models.CharField(max_length=30, unique=True)
    nama = models.CharField(max_length=150)
    kategori = models.ForeignKey(Kategori, on_delete=models.PROTECT, related_name="daftar_barang")
    stok_tersedia = models.PositiveIntegerField(default=1)
    kondisi = models.CharField(max_length=20, choices=KONDISI_CHOICES, default="baik")

    def __str__(self):
        return f"{self.kode_aset} - {self.nama}"

class Peminjaman(models.Model):
    STATUS_CHOICES = [("menunggu", "Menunggu"), ("dipinjam", "Dipinjam"), ("kembali", "Kembali"), ("ditolak", "Ditolak")]
    barang = models.ForeignKey(Barang, on_delete=models.CASCADE, related_name="riwayat_peminjaman")
    peminjam = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="peminjaman_saya")
    jumlah = models.PositiveIntegerField(default=1)
    tanggal_pinjam = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="menunggu")

    def __str__(self):
        return f"{self.peminjam} - {self.barang.nama} ({self.status})"

class TiketMasalah(models.Model):
    PRIORITAS_CHOICES = [("rendah", "Rendah"), ("sedang", "Sedang"), ("tinggi", "Tinggi")]
    barang = models.ForeignKey(Barang, on_delete=models.CASCADE, related_name="tiket_masalah")
    pelapor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="tiket_dilaporkan")
    deskripsi = models.TextField()
    prioritas = models.CharField(max_length=20, choices=PRIORITAS_CHOICES, default="sedang")
    selesai = models.BooleanField(default=False)
    dibuat_pada = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Tiket #{self.id} - {self.barang.nama}"
