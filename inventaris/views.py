from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from .forms import PeminjamanForm
from .models import Barang, Kategori, Peminjaman

def daftar_barang(request):
    kata_kunci = request.GET.get("q", "").strip()
    id_kategori = request.GET.get("kategori", "").strip()
    semua_barang = Barang.objects.select_related("kategori").order_by("nama")
    if kata_kunci:
        semua_barang = semua_barang.filter(nama__icontains=kata_kunci)
    if id_kategori:
        semua_barang = semua_barang.filter(kategori_id=id_kategori)
    konteks = {
        "daftar_barang": semua_barang,
        "daftar_kategori": Kategori.objects.order_by("nama"),
        "kata_kunci": kata_kunci,
        "id_kategori": id_kategori,
    }
    return render(request, "inventaris/daftar_barang.html", konteks)

def detail_barang(request, pk):
    barang = get_object_or_404(Barang.objects.select_related("kategori"), pk=pk)
    riwayat = barang.riwayat_peminjaman.select_related("peminjam").order_by("-tanggal_pinjam")
    return render(request, "inventaris/detail_barang.html", {"barang": barang, "riwayat": riwayat})

@login_required(login_url="/admin/login/")
def ajukan_pinjam(request):
    form = PeminjamanForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        pinjam = form.save(commit=False)
        pinjam.peminjam = request.user
        pinjam.save()
        return redirect("detail_barang", pk=pinjam.barang.pk)
    return render(request, "inventaris/form_pinjam.html", {"form": form})

@staff_member_required(login_url="/admin/login/")
def setujui_pinjam(request, pk):
    if request.method != "POST":
        return redirect("daftar_barang")
    with transaction.atomic():
        pinjam = get_object_or_404(Peminjaman.objects.select_for_update(), pk=pk)
        barang = Barang.objects.select_for_update().get(pk=pinjam.barang_id)
        if pinjam.status == "menunggu":
            if barang.stok_tersedia >= pinjam.jumlah:
                barang.stok_tersedia -= pinjam.jumlah
                barang.save()
                pinjam.status = "dipinjam"
            else:
                pinjam.status = "ditolak"
            pinjam.save()
    return redirect("detail_barang", pk=barang.pk)

from .forms import TiketMasalahForm
from .models import TiketMasalah

@login_required(login_url="/admin/login/")
def daftar_tiket(request):
    form = TiketMasalahForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        tiket = form.save(commit=False)
        tiket.pelapor = request.user
        tiket.save()
        return redirect("daftar_tiket")
    semua_tiket = TiketMasalah.objects.select_related("barang", "pelapor").order_by("-dibuat_pada")
    return render(request, "inventaris/tiket.html", {"form": form, "daftar_tiket": semua_tiket})

import csv
from django.http import HttpResponse

@staff_member_required(login_url="/admin/login/")
def ekspor_barang_csv(request):
    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="laporan_aset.csv"'
    penulis = csv.writer(response)
    penulis.writerow(["Kode Aset", "Nama Barang", "Kategori", "Stok Tersedia", "Kondisi"])
    for item in Barang.objects.select_related("kategori").order_by("kode_aset"):
        penulis.writerow([item.kode_aset, item.nama, item.kategori.nama, item.stok_tersedia, item.get_kondisi_display()])
    return response
from django.http import JsonResponse

def api_daftar_barang(request):
    data = [
        {
            "id": item.id,
            "kode_aset": item.kode_aset,
            "nama": item.nama,
            "kategori": item.kategori.nama,
            "stok_tersedia": item.stok_tersedia,
            "kondisi": item.kondisi,
        }
        for item in Barang.objects.select_related("kategori").order_by("kode_aset")
    ]
    return JsonResponse({"jumlah": len(data), "barang": data})


@staff_member_required(login_url="/admin/login/")
def kembalikan_pinjam(request, pk):
    if request.method != "POST":
        return redirect("daftar_barang")
    with transaction.atomic():
        pinjam = get_object_or_404(Peminjaman.objects.select_for_update(), pk=pk)
        barang = Barang.objects.select_for_update().get(pk=pinjam.barang_id)
        if pinjam.status == "dipinjam":
            barang.stok_tersedia += pinjam.jumlah
            barang.save()
            pinjam.status = "kembali"
            pinjam.save()
    return redirect("detail_barang", pk=barang.pk)

@staff_member_required(login_url="/admin/login/")
def selesaikan_tiket(request, pk):
    if request.method != "POST":
        return redirect("daftar_tiket")
    tiket = get_object_or_404(TiketMasalah, pk=pk)
    tiket.selesai = True
    tiket.save()
    return redirect("daftar_tiket")

