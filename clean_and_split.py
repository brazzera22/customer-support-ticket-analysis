import os
import pandas as pd

# Pastikan folder output ada
os.makedirs("Data/cleaned", exist_ok=True)

# 1. Baca data mentah
df = pd.read_csv("Data/customer_support_tickets.csv")

# 2. Rapikan nama kolom jadi snake_case
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

# 3. Bersihkan spasi berlebih di kolom teks
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].astype(str).str.strip()
    df.loc[df[col] == "nan", col] = pd.NA

# 4. Ubah format tanggal & tambah kolom bantu
df["date_of_purchase"] = pd.to_datetime(df["date_of_purchase"], errors="coerce")
df["first_response_time"] = pd.to_datetime(df["first_response_time"], errors="coerce")
df["time_to_resolution"] = pd.to_datetime(df["time_to_resolution"], errors="coerce")
df["purchase_year_month"] = df["date_of_purchase"].dt.to_period("M").astype(str)
df["is_closed"] = (df["ticket_status"] == "Closed").astype(int)

# 5. Simpan data utama yang sudah bersih (tanpa teks panjang ticket_description)
df_clean = df.drop(columns=["ticket_description"])
df_clean.to_csv("Data/cleaned/clean_customer_support_tickets.csv", index=False)

# 6. Pisahkan menjadi 3 tabel ringkasan (siap untuk Looker Studio)
# Tabel 1: Ringkasan per Tipe, Prioritas, & Status
summary_type = df_clean.groupby(["ticket_type", "ticket_priority", "ticket_status"], as_index=False).agg(
    total_tickets=("ticket_id", "count"),
    avg_csat=("customer_satisfaction_rating", "mean"),
    avg_customer_age=("customer_age", "mean")
)
summary_type["avg_csat"] = summary_type["avg_csat"].round(2)
summary_type["avg_customer_age"] = summary_type["avg_customer_age"].round(1)
summary_type.to_csv("Data/cleaned/summary_ticket_type.csv", index=False)

# Tabel 2: Ringkasan per Channel
summary_channel = df_clean.groupby(["ticket_channel", "ticket_status"], as_index=False).agg(
    total_tickets=("ticket_id", "count"),
    avg_csat=("customer_satisfaction_rating", "mean")
)
summary_channel["avg_csat"] = summary_channel["avg_csat"].round(2)
summary_channel.to_csv("Data/cleaned/summary_channel.csv", index=False)

# Tabel 3: Ringkasan per Produk
summary_product = df_clean.groupby(["product_purchased"], as_index=False).agg(
    total_tickets=("ticket_id", "count"),
    closed_tickets=("is_closed", "sum"),
    avg_csat=("customer_satisfaction_rating", "mean")
)
summary_product["closure_rate_pct"] = (summary_product["closed_tickets"] / summary_product["total_tickets"] * 100).round(2)
summary_product["avg_csat"] = summary_product["avg_csat"].round(2)
summary_product = summary_product.sort_values("total_tickets", ascending=False)
summary_product.to_csv("Data/cleaned/summary_product.csv", index=False)

print("Berhasil! 4 file CSV bersih sudah tersimpan di folder Data/cleaned/")