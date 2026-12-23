import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
os.makedirs("images", exist_ok=True)

df = pd.read_csv("Data/customer_support_tickets.csv")
print(f"Total data: {df.shape[0]} baris, {df.shape[1]} kolom")

# 1. Distribusi Kategori Masalah
plt.figure(figsize=(8, 4.5))
order_type = df["Ticket Type"].value_counts().index
ax = sns.countplot(data=df, y="Ticket Type", order=order_type, palette="Blues_r")
plt.title("Distribusi Tiket Berdasarkan Kategori Masalah", fontsize=12, fontweight="bold")
plt.xlabel("Jumlah Tiket")
plt.ylabel("")
for container in ax.containers:
    ax.bar_label(container, padding=3)
plt.tight_layout()
plt.savefig("images/01_ticket_type.png", dpi=150)
plt.close()

# 2. Distribusi Channel & Status Tiket
fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
sns.countplot(data=df, x="Ticket Channel", order=df["Ticket Channel"].value_counts().index,
              palette="viridis", ax=axes[0])
axes[0].set_title("Jumlah Tiket per Channel", fontweight="bold")
axes[0].set_xlabel("")
axes[0].set_ylabel("Jumlah Tiket")

sns.countplot(data=df, x="Ticket Status", order=df["Ticket Status"].value_counts().index,
              palette="Set2", ax=axes[1])
axes[1].set_title("Status Tiket Saat Ini", fontweight="bold")
axes[1].set_xlabel("")
axes[1].set_ylabel("")
axes[1].tick_params(axis="x", rotation=15)

plt.tight_layout()
plt.savefig("images/02_channel_status.png", dpi=150)
plt.close()

# 3. Rata-rata CSAT per Kategori Masalah
closed_df = df[df["Ticket Status"] == "Closed"].copy()
csat_by_type = closed_df.groupby("Ticket Type")["Customer Satisfaction Rating"].mean().sort_values()

plt.figure(figsize=(8, 4.5))
csat_by_type.plot(kind="barh", color="#2b8a3e")
plt.axvline(closed_df["Customer Satisfaction Rating"].mean(), color="red", linestyle="--",
            label=f"Rata-rata: {closed_df['Customer Satisfaction Rating'].mean():.2f}")
plt.title("Rata-rata Customer Satisfaction Rating (CSAT) per Tipe Tiket", fontweight="bold")
plt.xlabel("Rating (1 - 5)")
plt.ylabel("")
plt.xlim(0, 5)
plt.legend()
plt.tight_layout()
plt.savefig("images/03_csat_by_type.png", dpi=150)
plt.close()

print("Selesai! 3 grafik berhasil disimpan di folder images/")