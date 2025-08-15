def caesar_cipher_encrypt(text, shift):
    encrypted_text = ""
    if shift == 0:
        brute_force_caesar(text)
        print("\n--- returning user_imput ---")
        return text #return original text 
    else:
        for char in text:
            if char.islower():
                new_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
                encrypted_text += new_char
            elif char.isupper():
                new_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
                encrypted_text += new_char
            else:
                encrypted_text += char
        return encrypted_text
    
def brute_force_caesar(text):
    print("\n--- Brute Force Caesar Decryption ---")
    for shift in range(1, 26):
        decrypted = caesar_cipher_encrypt(text, -shift)
        print(f"Shift {shift:2d}: {decrypted}")   
    
def main(user_input):
    shift = int(input("Type a number for Caesar Shift or 0 for Brute Force:"))
    return caesar_cipher_encrypt(user_input, shift)    
    
if __name__ == "__main__":
    text = input("Text to encrypt: ")
    shift = int(input("Type a number for Caesar Shift or 0 for Brute Force:"))
    print("Encrypted:", caesar_cipher_encrypt(text, shift))
