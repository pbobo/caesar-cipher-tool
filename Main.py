# Caesar Cipher Encoder/Decoder
# Prendi Bobo

def caesar_encrypt(text, shift):
    encrypted = ""
    for char in text:
        if char.isalpha():  # Only shift letters
            base = ord('A') if char.isupper() else ord('a')
            encrypted += chr((ord(char) - base + shift) % 26 + base)
        else:
            encrypted += char  # Leave non-letters unchanged
    return encrypted

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)  # Decryption is just reverse shift

def brute_force_decrypt(text):
    print("\n🔍 Brute Force Results:")
    for key in range(1, 26):
        print(f"Shift {key}: {caesar_decrypt(text, key)}")

# --- Main Program ---
print("🔐 Caesar Cipher Tool")
choice = input("Do you want to (E)ncrypt, (D)ecrypt, or (B)rute force? ").upper()

if choice == "E":
    message = input("Enter your message: ")
    key = int(input("Enter shift key (1-25): "))
    encrypted = caesar_encrypt(message, key)
    print(f"\n🔒 Encrypted Message: {encrypted}")

elif choice == "D":
    message = input("Enter encrypted message: ")
    key = int(input("Enter shift key (1-25): "))
    decrypted = caesar_decrypt(message, key)
    print(f"\n🔓 Decrypted Message: {decrypted}")

elif choice == "B":
    message = input("Enter encrypted message: ")
    brute_force_decrypt(message)

else:
    print("❌ Invalid choice. Please select E, D, or B.")

