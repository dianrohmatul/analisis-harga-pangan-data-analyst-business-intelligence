"""ETL PIHPS: file Excel 'Tabel Harga' (format lebar) -> tabel panjang (tidy) + laporan kualitas data.
Pakai:  python etl_pihps.py <folder_xlsx> manifest.csv <folder_output>
Satu baris manifest per file. Kolom: file, tipe (daerah|komoditas), jenis_pasar, provinsi, komoditas.
 - tipe=daerah    : baris = komoditas (induk bernomor romawi, sub bernomor angka); isi 'provinsi' di manifest
 - tipe=komoditas : baris = provinsi; isi 'komoditas' di manifest
"""
import sys, re, pandas as pd, numpy as np
from pathlib import Path

ROMAWI = re.compile(r"^[IVXL]+$")

def baca(path):
    df = pd.read_excel(path, dtype=str)
    df.columns = [str(c).strip() for c in df.columns]
    tgl = df.columns[2:]
    long = df.melt(id_vars=df.columns[:2].tolist(), value_vars=tgl, var_name="tanggal_raw", value_name="harga_raw")
    long.columns = ["no", "baris", "tanggal_raw", "harga_raw"]
    long["no"] = long["no"].str.strip()
    long["baris"] = long["baris"].str.strip()
    long["tanggal"] = pd.to_datetime(long["tanggal_raw"].str.replace(" ", "", regex=False), format="%d/%m/%Y")
    h = long["harga_raw"].str.strip().replace({"-": np.nan, "": np.nan})
    long["harga"] = pd.to_numeric(h.str.replace(",", "", regex=False), errors="coerce")
    long["level"] = np.where(long["no"].str.match(ROMAWI), "induk", "sub")
    return long.drop(columns=["tanggal_raw", "harga_raw"])

def proses(folder, manifest):
    hasil = []
    for _, m in manifest.iterrows():
        d = baca(Path(folder) / m["file"])
        d["jenis_pasar"] = m["jenis_pasar"]
        d["sumber_file"] = m["file"]
        if m["tipe"] == "daerah":
            d["provinsi"] = m["provinsi"]
            d["komoditas_induk"] = np.where(d["level"] == "induk", d["baris"], np.nan)
            d["komoditas_induk"] = pd.Series(d["komoditas_induk"]).ffill()
            d["komoditas"] = d["baris"]
        else:
            d["provinsi"] = d["baris"]
            d["komoditas"] = m["komoditas"]
            d["komoditas_induk"] = m["komoditas"]
            d["level"] = "provinsi"
        hasil.append(d[["tanggal", "jenis_pasar", "provinsi", "komoditas_induk", "komoditas", "level", "harga", "sumber_file"]])
    return pd.concat(hasil, ignore_index=True)

def laporan(df):
    out = []
    out.append(f"Baris: {len(df):,} | Periode: {df.tanggal.min().date()} s/d {df.tanggal.max().date()} | Hari unik: {df.tanggal.nunique()}")
    out.append(f"Missing harga: {df.harga.isna().sum():,} ({df.harga.isna().mean():.1%})")
    out.append(f"Duplikat kunci: {df.duplicated(['tanggal','jenis_pasar','provinsi','komoditas']).sum()}")
    miss = df[df.harga.isna()].groupby(["jenis_pasar", "provinsi"]).size().sort_values(ascending=False).head(10)
    out.append("Missing terbanyak per provinsi:\n" + miss.to_string())
    return "\n".join(out)

if __name__ == "__main__":
    folder, man, outdir = sys.argv[1], pd.read_csv(sys.argv[2]), Path(sys.argv[3])
    outdir.mkdir(parents=True, exist_ok=True)
    df = proses(folder, man)
    df.to_csv(outdir / "harga_pangan_long.csv", index=False)
    txt = laporan(df)
    (outdir / "laporan_kualitas_data.txt").write_text(txt)
    print(txt)
