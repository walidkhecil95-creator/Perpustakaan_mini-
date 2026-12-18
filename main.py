"""Sistem Perpustakaan Mini. Jalankan dengan: python main.py"""
import antrean
import buku
import riwayat
import undo

MENU = {
    "1": ("Tambah buku", buku.tambah_buku),
    "2": ("Tampilkan semua buku", buku.tampilkan_semua),
    "3": ("Cari buku", buku.cari_buku),
    "4": ("Pinjam / kembalikan buku", buku.update_status),
    "5": ("Filter berdasarkan genre", buku.filter_genre),
    "6": ("Hapus buku", buku.hapus_buku),
    "7": ("Tampilkan riwayat", riwayat.tampilkan_riwayat),
    "8": ("Riwayat per buku", riwayat.riwayat_per_buku),
    "9": ("Riwayat terbaru", riwayat.riwayat_terbaru),
    "10": ("Undo aksi terakhir", lambda: undo.undo_terakhir(buku.koleksi_buku)),
    "11": ("Lihat aksi terakhir", undo.lihat_aksi_terakhir),
    "12": ("Pesan buku", lambda: antrean.pesan_buku(buku.koleksi_buku)),
    "13": ("Layani pemesan", lambda: antrean.layani_pemesan(buku.koleksi_buku)),
    "14": ("Lihat antrean pemesanan", lambda: antrean.lihat_antrean(buku.koleksi_buku)),
}


def main():
    while True:
        print("\n=== SISTEM PERPUSTAKAAN MINI ===")
        for nomor, (nama, _) in MENU.items():
            print(f"{nomor}. {nama}")
        print("0. Keluar")
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Terima kasih.")
            break
        if pilihan in MENU:
            MENU[pilihan][1]()
        else:
            print("Menu tidak tersedia.")


if __name__ == "__main__":
    main()
