from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "sinhvien.csv"

if not CSV_PATH.exists():
    source_csv = (
        BASE_DIR.parent
        / "HIT-Python-Private-2026"
        / "Lesson 8"
        / "sinhvien.csv"
    )
    if source_csv.exists():
        CSV_PATH = source_csv
    else:
        raise FileNotFoundError(
            "Khong tim thay sinhvien.csv. Hay dat file CSV canh lesson8.py."
        )

SUBJECTS = ["giải tích", "triết", "dstt"]

# Bài 1
df = pd.read_csv(CSV_PATH)
print("5 dong dau:")
print(df.head())
print("\nSo dong, so cot:", df.shape)
print("\nSo sinh vien theo lop:")
print(df["class"].value_counts().sort_index())
print("\nSo diem thieu tung mon:")
print(df[SUBJECTS].isna().sum())

# Bài 2
df["average"] = df[SUBJECTS].mean(axis=1, skipna=False)
top_three = (
    df.dropna(subset=SUBJECTS)
    .sort_values("average", ascending=False)
    .loc[:, ["name", "class", "average"]]
    .head(3)
)
print("\n3 sinh vien co diem trung binh cao nhat:")
print(top_three.to_string(index=False, formatters={"average": "{:.2f}".format}))
print(f"\nSo sinh vien du diem: {df['average'].notna().sum()}")
print(f"So sinh vien chua tinh duoc average: {df['average'].isna().sum()}")

# Bài 3
df_filled = df.copy()
medians = df_filled[SUBJECTS].median()
df_filled[SUBJECTS] = df_filled[SUBJECTS].fillna(medians)
df_filled["average"] = df_filled[SUBJECTS].mean(axis=1)
print("\nTrung vi dung de dien:")
print(medians)
print("\nSo dong co average sau khi dien:", df_filled["average"].notna().sum())
print("So average con thieu trong df goc:", df["average"].isna().sum())
df_filled.to_csv(BASE_DIR / "sinhvien_ketqua.csv", index=False, encoding="utf-8-sig")

# Bài 4
dstt_by_class = df.groupby("class")["dstt"].agg(["count", "mean"])
print("\nSo diem DSTT va diem trung binh theo lop:")
print(dstt_by_class.rename(columns={"count": "so diem", "mean": "diem trung binh"}))

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
dstt_by_class["mean"].plot(kind="bar", ax=axes[0], color="cornflowerblue")
axes[0].set_title("Diem DSTT trung binh theo lop")
axes[0].set_xlabel("Lop")
axes[0].set_ylabel("Diem trung binh")
axes[0].set_ylim(0, 10)
axes[0].tick_params(axis="x", rotation=0)

dstt_scores = df["dstt"].dropna()
axes[1].hist(dstt_scores, bins=[0, 2, 4, 6, 8, 10], edgecolor="black")
axes[1].set_title("Phan bo diem DSTT")
axes[1].set_xlabel("Diem DSTT")
axes[1].set_ylabel("So sinh vien")
fig.tight_layout()
fig.savefig(BASE_DIR / "bao_cao_diem.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close(fig)

# Bài 5
weeks = np.arange(1, 6)
an_hours = [3, 5, 4, 6, 8]
binh_hours = [2, 3, 5, 5, 6]
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(weeks, an_hours, color="tab:blue", marker="o", label="An")
ax.plot(weeks, binh_hours, color="tab:orange", marker="s", label="Binh")
ax.set_title("So gio tu hoc trong 5 tuan")
ax.set_xlabel("Tuan")
ax.set_ylabel("So gio")
ax.set_xticks(weeks)
ax.grid(True, alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(BASE_DIR / "gio_tu_hoc.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close(fig)
print("\nNhan xet tu hoc: Tuan 3 Binh hoc nhieu hon An 1 gio; den tuan 5 An hoc nhieu hon Binh 2 gio.")