import hashlib
import csv
from pathlib import Path

# Project directory
LAB_DIR = Path(__file__).parent

# File locations
BASELINE_FILE = LAB_DIR / "baseline_hashes.csv"
QUARANTINE_FILE = LAB_DIR / "Quarantine" / "document.txt"
RECOVERY_FILE = LAB_DIR / "Recovery" / "document.txt"

# Calculate SHA-256 hash
def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest().upper()


# Read original document hash from baseline CSV
original_hash = None

with open(BASELINE_FILE, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["Path"].replace("\\", "/").endswith(
            "VictimFiles/document.txt"
        ):
            original_hash = row["Hash"].strip().upper()
            break

if original_hash is None:
    raise ValueError("Original document hash not found in baseline CSV.")

# Calculate current hashes
quarantine_hash = calculate_hash(QUARANTINE_FILE)
recovery_hash = calculate_hash(RECOVERY_FILE)

# Display results
print("\n===== SHA-256 HASH COMPARISON =====")

print("\nOriginal Document Hash:  ", original_hash)
print("Quarantine Document Hash:", quarantine_hash)
print("Recovery Document Hash:  ", recovery_hash)

# Compare all three pairs
print("\n===== COMPARISON RESULTS =====")

comparisons = [
    ("Original vs Quarantine", original_hash, quarantine_hash),
    ("Original vs Recovery", original_hash, recovery_hash),
    ("Quarantine vs Recovery", quarantine_hash, recovery_hash)
]

for name, hash1, hash2 in comparisons:
    if hash1 == hash2:
        print(f"[MATCH]     {name}")
    else:
        print(f"[NO MATCH]  {name}")

print("\n===== VERIFICATION COMPLETED =====")