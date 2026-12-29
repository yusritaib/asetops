from django import forms
from .models import Peminjaman, TiketMasalah

class PeminjamanForm(forms.ModelForm):
    class Meta:
        model = Peminjaman
        fields = ["barang", "jumlah"]

    def clean_jumlah(self):
        jumlah = self.cleaned_data["jumlah"]
        if jumlah < 1:
            raise forms.ValidationError("Jumlah pinjam minimal 1 unit.")
        return jumlah

class TiketMasalahForm(forms.ModelForm):
    class Meta:
        model = TiketMasalah
        fields = ["barang", "prioritas", "deskripsi"]
