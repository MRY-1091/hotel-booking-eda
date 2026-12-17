# Analisis Data Hotel Booking Demand

Proyek analisis data eksploratif (EDA) dan dashboard interaktif menggunakan dataset `hotel_bookings.csv` untuk memahami pola pemesanan, harga kamar harian (`adr`), dan tingkat pembatalan reservasi antara City Hotel dan Resort Hotel.

## Dashboard Interaktif

Dashboard dapat diakses langsung melalui tautan berikut:
- [Buka Dashboard Hotel Booking Demand (Streamlit)](https://hotel-booking-eda-shjw9mqhk4rjpknphrpdsc.streamlit.app)
```[cite: 17, 32]

### 2. Tambahan opsional (supaya makin rapi)
* **Daftar `.gitignore` di `## Struktur Folder`:** saat ini sudah tercantum 5 file/folder, tinggal tambah satu baris `` - `.gitignore` — mengabaikan `.venv/`, cache Python, dan checkpoint Jupyter `` agar cocok persis dengan isi repository di GitHub.
* **Sumber dataset:** tambahkan 1 baris di bawah deskripsi atau di bagian akhir bahwa dataset `hotel_bookings.csv` berasal dari Kaggle, serta catatan bahwa analisis tren bulanan difokuskan pada tahun penuh `2016`.
* **Detail fitur baru (di baris 28):** di `README.md` sudah tertulis `` `adr` >= 5000 ``, tinggal selipkan sedikit keterangan bahwa kamu juga menambahkan kolom `total_tamu` dan `total_malam` (serta mempertahankan `total_malam = 0` sebagai catatan kemungkinan *day-use*).[cite: 17, 25, 30, 32]

### Cara update ke GitHub
Setelah mengedit dan menyimpan `README.md` di VS Code (`Ctrl + S`), jalankan 3 perintah ini di terminal `hotel-booking-eda>`:

```powershell
git add README.md
git commit -m "Docs: add live Streamlit dashboard link to README"
git push

## Struktur Folder
- `data/hotel_bookings.csv` — dataset mentah (119.390 baris, 32 kolom)
- `notebook.ipynb` — landasan teori, data cleaning, statistik deskriptif, visualisasi EDA, serta insight & kesimpulan
- `dashboard.py` — dashboard interaktif berbasis Streamlit
- `requirements.txt` — daftar library Python yang dibutuhkan
- `README.md` — panduan singkat dan ringkasan hasil

## Cara Menjalankan di Lokal
1. Buat dan aktifkan virtual environment (Windows PowerShell):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install library:
   ```powershell
   pip install -r requirements.txt
   ```
3. Jalankan analisis di `notebook.ipynb` menggunakan kernel `.venv`, atau jalankan dashboard Streamlit:
   ```powershell
   streamlit run dashboard.py
   ```

## Ringkasan Temuan Utama
- Setelah pembersihan data (menghapus duplikat, kolom `company`, total tamu = 0, `adr` negatif, dan `adr` >= 5000, serta mengisi nilai kosong pada `agent`, `country`, dan `children`), data tersisa **87.221 baris** dan **33 kolom**.
- Tingkat pembatalan keseluruhan adalah **27,53%** (**City Hotel 30,10%**, **Resort Hotel 23,49%**).
- Pemesanan yang dibatalkan memiliki median `lead_time` lebih panjang: naik dari **40 ke 75 hari** di City Hotel dan dari **34 ke 91 hari** di Resort Hotel.
- Pada tahun penuh **2016**, puncak pemesanan terjadi di bulan **Agustus** (City Hotel **2.808 booking**, Resort Hotel **1.607 booking**). Rata-rata `adr` tertinggi terjadi di **September (126,34)** untuk City Hotel dan **Agustus (191,92)** untuk Resort Hotel.
- Segmen **`Online TA`** menyumbang booking terbanyak (**51.550 booking**) sekaligus tingkat pembatalan tinggi (**35,39%**), jauh di atas **`Offline TA/TO` (14,84%)**, **`Direct` (14,75%)**, dan **`Corporate` (12,13%)**.
- Tipe deposit **`Non Refund`** mencatat pembatalan sangat tinggi (**97,16%** dari 844 booking City Hotel dan **83,94%** dari 193 booking Resort Hotel), sehingga perlu ditinjau lebih lanjut pada sistem pencatatan hotel.
