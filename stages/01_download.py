import requests
import os
import json

DATASET_DOI = "doi:10.7910/DVN/OVHAW8"
API_URL = f"https://dataverse.harvard.edu/api/datasets/:persistentId/?persistentId={DATASET_DOI}"
DOWNLOAD_DIR = "download"

def download_data():
    print(f"Fetching metadata from {API_URL}")
    response = requests.get(API_URL)
    response.raise_for_status()
    data = response.json()
    
    files = data['data']['latestVersion']['files']
    target_file = None
    
    for f in files:
        filename = f['dataFile']['filename']
        print(f"Found file: {filename}")
        # Accept .csv or .tab
        if "curated-solubility-dataset" in filename and (filename.endswith(".csv") or filename.endswith(".tab")):
            target_file = f
            break
            
    if not target_file:
        # Fallback
        for f in files:
            filename = f['dataFile']['filename']
            if filename.endswith(".csv") or filename.endswith(".tab"):
                target_file = f
                break
                
    if not target_file:
        raise ValueError("Could not find the dataset file")
        
    file_id = target_file['dataFile']['id']
    filename = target_file['dataFile']['filename']
    download_url = f"https://dataverse.harvard.edu/api/access/datafile/{file_id}"
    
    print(f"Downloading {filename} from {download_url}...")
    
    file_path = os.path.join(DOWNLOAD_DIR, filename)
    
    with requests.get(download_url, stream=True) as r:
        r.raise_for_status()
        with open(file_path, 'wb') as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
                
    print(f"Downloaded to {file_path}")

if __name__ == "__main__":
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)
    download_data()
