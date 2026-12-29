# AsetOps

Aplikasi web manajemen inventaris, peminjaman aset, dan tiket kerusakan berbasis Django.

## Fitur Utama
- Pencarian dan filter kategori barang (`/`)
- Detail aset dan riwayat peminjaman (`/barang/<id>/`)
- Pengajuan peminjaman (`/pinjam/baru/`) dan persetujuan admin dengan transaksi stok aman (`transaction.atomic()`)
- Laporan tiket kerusakan (`/tiket/`)
- Ekspor laporan CSV (`/ekspor-csv/`) dan endpoint JSON (`/api/barang/`)
