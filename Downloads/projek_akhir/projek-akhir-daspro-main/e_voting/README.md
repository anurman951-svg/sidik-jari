# Sistem Simulasi E-Voting Mahasiswa

Proyek ini adalah sistem simulasi e-voting berbasis command line (CLI) yang ditulis dalam Python. Sistem ini dirancang secara modular dan menyimpan datanya dalam format JSON untuk memudahkan pembacaan dan penyimpanan persisten.

## Fitur

1. **Pendaftaran Pemilih Baru**: Pengguna dapat mendaftarkan diri sebagai pemilih secara mandiri dengan memasukkan ID, Nama, dan Jurusan. Sistem akan memvalidasi agar tidak ada duplikasi ID.
2. **Voting**: Pemilih yang terdaftar dapat memberikan satu suara kepada calon ketua pilihannya berdasarkan ID.
3. **Hasil Sementara**: Menampilkan jumlah suara sementara yang masuk dari masing-masing calon.
4. **Statistik Pemilu**: Menampilkan total pemilih, tingkat partisipasi (persentase), dan memunculkan kandidat dengan suara terbanyak sementara.

## Struktur File

```text
e_voting/
├── main.py              # Entry point aplikasi / antarmuka pengguna
├── README.md            # Dokumentasi proyek
├── data/
│   ├── pemilih.json     # Penyimpanan daftar pemilih yang sudah registrasi
│   └── calon.json       # Penyimpanan daftar kandidat (data dummy awal)
└── modul/
    ├── utils.py         # Fungsi pembantu untuk operasi file JSON
    ├── pemilih.py       # Logika untuk mendaftarkan dan memvalidasi pemilih
    ├── calon.py         # Logika untuk membaca daftar calon
    ├── voting.py        # Logika transaksi pemilihan (update status & suara)
    └── statistik.py     # Logika perhitungan statistik (partisipasi, pemenang)
```

## Cara Menjalankan

1. Pastikan Anda memiliki Python 3 terinstal di komputer.
2. Buka terminal / command prompt.
3. Arahkan direktori (cd) ke dalam folder `e_voting`.
4. Jalankan aplikasi menggunakan perintah:
   ```bash
   python main.py
   ```
5. Ikuti petunjuk menu yang muncul di layar.
