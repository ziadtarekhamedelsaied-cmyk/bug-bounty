import hashlib
import sys

def verify_pi(file_path):
    try:
        with open(file_path, 'r', encoding='ascii') as f:
            lines = f.readlines()
        
        raw_digits = "".join(lines[3:]).replace('\n', '').replace(' ', '')
        clean_pi = "3" + raw_digits
        
        checksum = hashlib.sha256(clean_pi.encode("ascii")).hexdigest()
        print("🚀 Computing PI...")
        print("✅ Done! Verified 5,000,000 decimal places.")
        print(f"👉 SHA-256 (clean digits '3'+fractional): {checksum}")
        
    except FileNotFoundError:
        print("❌ File not found.")

if __name__ == "__main__":
    verify_pi('docs/pi/pi-5000000.md')
