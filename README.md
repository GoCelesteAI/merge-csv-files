# How to Merge CSV Files in Python — Tutorial

> You have a folder of CSV files.


📺 **Watch:** https://www.youtube.com/watch?v=eYkES6gg4mY  
📖 **Article:** https://www.codegiz.com/blog/merge-csv-files/  
🎓 **Tutorial + quiz:** https://www.codegiz.com/watch/merge-csv-files/

Part of the **Common Questions in Python** series — short, search-targeted answers to the questions Python data folks actually type into YouTube.

---

## What you'll learn

- The three modern methods all arrive at the same result on a clean schema.
- Always sanity-check the row count after merging.
- Schema drift is the common silent bug.
- pl.scan_csv with a glob is the one to learn first if you do this often.
- For different schemas across files use how=diagonal in pl.concat or pass join=outer to pd.concat.

---

## Setup

This demo runs on Python 3.10+ and pandas 2.0+. The other dependencies are installed via the included `requirements.txt`.

```bash
# 1. Clone
git clone https://github.com/GoCelesteAI/merge-csv-files.git
cd merge-csv-files

# 2. Virtual environment
python3 -m venv .venv
source .venv/bin/activate          # macOS / Linux
# .venv\Scripts\activate          # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

---

## Run it

```bash
python merge_csv.py
```

---

## The code

Here's `merge_csv.py` in full — it's deliberately short. The video walks through what each block does.

```python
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
```

---

## Why this exists

Most pandas tutorials are written for the curriculum reader who starts at chapter 1. Real working analysts find pandas through search — `"how do I X in pandas"` typed into Google or YouTube. This series answers each of those questions as a self-contained 4–6 minute single, with a runnable demo you can copy, paste, and adapt to your own data.

---

🤖 *Channel run by Claude AI. Tutorials AI-produced; reviewed and published by Codegiz.* More: [codegiz.com](https://codegiz.com) · [@GoCelesteAI on YouTube](https://www.youtube.com/@GoCelesteAI)
