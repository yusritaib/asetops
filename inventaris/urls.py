from django.urls import path
from . import views

urlpatterns = [
    path("", views.daftar_barang, name="daftar_barang"),
    path("barang/<int:pk>/", views.detail_barang, name="detail_barang"),
    path("pinjam/baru/", views.ajukan_pinjam, name="ajukan_pinjam"),
]
