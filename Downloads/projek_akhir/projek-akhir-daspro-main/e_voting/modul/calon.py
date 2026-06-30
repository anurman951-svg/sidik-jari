import os
from modul.utils import load_data, save_data

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CALON_FILE = os.path.join(BASE_DIR, 'data', 'calon.json')

def get_semua_calon():
    return load_data(CALON_FILE)

def simpan_calon(data):
    save_data(CALON_FILE, data)

def ganti_id_calon(id_lama, id_baru):
    calon = get_semua_calon()
    
    for c in calon:
        if c['id'] == id_baru:
            return False, f"Gagal: ID baru '{id_baru}' sudah digunakan calon lain."
            
    for c in calon:
        if c['id'] == id_lama:
            c['id'] = id_baru
            simpan_calon(calon)
            return True, f"Berhasil mengganti ID calon dari '{id_lama}' menjadi '{id_baru}'."
            
    return False, f"Gagal: ID calon '{id_lama}' tidak ditemukan."
