from pathlib import Path

# Safe ransomware simulation
# Works ONLY on dummy files inside victimfiles

LAB_DIR = Path(__file__).parent
VICTIM_DIR = LAB_DIR / "victimfiles"

print("=== SAFE RANSOMWARE SIMULATION ===")

if not VICTIM_DIR.exists():
    print("Victim folder not found!")
    raise SystemExit

files = list(VICTIM_DIR.glob("*.txt"))

if not files:
    print("No dummy text files found!")
    raise SystemExit

for file in files:
    print(f"[SIMULATED ENCRYPTION] {file.name}")

print("\nSimulation completed.")
print("No files were encrypted, modified, or deleted.")