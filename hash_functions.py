import hashlib
import time
import os


def generate_md5(text):
    """
    Generate MD5 hash dari input text
    
    Parameters:
    text (str): Input text
    
    Returns:
    str: MD5 hash dalam format hexadecimal
    """
    return hashlib.md5(text.encode('utf-8')).hexdigest()


def generate_sha256(text):
    """
    Generate SHA-256 hash dari input text
    
    Parameters:
    text (str): Input text
    
    Returns:
    str: SHA-256 hash dalam format hexadecimal
    """
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def generate_sha1(text):
    """
    Generate SHA-1 hash dari input text
    
    Parameters:
    text (str): Input text
    
    Returns:
    str: SHA-1 hash dalam format hexadecimal
    """
    return hashlib.sha1(text.encode('utf-8')).hexdigest()


def generate_sha512(text):
    """
    Generate SHA-512 hash dari input text
    
    Parameters:
    text (str): Input text
    
    Returns:
    str: SHA-512 hash dalam format hexadecimal
    """
    return hashlib.sha512(text.encode('utf-8')).hexdigest()


def hash_file(file_path, algorithm='sha256'):
    """
    Generate hash dari file
    
    Parameters:
    file_path (str): Path ke file
    algorithm (str): Algoritma hash yang digunakan
    
    Returns:
    str: Hash dari file
    """
    hash_algorithms = {
        'md5': hashlib.md5(),
        'sha1': hashlib.sha1(),
        'sha256': hashlib.sha256(),
        'sha512': hashlib.sha512()
    }
    
    if algorithm.lower() not in hash_algorithms:
        raise ValueError(f"Algorithm {algorithm} not supported")
    
    hasher = hash_algorithms[algorithm.lower()]
    
    try:
        with open(file_path, 'rb') as file:
            # Baca file dalam chunk untuk efisiensi memory
            for chunk in iter(lambda: file.read(4096), b""):
                hasher.update(chunk)
        return hasher.hexdigest()
    except FileNotFoundError:
        return f"Error: File {file_path} not found"


def compare_hashes(text1, text2, algorithm='sha256'):
    """
    Bandingkan hash dari dua teks
    
    Parameters:
    text1 (str): Teks pertama
    text2 (str): Teks kedua
    algorithm (str): Algoritma hash yang digunakan
    
    Returns:
    dict: Hasil perbandingan
    """
    hash_functions_map = {
        'md5': generate_md5,
        'sha1': generate_sha1,
        'sha256': generate_sha256,
        'sha512': generate_sha512
    }
    
    hash_func = hash_functions_map.get(algorithm.lower())
    if not hash_func:
        raise ValueError(f"Algorithm {algorithm} not supported")
    
    hash1 = hash_func(text1)
    hash2 = hash_func(text2)
    
    return {
        'text1': text1,
        'text2': text2,
        'hash1': hash1,
        'hash2': hash2,
        'identical': hash1 == hash2,
        'algorithm': algorithm.upper()
    }


def demonstrate_avalanche_effect():
    """
    Demonstrasi avalanche effect dalam hash functions
    """
    original = "Hello World"
    modified = "Hello World!"  # Hanya tambah satu karakter
    
    print("=== AVALANCHE EFFECT DEMONSTRATION ===\n")
    
    algorithms = ['md5', 'sha1', 'sha256', 'sha512']
    
    for algo in algorithms:
        print(f"{algo.upper()} Hash Comparison:")
        result = compare_hashes(original, modified, algo)
        
        print(f"Original: '{result['text1']}'")
        print(f"Hash: {result['hash1']}")
        print(f"Modified: '{result['text2']}'")
        print(f"Hash: {result['hash2']}")
        print(f"Identical: {result['identical']}")
        print("-" * 60)


def password_security_demo():
    """
    Demonstrasi penggunaan hash untuk keamanan password
    """
    print("=== PASSWORD SECURITY DEMONSTRATION ===\n")
    
    passwords = ["password", "123456", "admin", "P@ssw0rd123!"]
    
    print("Password Security Analysis:")
    print("Password".ljust(15), "MD5 Hash".ljust(35), "SHA-256 Hash")
    print("-" * 100)
    
    for pwd in passwords:
        md5_hash = generate_md5(pwd)
        sha256_hash = generate_sha256(pwd)
        print(f"{pwd.ljust(15)} {md5_hash} {sha256_hash[:32]}...")


def performance_benchmark():
    """
    Benchmark performance berbagai algoritma hash
    """
    print("=== PERFORMANCE BENCHMARK ===\n")
    
    test_data = "Lorem ipsum dolor sit amet" * 1000  # Data test yang cukup besar
    algorithms = {
        'MD5': generate_md5,
        'SHA-1': generate_sha1,
        'SHA-256': generate_sha256,
        'SHA-512': generate_sha512
    }
    
    results = {}
    
    for name, func in algorithms.items():
        start_time = time.time()
        
        # Jalankan hash 1000 kali
        for _ in range(1000):
            func(test_data)
        
        end_time = time.time()
        execution_time = end_time - start_time
        results[name] = execution_time
        
        print(f"{name}: {execution_time:.4f} seconds")
    
    # Temukan yang tercepat
    fastest = min(results, key=results.get)
    print(f"\nFastest Algorithm: {fastest}")
    
    return results


def main():
    """
    Fungsi utama untuk demonstrasi hash functions
    """
    print("=== HASH FUNCTIONS IMPLEMENTATION ===\n")
    
    while True:
        print("\nPilih operasi:")
        print("1. Generate Hash dari Text")
        print("2. Generate Hash dari File")
        print("3. Compare Hash")
        print("4. Avalanche Effect Demo")
        print("5. Password Security Demo")
        print("6. Performance Benchmark")
        print("7. Keluar")
        
        choice = input("\nMasukkan pilihan (1-7): ")
        
        if choice == '1':
            text = input("Masukkan teks: ")
            print(f"\nHash Results untuk '{text}':")
            print(f"MD5:    {generate_md5(text)}")
            print(f"SHA-1:  {generate_sha1(text)}")
            print(f"SHA-256: {generate_sha256(text)}")
            print(f"SHA-512: {generate_sha512(text)}")
            
        elif choice == '2':
            file_path = input("Masukkan path file: ")
            algorithm = input("Pilih algoritma (md5/sha1/sha256/sha512): ").lower()
            result = hash_file(file_path, algorithm)
            print(f"\n{algorithm.upper()} hash dari {file_path}: {result}")
            
        elif choice == '3':
            text1 = input("Masukkan teks pertama: ")
            text2 = input("Masukkan teks kedua: ")
            algorithm = input("Pilih algoritma (md5/sha1/sha256/sha512): ").lower()
            result = compare_hashes(text1, text2, algorithm)
            
            print(f"\nHasil Perbandingan ({result['algorithm']}):")
            print(f"Text 1: {result['text1']}")
            print(f"Hash 1: {result['hash1']}")
            print(f"Text 2: {result['text2']}")
            print(f"Hash 2: {result['hash2']}")
            print(f"Identical: {result['identical']}")
            
        elif choice == '4':
            demonstrate_avalanche_effect()
            
        elif choice == '5':
            password_security_demo()
            
        elif choice == '6':
            performance_benchmark()
            
        elif choice == '7':
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()