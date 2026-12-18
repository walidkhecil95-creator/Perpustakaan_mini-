"""Tahap 4: antrean pemesanan buku, satu Queue (FIFO) untuk tiap buku."""
from collections import deque

from riwayat import catat_riwayat
from undo import stack_undo, ubah_status


class Queue:  # Q1
    def __init__(self):
        self._data = deque()

    def enqueue(self, item):
        self._data.append(item)

    def dequeue(self):
        return None if self.is_empty() else self._data.popleft()

    def front(self):
        return None if self.is_empty() else self._data[0]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def to_list(self):  # salinan, hanya untuk tampilan
        return list(self._data)


antrean_pemesanan = {}  # kode_buku -> Queue
no_pesan_terakhir = 0


def jumlah_pemesan(kode):
    antrean = antrean_pemesanan.get(kode)
    return antrean.size() if antrean else 0


def bisa_dipinjam_langsung(buku):
    return buku["status"] == "Tersedia" and jumlah_pemesan(buku["kode_buku"]) == 0


def _minta_buku(koleksi):
    kode = input("Kode buku: ").strip()
    if not kode:
        print("Kode buku tidak boleh kosong.")
        return None
    for buku in koleksi:
        if buku["kode_buku"] == kode:
            return buku
    print(f"Buku dengan kode '{kode}' tidak ditemukan dalam koleksi.")
    return None


def pesan_buku(koleksi):  # Q3
    global no_pesan_terakhir
    buku = _minta_buku(koleksi)
    if buku is None:
        return
    nama = input("Nama pemesan: ").strip()
    if not nama:
        print("Nama pemesan tidak boleh kosong.")
        return
    if bisa_dipinjam_langsung(buku):
        print(f"Buku '{buku['judul']}' tersedia dan tidak ada antrean. "
              "Gunakan menu Update status untuk meminjam.")
        return
    kode = buku["kode_buku"]
    if kode not in antrean_pemesanan:
        antrean_pemesanan[kode] = Queue()
    no_pesan_terakhir += 1
    antrean_pemesanan[kode].enqueue({"no_pesan": no_pesan_terakhir, "nama_pemesan": nama})
    stack_undo.clear()
    print(f"Pemesan {nama} masuk antrean buku '{buku['judul']}' "
          f"(no. pesan {no_pesan_terakhir}, posisi {jumlah_pemesan(kode)}).")


def layani_pemesan(koleksi):  # Q4 dan Q5
    buku = _minta_buku(koleksi)
    if buku is None:
        return
    kode, judul = buku["kode_buku"], buku["judul"]
    if jumlah_pemesan(kode) == 0:
        print(f"Tidak ada pemesan untuk buku '{judul}'.")
        return
    if buku["status"] == "Dipinjam":
        print(f"Buku '{judul}' masih berstatus Dipinjam. Pemesan baru bisa dilayani "
              "setelah buku dikembalikan.")
        return
    antrean = antrean_pemesanan[kode]
    pemesan = antrean.front()  # hanya dilihat, belum dikeluarkan
    nama = pemesan["nama_pemesan"]
    print(f"Pemesan terdepan: no. {pemesan['no_pesan']}, {nama}")
    pilihan = ""
    while pilihan not in ("y", "t", "n"):
        pilihan = input("y = pinjamkan, t = tidak jadi, n = kembali: ").strip().lower()
    if pilihan == "n":
        print(f"Proses dibatalkan. Pemesan {nama} tetap berada di urutan terdepan.")
        return
    antrean.dequeue()
    if pilihan == "t":
        print(f"Pemesan {nama} dikeluarkan dari antrean (tidak jadi).")
        return
    ubah_status(buku, "Dipinjam")
    catat_riwayat("PINJAM_ANTREAN", kode, judul, "Tersedia", "Dipinjam")
    stack_undo.clear()
    print(f"Buku '{judul}' dipinjamkan kepada {nama} (no. pesan {pemesan['no_pesan']}). "
          "Status diubah: Tersedia menjadi Dipinjam.")


def lihat_antrean(koleksi):  # Q6
    ada = False
    for buku in koleksi:
        kode = buku["kode_buku"]
        if jumlah_pemesan(kode) == 0:
            continue
        ada = True
        antrean = antrean_pemesanan[kode]
        print(f"\nBuku: '{buku['judul']}' ({kode}, status {buku['status']}, "
              f"menunggu {antrean.size()})")
        print(f"{'Posisi':<8}{'No. Pesan':<11}Nama Pemesan")
        for posisi, p in enumerate(antrean.to_list(), 1):
            print(f"{posisi:<8}{p['no_pesan']:<11}{p['nama_pemesan']}")
        print(f"Berikutnya: {antrean.front()['nama_pemesan']}.")
    if not ada:
        print("Belum ada antrean pemesanan.")
