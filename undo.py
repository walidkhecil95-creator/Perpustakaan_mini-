"""Tahap 3: aksi yang bisa dibatalkan disimpan di Stack (LIFO)."""
from riwayat import catat_riwayat


class Stack:  # U1
    def __init__(self):
        self._isi = []

    def push(self, item):
        self._isi.append(item)

    def pop(self):
        return None if self.is_empty() else self._isi.pop()

    def peek(self):
        return None if self.is_empty() else self._isi[-1]

    def is_empty(self):
        return len(self._isi) == 0

    def size(self):
        return len(self._isi)

    def clear(self):
        while not self.is_empty():
            self.pop()


stack_undo = Stack()


def ubah_status(buku, status):
    """Fungsi inti: hanya mengubah data, tanpa riwayat dan tanpa undo."""
    buku["status"] = status


def rekam_undo(aksi, kode, data_pulih, posisi=None):  # U2
    stack_undo.push({"aksi": aksi, "kode_buku": kode,
                     "data_pulih": data_pulih, "posisi": posisi})


def undo_terakhir(koleksi):  # U3 dan U4
    if stack_undo.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return
    entri = stack_undo.pop()
    aksi, kode = entri["aksi"], entri["kode_buku"]

    if aksi == "HAPUS":
        buku = entri["data_pulih"]
        koleksi.insert(entri["posisi"], buku)
        judul = buku["judul"]
        lama, baru = "-", f"{buku['genre']}; {buku['tahun_terbit']}"
        pesan = f"buku '{judul}' dikembalikan ke koleksi."
    else:
        # cari posisi buku yang kodenya sama
        posisi = next(i for i, b in enumerate(koleksi) if b["kode_buku"] == kode)
        buku = koleksi[posisi]
        judul = buku["judul"]
        if aksi == "TAMBAH":
            koleksi.pop(posisi)
            lama, baru = f"{buku['genre']}; {buku['tahun_terbit']}", "-"
            pesan = f"penambahan buku '{judul}' dibatalkan."
        else:  # PINJAM atau KEMBALI
            lama, baru = buku["status"], entri["data_pulih"]
            ubah_status(buku, baru)
            nama = "peminjaman" if aksi == "PINJAM" else "pengembalian"
            pesan = (f"{nama} buku '{judul}' dibatalkan. "
                     f"Status dikembalikan dari {lama} menjadi {baru}.")

    catat_riwayat("UNDO", kode, judul, lama, baru, aksi)
    print(f"Undo berhasil: {pesan}")


def lihat_aksi_terakhir():  # U5
    if stack_undo.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return
    entri = stack_undo.peek()
    print(f"Aksi yang bisa dibatalkan: {stack_undo.size()}")
    teks = f"Aksi terakhir: {entri['aksi']} buku {entri['kode_buku']}"
    if entri["aksi"] in ("PINJAM", "KEMBALI"):
        teks += f" (status lama: {entri['data_pulih']})"
    print(teks)
