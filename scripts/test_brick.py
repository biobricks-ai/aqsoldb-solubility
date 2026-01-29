import pandas as pd
import os
import json
import sys

def test_brick():
    print("Running brick validation...")
    
    # 1. Check parquet
    if not os.path.exists("brick/data.parquet"):
        print("Error: brick/data.parquet missing")
        sys.exit(1)
        
    try:
        df = pd.read_parquet("brick/data.parquet")
        print(f"Parquet loaded. Rows: {len(df)}")
        if len(df) == 0:
            print("Error: Empty dataset")
            sys.exit(1)
            
        if "SMILES" not in df.columns:
            print("Error: SMILES column missing")
            sys.exit(1)
            
    except Exception as e:
        print(f"Error reading parquet: {e}")
        sys.exit(1)
        
    # 2. Check metadata
    required_files = [".bb/brick.jsonld", ".bb/provenance.jsonld", ".bb/datapackage.json"]
    for f in required_files:
        if not os.path.exists(f):
            print(f"Error: {f} missing")
            sys.exit(1)
            
        try:
            with open(f, 'r') as fh:
                json.load(fh)
        except Exception as e:
            print(f"Error parsing {f}: {e}")
            sys.exit(1)
            
    print("Validation passed!")

if __name__ == "__main__":
    test_brick()
