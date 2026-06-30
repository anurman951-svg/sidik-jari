from modul.pemilih import get_semua_pemilih, simpan_pemilih
from modul.calon import get_semua_calon, simpan_calon

def lakukan_voting(id_pemilih, id_calon):
    pemilih = get_semua_pemilih()
    calon = get_semua_calon()
    
    # Cari dan validasi pemilih
    index_pemilih = -1
    for i, p in enumerate(pemilih):
        if p['id'] == id_pemilih:
            index_pemilih = i
            break
            
    if index_pemilih == -1:
        return False, "Gagal: ID Pemilih tidak ditemukan. Silakan daftar terlebih dahulu."
        
    if pemilih[index_pemilih]['sudah_memilih']:
        return False, "Gagal: Pemilih sudah melakukan voting sebelumnya. Tidak bisa memilih lebih dari sekali."
        
    # Cari dan validasi calon
    index_calon = -1
    for i, c in enumerate(calon):
        if c['id'] == id_calon:
            index_calon = i
            break
            
    if index_calon == -1:
        return False, "Gagal: ID Calon tidak ditemukan."
        
    # Update state data
    pemilih[index_pemilih]['sudah_memilih'] = True
    pemilih[index_pemilih]['id_pilihan'] = id_calon
    calon[index_calon]['jumlah_suara'] += 1
    
    # Simpan kembali ke file JSON
    simpan_pemilih(pemilih)
    simpan_calon(calon)
    
    return True, "Voting berhasil diproses! Terima kasih atas partisipasi Anda."
