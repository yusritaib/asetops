from django.contrib import admin
from .models import Barang, Kategori, Peminjaman, TiketMasalah

admin.site.register(Kategori)
admin.site.register(Barang)
admin.site.register(Peminjaman)
admin.site.register(TiketMasalah)
