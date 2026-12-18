"""Tahap 2: riwayat disimpan di Doubly Linked List buatan sendiri."""
from datetime import datetime


class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.jumlah = 0

    def insert_akhir(self, data):  # O(1) karena ada tail
        node = Node(data)
        if self.head is None:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        self.jumlah += 1

    def maju(self):
        node = self.head
        while node:
            yield node.data
            node = node.next

    def mundur(self):
        node = self.tail
        while node:
            yield node.data
            node = node.prev


daftar_riwayat = DoublyLinkedList()


def catat_riwayat(aksi, kode, judul, nilai_lama, nilai_baru, aksi_dibatalkan="-"):  # R1
    daftar_riwayat.insert_akhir({
        "no_urut": daftar_riwayat.jumlah + 1,  # aman: riwayat tidak pernah dihapus
        "aksi": aksi, "kode_buku": kode, "judul": judul,
        "nilai_lama": nilai_lama, "nilai_baru": nilai_baru,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "aksi_dibatalkan": aksi_dibatalkan,
    })


FORMAT = "{:<4}{:<21}{:<17}{:<8}{:<26}{:<20}{}"


def cetak_kepala():
    print(FORMAT.format("No", "Waktu", "Aksi", "Kode", "Judul Buku", "Nilai Lama", "Nilai Baru"))
    print("-" * 110)


def cetak_baris(c):
    aksi = c["aksi"]
    if aksi == "UNDO":
        aksi = f"UNDO ({c['aksi_dibatalkan']})"
    print(FORMAT.format(c["no_urut"], c["waktu"], aksi, c["kode_buku"],
                        c["judul"][:24], c["nilai_lama"], c["nilai_baru"]))


def tampilkan_riwayat():  # R2
    if daftar_riwayat.head is None:
        print("Belum ada riwayat.")
        return
    hitung = {"TAMBAH": 0, "PINJAM": 0, "KEMBALI": 0, "HAPUS": 0, "UNDO": 0,
              "PINJAM_ANTREAN": 0}
    cetak_kepala()
    for catatan in daftar_riwayat.maju():
        cetak_baris(catatan)
        hitung[catatan["aksi"]] += 1
    ringkasan = " | ".join(f"{aksi} {n}" for aksi, n in hitung.items())
    print(f"Ringkasan: {ringkasan} | Total {daftar_riwayat.jumlah}")


def riwayat_per_buku():  # R3
    kode = input("Kode buku: ").strip()
    if not kode:
        print("Kode tidak boleh kosong.")
        return
    jumlah = sum(1 for c in daftar_riwayat.maju() if c["kode_buku"] == kode)
    if jumlah == 0:
        print(f"Tidak ada riwayat untuk buku dengan kode '{kode}'.")
        return
    print(f"Menampilkan {jumlah} riwayat untuk buku {kode}.")
    cetak_kepala()
    for catatan in daftar_riwayat.maju():
        if catatan["kode_buku"] == kode:
            cetak_baris(catatan)


def riwayat_terbaru():  # R4
    if daftar_riwayat.head is None:
        print("Belum ada riwayat.")
        return
    teks = input("Jumlah catatan (N): ").strip()
    if not teks.isdecimal() or int(teks) == 0:
        print("N harus angka bulat lebih dari 0.")
        return
    n = min(int(teks), daftar_riwayat.jumlah)
    print(f"Menampilkan {n} riwayat terbaru.")
    cetak_kepala()
    for urutan, catatan in enumerate(daftar_riwayat.mundur()):
        if urutan == n:
            break
        cetak_baris(catatan)
