import hashlib
import sys

def verify_pi(file_path):
    try:
        with open(file_path, 'r', encoding='ascii') as f:
            content = f.read().replace('\n', '').replace(' ', '').replace('3.', '')
        
        # Calculate SHA-256
        clean_pi = "3" + content
        checksum = hashlib.sha256(clean_pi.encode("ascii")).hexdigest()
        print(f"SHA-256: {checksum}")
    except FileNotFoundError:
        print("File not found.")

if __name__ == "__main__":
    verify_pi('docs/pi/pi-5000000.md')
