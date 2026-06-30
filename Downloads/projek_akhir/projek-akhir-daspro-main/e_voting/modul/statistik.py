from modul.pemilih import get_semua_pemilih
from modul.calon import get_semua_calon

def tampilkan_hasil_sementara():
    calon = get_semua_calon()
    print("\n--- HASIL SEMENTARA ---")
    for c in calon:
        print(f"ID: {c['id']} | Nama: {c['nama']:<15} | Suara: {c['jumlah_suara']}")
    print("-----------------------")

def tampilkan_statistik():
    pemilih = get_semua_pemilih()
    calon = get_semua_calon()
    
    total_pemilih = len(pemilih)
    jumlah_sudah_memilih = sum(1 for p in pemilih if p['sudah_memilih'])
    
    if total_pemilih > 0:
        persentase_partisipasi = (jumlah_sudah_memilih / total_pemilih) * 100
    else:
        persentase_partisipasi = 0.0
        
    print("\n--- STATISTIK PEMILU ---")
    print(f"Total Pemilih         : {total_pemilih}")
    print(f"Sudah Memilih         : {jumlah_sudah_memilih}")
    print(f"Persentase Partisipasi: {persentase_partisipasi:.2f}%")
    
    if jumlah_sudah_memilih > 0:
        # Cari suara terbanyak
        pemenang = max(calon, key=lambda c: c['jumlah_suara'])
        
        # Periksa kemungkinan seri
        suara_tertinggi = pemenang['jumlah_suara']
        kandidat_seri = [c for c in calon if c['jumlah_suara'] == suara_tertinggi]
        
        if len(kandidat_seri) > 1:
            nama_seri = ", ".join([c['nama'] for c in kandidat_seri])
            print(f"Calon Suara Terbanyak : Seri antara {nama_seri} ({suara_tertinggi} suara)")
        else:
            print(f"Calon Suara Terbanyak : {pemenang['nama']} ({pemenang['jumlah_suara']} suara)")
    else:
        print("Calon Suara Terbanyak : Belum ada suara masuk")
    print("------------------------")
