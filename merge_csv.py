"""merge_csv.py — three CSVs in a folder, three ways to merge them.

Run:
  python merge_csv.py
"""
import glob
import pandas as pd
import polars as pl

files = sorted(glob.glob("prices_*.csv"))
print("Files found:")
for f in files:
  print(f"  {f}")

# Method 1: pandas
pd_merged = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
print(f"\npandas concat:        {pd_merged.shape}")

# Method 2: polars eager
pl_merged = pl.concat([pl.read_csv(f) for f in files])
print(f"polars concat:        {pl_merged.shape}")

# Method 3: polars lazy with glob
pl_glob = pl.scan_csv("prices_*.csv").collect()
print(f"polars scan_csv glob: {pl_glob.shape}")
