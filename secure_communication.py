def secure_message_system():
    """
    Sistem komunikasi aman yang menggabungkan Caesar Cipher dan Hash
    """
    print("=== SECURE MESSAGE SYSTEM ===\n")
    
    while True:
        print("1. Send Secure Message")
        print("2. Receive Secure Message")
        print("3. Exit")
        
        choice = input("\nChoose option: ")
        
        if choice == '1':
            # Send message
            message = input("Enter your message: ")
            password = input("Enter password for encryption: ")
            
            # Generate shift dari password hash
            password_hash = generate_sha256(password)
            shift = int(password_hash[:2], 16) % 25 + 1  # Convert hex ke shift 1-25
            
            # Encrypt message
            encrypted_message = caesar_encrypt(message, shift)
            
            # Generate message integrity hash
            message_hash = generate_sha256(encrypted_message)
            
            print(f"\n--- SECURE MESSAGE PACKAGE ---")
            print(f"Encrypted Message: {encrypted_message}")
            print(f"Message Hash: {message_hash}")
            print(f"Shift Used: {shift}")
            print("--- END PACKAGE ---\n")
            
        elif choice == '2':
            # Receive message
            encrypted_message = input("Enter encrypted message: ")
            received_hash = input("Enter message hash: ")
            password = input("Enter password: ")
            
            # Verify integrity
            computed_hash = generate_sha256(encrypted_message)
            if computed_hash != received_hash:
                print("⚠️  MESSAGE INTEGRITY COMPROMISED!")
                continue
            
            # Decrypt message
            password_hash = generate_sha256(password)
            shift = int(password_hash[:2], 16) % 25 + 1
            
            decrypted_message = caesar_decrypt(encrypted_message, shift)
            
            print(f"\n✅ Message verified and decrypted:")
            print(f"Original Message: {decrypted_message}\n")
            
        elif choice == '3':
            break

secure_message_system()