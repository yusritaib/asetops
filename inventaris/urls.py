from django.urls import path
from . import views

urlpatterns = [
    path("", views.daftar_barang, name="daftar_barang"),
    path("barang/<int:pk>/", views.detail_barang, name="detail_barang"),
    path("pinjam/baru/", views.ajukan_pinjam, name="ajukan_pinjam"),
    path("peminjaman/<int:pk>/setujui/", views.setujui_pinjam, name="setujui_pinjam"),
    path("peminjaman/<int:pk>/kembali/", views.kembalikan_pinjam, name="kembalikan_pinjam"),
    path("tiket/", views.daftar_tiket, name="daftar_tiket"),
    path("tiket/<int:pk>/selesai/", views.selesaikan_tiket, name="selesaikan_tiket"),
    path("ekspor-csv/", views.ekspor_barang_csv, name="ekspor_barang_csv"),
    path("api/barang/", views.api_daftar_barang, name="api_daftar_barang"),
]
