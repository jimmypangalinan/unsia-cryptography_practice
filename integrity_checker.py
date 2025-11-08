import os
import json
from datetime import datetime

def create_integrity_database(directory):
    """
    Buat database integritas untuk semua file dalam direktori
    """
    integrity_db = {}
    
    for root, dirs, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            file_hash = hash_file(file_path, 'sha256')
            
            integrity_db[file_path] = {
                'hash': file_hash,
                'size': os.path.getsize(file_path),
                'last_modified': os.path.getmtime(file_path),
                'checked_date': datetime.now().isoformat()
            }
    
    # Simpan database
    with open('integrity_db.json', 'w') as f:
        json.dump(integrity_db, f, indent=2)
    
    print(f"Integrity database created for {len(integrity_db)} files")
    return integrity_db

def verify_integrity(directory):
    """
    Verifikasi integritas file menggunakan database yang tersimpan
    """
    try:
        with open('integrity_db.json', 'r') as f:
            integrity_db = json.load(f)
    except FileNotFoundError:
        print("Integrity database not found. Create one first.")
        return
    
    compromised_files = []
    missing_files = []
    new_files = []
    
    # Check existing files
    for file_path, stored_info in integrity_db.items():
        if os.path.exists(file_path):
            current_hash = hash_file(file_path, 'sha256')
            if current_hash != stored_info['hash']:
                compromised_files.append(file_path)
        else:
            missing_files.append(file_path)
    
    # Check for new files
    for root, dirs, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            if file_path not in integrity_db:
                new_files.append(file_path)
    
    # Report results
    print("\n=== INTEGRITY CHECK RESULTS ===")
    print(f"Compromised files: {len(compromised_files)}")
    for file in compromised_files:
        print(f"  - {file}")
    
    print(f"Missing files: {len(missing_files)}")
    for file in missing_files:
        print(f"  - {file}")
    
    print(f"New files: {len(new_files)}")
    for file in new_files:
        print(f"  - {file}")