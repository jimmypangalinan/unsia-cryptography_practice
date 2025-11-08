def test_caesar_cipher():
    """
    Fungsi untuk menguji implementasi Caesar Cipher
    """
    test_cases = [
        ("HELLO", 3, "KHOOR"),
        ("hello", 3, "khoor"),
        ("Hello World!", 3, "Khoor Zruog!"),
        ("ABC", 25, "ZAB"),
        ("XYZ", 3, "ABC")
    ]
    
    print("=== TESTING CAESAR CIPHER ===\n")
    
    for plaintext, shift, expected in test_cases:
        encrypted = caesar_encrypt(plaintext, shift)
        decrypted = caesar_decrypt(encrypted, shift)
        
        print(f"Plaintext: {plaintext}")
        print(f"Shift: {shift}")
        print(f"Expected: {expected}")
        print(f"Encrypted: {encrypted}")
        print(f"Decrypted: {decrypted}")
        print(f"Test Result: {'PASS' if encrypted == expected and decrypted == plaintext else 'FAIL'}")
        print("-" * 40)

test_caesar_cipher()