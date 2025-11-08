def caesar_encrypt(text, shift):
    """
    Fungsi untuk mengenkripsi teks menggunakan Caesar Cipher
    
    Parameters:
    text (str): Teks yang akan dienkripsi
    shift (int): Jumlah pergeseran karakter (1-25)
    
    Returns:
    str: Teks terenkripsi (ciphertext)
    """
    result = ""
    
    # Iterasi setiap karakter dalam teks
    for char in text:
        # Periksa apakah karakter adalah huruf
        if char.isalpha():
            # Tentukan offset ASCII (A=65, a=97)
            ascii_offset = 65 if char.isupper() else 97
            
            # Hitung posisi baru dengan modulo 26 untuk wrap-around
            new_char = chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
            result += new_char
        else:
            # Karakter non-alphabet tetap sama (spasi, tanda baca, angka)
            result += char
    
    return result


def caesar_decrypt(text, shift):
    """
    Fungsi untuk mendekripsi teks Caesar Cipher
    
    Parameters:
    text (str): Teks terenkripsi (ciphertext)
    shift (int): Jumlah pergeseran yang digunakan saat enkripsi
    
    Returns:
    str: Teks asli (plaintext)
    """
    # Dekripsi adalah enkripsi dengan pergeseran negatif
    return caesar_encrypt(text, -shift)


def brute_force_caesar(ciphertext):
    """
    Fungsi untuk melakukan brute force attack pada Caesar Cipher
    
    Parameters:
    ciphertext (str): Teks terenkripsi
    
    Returns:
    dict: Dictionary dengan semua kemungkinan dekripsi
    """
    results = {}
    
    print("Brute Force Attack Results:")
    print("=" * 50)
    
    for shift in range(1, 26):
        decrypted = caesar_decrypt(ciphertext, shift)
        results[shift] = decrypted
        print(f"Shift {shift:2d}: {decrypted}")
    
    return results


def main():
    """
    Fungsi utama untuk demonstrasi Caesar Cipher
    """
    print("=== CAESAR CIPHER IMPLEMENTATION ===\n")
    
    # Test Case 1: Enkripsi Dasar
    plaintext = "Hello World"
    shift = 3
    
    print(f"Original Text: {plaintext}")
    print(f"Shift Value: {shift}")
    
    # Proses enkripsi
    encrypted = caesar_encrypt(plaintext, shift)
    print(f"Encrypted: {encrypted}")
    
    # Proses dekripsi
    decrypted = caesar_decrypt(encrypted, shift)
    print(f"Decrypted: {decrypted}")
    
    print("\n" + "=" * 50)
    
    # Test Case 2: Interactive Mode
    print("\n=== INTERACTIVE MODE ===")
    
    while True:
        print("\nPilih operasi:")
        print("1. Enkripsi")
        print("2. Dekripsi")
        print("3. Brute Force Attack")
        print("4. Keluar")
        
        choice = input("Masukkan pilihan (1-4): ")
        
        if choice == '1':
            text = input("Masukkan teks untuk dienkripsi: ")
            shift = int(input("Masukkan nilai shift (1-25): "))
            result = caesar_encrypt(text, shift)
            print(f"Hasil enkripsi: {result}")
            
        elif choice == '2':
            text = input("Masukkan teks untuk didekripsi: ")
            shift = int(input("Masukkan nilai shift: "))
            result = caesar_decrypt(text, shift)
            print(f"Hasil dekripsi: {result}")
            
        elif choice == '3':
            text = input("Masukkan ciphertext untuk brute force: ")
            brute_force_caesar(text)
            
        elif choice == '4':
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()