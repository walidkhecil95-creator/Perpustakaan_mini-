"""Tahap 1: data buku disimpan dalam Array of Struct (list of dict)."""
from datetime import date

from antrean import bisa_dipinjam_langsung, jumlah_pemesan
from riwayat import catat_riwayat
from undo import rekam_undo, ubah_status

koleksi_buku = []


def input_wajib(label):
    """Minta input sampai tidak kosong."""
    while True:
        nilai = input(f"{label}: ").strip()
        if nilai:
            return nilai
        print("Input tidak boleh kosong.")


def konfirmasi(pertanyaan):
    """True jika petugas menjawab y, False jika n."""
    while True:
        jawab = input(f"{pertanyaan} (y/n): ").strip().lower()
        if jawab in ("y", "n"):
            return jawab == "y"
        print("Ketik y atau n.")


def cari_kode(kode):
    """Cari satu buku dengan kode yang persis sama. None jika tidak ada."""
    for buku in koleksi_buku:
        if buku["kode_buku"] == kode:
            return buku
    return None


def tampilkan_tabel(daftar):
    baris = "{:<4}{:<10}{:<30}{:<20}{:<16}{:<7}{}"
    print(baris.format("No", "Kode", "Judul", "Pengarang", "Genre", "Tahun", "Status"))
    print("-" * 98)
    for nomor, b in enumerate(daftar, 1):
        print(baris.format(nomor, b["kode_buku"], b["judul"][:28], b["pengarang"][:18],
                           b["genre"][:14], b["tahun_terbit"], f"[{b['status'].upper()}]"))


def tambah_buku():  # F1
    while True:
        kode = input_wajib("Kode buku")
        if cari_kode(kode) is None:
            break
        print("Kode buku sudah dipakai.")
    judul = input_wajib("Judul")
    pengarang = input_wajib("Pengarang")
    genre = input_wajib("Genre")
    while True:
        teks = input_wajib("Tahun terbit")
        if teks.isdecimal() and 0 < int(teks) <= date.today().year:
            break
        print("Tahun harus angka bulat positif dan tidak melebihi tahun sekarang.")
    koleksi_buku.append({
        "kode_buku": kode, "judul": judul, "pengarang": pengarang,
        "genre": genre, "tahun_terbit": int(teks), "status": "Tersedia",
    })
    catat_riwayat("TAMBAH", kode, judul, "-", f"{genre}; {int(teks)}")
    rekam_undo("TAMBAH", kode, "-")
    print(f"Buku '{judul}' dengan kode {kode} berhasil ditambahkan ke koleksi.")


def tampilkan_semua():  # F2
    if not koleksi_buku:
        print("Belum ada buku dalam koleksi.")
        return
    tampilkan_tabel(koleksi_buku)
    tersedia = sum(1 for b in koleksi_buku if b["status"] == "Tersedia")
    print(f"Total: {len(koleksi_buku)} | Tersedia: {tersedia} | "
          f"Dipinjam: {len(koleksi_buku) - tersedia}")


def cari_buku():  # F3
    while True:
        mode = input_wajib("Cari berdasarkan 1) Kode  2) Judul")
        if mode in ("1", "2"):
            break
        print("Pilih 1 atau 2.")
    kunci = input_wajib("Kata kunci")
    if mode == "1":
        buku = cari_kode(kunci)
        if buku is None:
            print(f"Buku dengan kode '{kunci}' tidak ditemukan dalam koleksi.")
            return
        for atribut, nilai in buku.items():
            print(f"{atribut:<14}: {nilai}")
    else:
        hasil = [b for b in koleksi_buku if kunci.lower() in b["judul"].lower()]
        if not hasil:
            print(f"Buku dengan judul '{kunci}' tidak ditemukan dalam koleksi.")
            return
        print(f"Ditemukan {len(hasil)} buku.")
        tampilkan_tabel(hasil)


def update_status():  # F4
    buku = cari_kode(input_wajib("Kode buku"))
    if buku is None:
        print("Kode buku tidak ditemukan.")
        return
    lama = buku["status"]
    print(f"Judul: {buku['judul']} | Pengarang: {buku['pengarang']} | Status: {lama}")
    pemesan = jumlah_pemesan(buku["kode_buku"])
    if lama == "Tersedia" and not bisa_dipinjam_langsung(buku):
        print(f"Buku '{buku['judul']}' tidak dapat dipinjam langsung karena memiliki "
              f"{pemesan} pemesan di antrean. Gunakan menu Layani pemesan.")
        return
    if not konfirmasi("Ubah status?"):
        print("Perubahan dibatalkan.")
        return
    baru = "Dipinjam" if lama == "Tersedia" else "Tersedia"
    ubah_status(buku, baru)
    jenis = "PINJAM" if baru == "Dipinjam" else "KEMBALI"
    catat_riwayat(jenis, buku["kode_buku"], buku["judul"], lama, baru)
    rekam_undo(jenis, buku["kode_buku"], lama)
    aksi = "dipinjam" if baru == "Dipinjam" else "dikembalikan"
    print(f"Buku '{buku['judul']}' berhasil {aksi}. Status diubah: {lama} menjadi {baru}.")
    if baru == "Tersedia" and pemesan:
        print(f"Buku '{buku['judul']}' memiliki {pemesan} pemesan di antrean. "
              "Gunakan menu Layani pemesan.")


def filter_genre():  # F5
    genre = input_wajib("Genre")
    hasil = [b for b in koleksi_buku if genre.lower() in b["genre"].lower()]
    if not hasil:
        print(f"Tidak ada buku dengan genre '{genre}' dalam koleksi.")
        return
    print(f"Menampilkan buku genre: {genre} ({len(hasil)} buku ditemukan).")
    tampilkan_tabel(hasil)


def hapus_buku():  # F6
    kode = input_wajib("Kode buku")
    buku = cari_kode(kode)
    if buku is None:
        print(f"Buku dengan kode '{kode}' tidak ditemukan dalam koleksi.")
        return
    if buku["status"] == "Dipinjam":
        print(f"Buku '{buku['judul']}' tidak dapat dihapus karena sedang dalam status "
              "Dipinjam. Pastikan buku dikembalikan terlebih dahulu sebelum dihapus "
              "dari koleksi.")
        return
    pemesan = jumlah_pemesan(kode)
    if pemesan:
        print(f"Buku '{buku['judul']}' tidak dapat dihapus karena masih memiliki "
              f"{pemesan} pemesan di antrean. Layani atau keluarkan pemesan terlebih dahulu.")
        return
    print(f"Judul: {buku['judul']} | Pengarang: {buku['pengarang']} | "
          f"Genre: {buku['genre']} | Status: {buku['status']}")
    if not konfirmasi("Yakin hapus?"):
        print("Penghapusan dibatalkan.")
        return
    posisi = koleksi_buku.index(buku)
    koleksi_buku.pop(posisi)
    catat_riwayat("HAPUS", kode, buku["judul"], f"{buku['genre']}; {buku['tahun_terbit']}", "-")
    rekam_undo("HAPUS", kode, buku.copy(), posisi)
    print(f"Buku '{buku['judul']}' dengan kode {kode} berhasil dihapus dari koleksi.")
