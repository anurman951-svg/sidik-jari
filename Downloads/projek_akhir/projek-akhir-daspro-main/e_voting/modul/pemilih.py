import os
from modul.utils import load_data, save_data

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PEMILIH_FILE = os.path.join(BASE_DIR, 'data', 'pemilih.json')

def get_semua_pemilih():
    return load_data(PEMILIH_FILE)

def simpan_pemilih(data):
    save_data(PEMILIH_FILE, data)

def daftar_pemilih(id_pemilih, nama, jurusan):
    pemilih = get_semua_pemilih()
    
    for p in pemilih:
        if p['id'] == id_pemilih:
            return False, "Gagal mendaftar: ID sudah terdaftar."
            
    pemilih_baru = {
        "id": id_pemilih,
        "nama": nama,
        "jurusan": jurusan,
        "sudah_memilih": False,
        "id_pilihan": ""
    }
    
    pemilih.append(pemilih_baru)
    simpan_pemilih(pemilih)
    return True, "Berhasil mendaftar sebagai pemilih."

def ganti_id_pemilih(id_lama, id_baru):
    pemilih = get_semua_pemilih()
    
    for p in pemilih:
        if p['id'] == id_baru:
            return False, f"Gagal: ID baru '{id_baru}' sudah digunakan pemilih lain."
            
    for p in pemilih:
        if p['id'] == id_lama:
            p['id'] = id_baru
            simpan_pemilih(pemilih)
            return True, f"Berhasil mengganti ID pemilih dari '{id_lama}' menjadi '{id_baru}'."
            
    return False, f"Gagal: ID pemilih '{id_lama}' tidak ditemukan."
