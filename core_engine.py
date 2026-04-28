from PIL import Image
import imagehash
import os

def run_verification(official_img, suspicious_img):
    print("--- VENOM TRACE: PERCEPTUAL HASHING ENGINE ---")
    
    # Load and Hash
    hash_off = imagehash.phash(Image.open(official_img))
    hash_sus = imagehash.phash(Image.open(suspicious_img))
    
    # Calculate Hamming Distance (Difference between hashes)
    distance = hash_off - hash_sus
    
    print(f"Official Hash:   {hash_off}")
    print(f"Suspicious Hash: {hash_sus}")
    print(f"Hamming Distance: {distance}")
    
    if distance <= 5:
        print("\n[ALERT] MATCH DETECTED: High similarity found.")
    else:
        print("\n[SAFE] NO MATCH: Media appears unique.")

# This looks for files in your folder to test
if __name__ == "__main__":
    # We will define these filenames in Step 3
    off = "official.jpg"
    sus = "stolen.jpg"
    
    if os.path.exists(off) and os.path.exists(sus):
        run_verification(off, sus)
    else:
        print(f"Error: Please add '{off}' and '{sus}' to this folder to test.")