import pandas as pd
import os
import glob
from rdkit import Chem

DOWNLOAD_DIR = "download"
BRICK_DIR = "brick"
OUTPUT_FILE = os.path.join(BRICK_DIR, "data.parquet")

def build_brick():
    # Look for csv or tab
    files = glob.glob(os.path.join(DOWNLOAD_DIR, "*"))
    input_file = None
    for f in files:
        if f.endswith(".csv") or f.endswith(".tab"):
            input_file = f
            break
            
    if not input_file:
        raise FileNotFoundError("No CSV/TAB file found in download directory")
    
    print(f"Processing {input_file}...")
    
    # Check extension to determine delimiter
    if input_file.endswith(".tab"):
        df = pd.read_csv(input_file, sep='\t')
    else:
        df = pd.read_csv(input_file)
    
    # Clean up column names
    df.columns = df.columns.str.strip()
    
    # Check for SMILES column
    smiles_col = None
    for col in df.columns:
        if "smi" in col.lower():
            smiles_col = col
            break
            
    if not smiles_col:
        print("Warning: Could not identify a SMILES column by name. checking content...")
        print(f"Columns: {df.columns}")
    else:
        print(f"Found SMILES column: {smiles_col}")

    # Save to parquet
    os.makedirs(BRICK_DIR, exist_ok=True)
    df.to_parquet(OUTPUT_FILE, index=False)
    print(f"Saved {len(df)} records to {OUTPUT_FILE}")

if __name__ == "__main__":
    build_brick()
