# Customer Support Ticket Analysis

## 📌 Ringkasan Proyek
Proyek ini menganalisis **8.469 tiket layanan pelanggan** untuk mengidentifikasi kategori keluhan utama, distribusi *channel* komunikasi, status penyelesaian tiket, serta tingkat kepuasan pelanggan (CSAT).

## 🛠️ Tools yang Digunakan
- **Python** (`pandas`, `matplotlib`, `seaborn`)
- **Jupyter Notebook** / VS Code

## 📊 Temuan Utama (Key Insights)
- **Total Tiket:** 8.469 tiket (17 atribut).
- **Status Tiket:**
  - Pending Customer Response: **2.881 tiket** (34,0%)
  - Open: **2.819 tiket** (33,3%)
  - Closed: **2.769 tiket** (32,7%)
- **Kategori Masalah Terbanyak:**
  1. *Refund request*: **1.752 tiket**
  2. *Technical issue*: **1.747 tiket**
  3. *Cancellation request*: **1.695 tiket**
- **Channel Terpopuler:** Email (**2.143**), Phone (**2.132**), Social media (**2.121**), dan Chat (**2.073**) — volume relatif merata di semua kanal.
- **Tingkat Kepuasan Pelanggan (CSAT):** Rata-rata skor berada di angka **2,99 / 5,00** (dari 2.769 tiket yang sudah selesai).
- **Produk dengan Keluhan Terbanyak:** Canon EOS (**240**), GoPro Hero (**228**), dan Nest Thermostat (**225**).

## 💡 Rekomendasi Bisnis
1. **Percepat Follow-up Tiket Open & Pending:** Hampir **67,3%** tiket masih belum selesai (*Open* dan *Pending*). Perlu pengingat otomatis atau SLA escalation untuk tiket berprioritas *Critical* (2.129 tiket) dan *High* (2.085 tiket).
2. **Evaluasi Kualitas Solusi (CSAT 2,99):** Skor kepuasan di bawah 3/5 menunjukkan perlunya audit pada kualitas respons agen, terutama pada kategori dengan rating terendah.
3. **Self-Service / FAQ:** Buat panduan pemecahan masalah otomatis untuk *Refund request* dan *Technical issue* (dua kategori terbesar) guna mengurangi beban tim *support*.

## 🖼️ Preview Visualisasi
### Distribusi Kategori Masalah
![Distribusi Tiket](images/01_ticket_type.png)

### Channel & Status Tiket
![Channel dan Status](images/02_channel_status.png)

### Rata-rata CSAT per Kategori
![CSAT](images/03_csat_by_type.png)

## 🚀 Cara Menjalankan
1. `git clone https://github.com/brazzera22/customer-support-ticket-analysis.git`
2. `pip install -r requirements.txt`
3. Jalankan `notebooks/ticket_analysis.ipynb`
