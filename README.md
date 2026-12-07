# ShopPoint — Indonesia E-Commerce Intelligence Dashboard

Dashboard interaktif untuk dataset **Indonesia E-Commerce Sales & Shipping 2023–2025**.

## Fitur
- Executive overview: KPI pesanan, nilai pembayaran pesanan selesai, unit terjual, cancellation rate.
- Sales analytics: tren bulanan, metode pembayaran, performa kategori.
- Shipping & operations: opsi pengiriman, status, jam transaksi, alasan pembatalan.
- Data explorer: pencarian transaksi, filter global, ekspor CSV.
- Tema dark navy bergaya dashboard Business Intelligence.

## Struktur folder
```text
ecommerce_bi_dashboard/
├── app.py
├── requirements.txt
├── README.md
└── data/
    └── all_months_clean.xlsx
```

## Cara menjalankan (Windows)
1. Ekstrak ZIP.
2. Buka folder `ecommerce_bi_dashboard`.
3. Buka CMD/Terminal pada folder tersebut.
4. Jalankan:
   ```bash
   py -m venv .venv
   .venv\\Scripts\\activate
   pip install -r requirements.txt
   streamlit run app.py
   ```
5. Browser akan membuka dashboard di `http://localhost:8501`.

Jika perintah `py` tidak tersedia, gunakan `python` sebagai gantinya.

## Definisi metrik & batasan data
- **Sales value** dihitung dari `Total Pembayaran` untuk order yang diklasifikasikan selesai. Ini adalah nilai pembayaran, bukan laba bersih.
- Status `Selesai` dan status panjang yang diawali `Pesanan diterima, namun Pembeli...` dikelompokkan sebagai **Selesai** untuk ringkasan status. Status mentah tetap dipertahankan di Data Explorer.
- **Cancellation rate** = order unik berstatus Batal / seluruh order unik pada filter aktif.
- Data dengan `Waktu Pesanan Dibuat` kosong dikeluarkan dari grafik dan filter periode; jumlahnya ditampilkan.
- Dataset tidak menyediakan harga modal, biaya produksi, ID pelanggan unik, atau data kunjungan. Karena itu dashboard tidak menghitung profit bersih, jumlah pelanggan unik, atau conversion rate.
- Ongkos kirim diberi label estimasi sesuai nama kolom sumber; jangan ditafsirkan sebagai biaya aktual penjual.

## Teknologi
Streamlit, Pandas, Plotly, OpenPyXL.
