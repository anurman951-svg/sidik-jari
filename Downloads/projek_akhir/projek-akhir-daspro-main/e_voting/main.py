import sys
import os

# Menambahkan path folder saat ini agar module dapat di-import dengan benar
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modul.pemilih import daftar_pemilih, get_semua_pemilih
from modul.calon import get_semua_calon
from modul.voting import lakukan_voting
from modul.statistik import tampilkan_hasil_sementara, tampilkan_statistik

def menu_daftar_pemilih():
    print("\n--- Pendaftaran Pemilih Baru ---")
    id_pemilih = input("Masukkan ID Pemilih (mis. PM001) : ").strip()
    nama = input("Masukkan Nama                      : ").strip()
    jurusan = input("Masukkan Jurusan (mis. SI, TI)     : ").strip()
    
    if not id_pemilih or not nama or not jurusan:
        print("Error: Semua kolom data harus diisi.")
        return
        
    sukses, pesan = daftar_pemilih(id_pemilih, nama, jurusan)
    print(f">> {pesan}")

def menu_tampilkan_calon():
    calon = get_semua_calon()
    print("\n--- Daftar Calon Ketua ---")
    if not calon:
        print("Belum ada calon yang terdaftar.")
        return
    for c in calon:
        print(f"[{c['id']}] {c['nama']}")
        print(f"   Visi: {c['visi']}\n")

def menu_voting():
    print("\n--- Proses Voting ---")
    id_pemilih = input("Masukkan ID Pemilih Anda: ").strip()
    
    menu_tampilkan_calon()
        
    id_calon = input("Masukkan ID Calon pilihan Anda: ").strip()
    if not id_calon:
        return
        
    sukses, pesan = lakukan_voting(id_pemilih, id_calon)
    print(f">> {pesan}")

def menu_cek_pilihan():
    print("\n--- Cek Pilihan Pemilih ---")
    id_pemilih = input("Masukkan ID Pemilih: ").strip()
    
    pemilih = get_semua_pemilih()
    calon = get_semua_calon()
    
    for p in pemilih:
        if p['id'] == id_pemilih:
            if p['sudah_memilih']:
                id_pilihan = p.get('id_pilihan', '')
                nama_calon = "Kandidat Tidak Diketahui"
                for c in calon:
                    if c['id'] == id_pilihan:
                        nama_calon = c['nama']
                        break
                print(f">> Pemilih '{p['nama']}' telah memilih: [{id_pilihan}] {nama_calon}")
            else:
                print(f">> Pemilih '{p['nama']}' belum melakukan voting.")
            return
            
    print(f">> Gagal: ID Pemilih '{id_pemilih}' tidak ditemukan.")

def menu_hasil_dan_statistik():
    tampilkan_hasil_sementara()
    tampilkan_statistik()

def main():
    while True:
        print("\n=========================================")
        print(" SISTEM E-VOTING PEMILIHAN KETUA ORMAWA  ")
        print("=========================================")
        print("1. Daftar Pemilih Baru")
        print("2. Tampilkan Daftar Calon Ketua")
        print("3. Lakukan Voting")
        print("4. Cek Pilihan Pemilih")
        print("5. Tampilkan Hasil & Statistik Pemilu")
        print("6. Keluar")
        print("=========================================")
        
        pilihan = input("Pilih menu (1-6): ").strip()
        
        if pilihan == '1':
            menu_daftar_pemilih()
        elif pilihan == '2':
            menu_tampilkan_calon()
        elif pilihan == '3':
            menu_voting()
        elif pilihan == '4':
            menu_cek_pilihan()
        elif pilihan == '5':
            menu_hasil_dan_statistik()
        elif pilihan == '6':
            print("\nTerima kasih telah menggunakan sistem e-voting ini.")
            break
        else:
            print("\n>> Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    main()
