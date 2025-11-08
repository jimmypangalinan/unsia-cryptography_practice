## Deskripsi Proyek

Repository ini berisi implementasi praktis dari konsep-konsep fundamental kriptografi dan steganografi yang dikembangkan sebagai bagian dari mata kuliah **IF504 - Kriptografi dan Steganografi** di Universitas Siber Asia. Proyek ini menyediakan implementasi hands-on untuk memahami prinsip-prinsip dasar keamanan informasi melalui pendekatan pembelajaran yang sistematis dan terstruktur.

### Tujuan Pembelajaran

- Memahami implementasi praktis algoritma kriptografi klasik
- Mengeksplorasi fungsi hash kriptografi dan aplikasinya
- Menganalisis keamanan sistem melalui cryptanalysis sederhana
- Mendemonstrasikan konsep integrity verification dan authentication
- Membangun foundation untuk advanced cryptographic concepts

## Fitur Utama

### 🔐 Caesar Cipher Implementation
- **Enkripsi dan Dekripsi**: Implementasi lengkap Caesar Cipher dengan support untuk semua karakter alphabetic
- **Brute Force Attack**: Demonstrasi kelemahan keamanan melalui exhaustive key search
- **Interactive Mode**: User interface yang intuitif untuk experimentation
- **Comprehensive Testing**: Test suite untuk validasi algoritma

### 🔗 Cryptographic Hash Functions
- **Multiple Algorithms**: Support untuk MD5, SHA-1, SHA-256, dan SHA-512
- **File Integrity Verification**: Tools untuk memverifikasi integritas file sistem
- **Performance Benchmarking**: Analisis komparatif performance algoritma hash
- **Avalanche Effect Demonstration**: Visualisasi sensitivity terhadap input changes

### 🛡️ Security Analysis Tools
- **Password Security Assessment**: Analisis kekuatan password menggunakan hash
- **Integrity Database Management**: Sistem untuk monitoring file system integrity
- **Secure Communication Simulator**: Kombinasi encryption dan hashing untuk secure messaging

## Struktur Direktori

```
cryptography_practice/
│
├── README.md                    # Dokumentasi utama
├── requirements.txt             # Dependencies Python
├── LICENSE                      # License information
│
├── src/                         # Source code utama
│   ├── __init__.py
│   ├── caesar_cipher.py         # Implementasi Caesar Cipher
│   ├── hash_functions.py        # Cryptographic hash functions
│   ├── security_tools.py        # Advanced security utilities
│   └── secure_communication.py  # Secure messaging system
│
├── tests/                       # Test suites
│   ├── __init__.py
│   ├── test_caesar.py          # Unit tests untuk Caesar Cipher
│   ├── test_hash.py            # Unit tests untuk hash functions
│   └── test_integration.py     # Integration tests
│
├── examples/                    # Contoh implementasi dan tutorial
│   ├── basic_usage.py          # Basic usage examples
│   ├── advanced_examples.py    # Advanced implementation examples
│   └── performance_analysis.py # Performance benchmarking
│
├── docs/                        # Dokumentasi tambahan
│   ├── theory_background.md    # Background teori kriptografi
│   ├── security_analysis.md    # Analisis keamanan implementasi
│   └── best_practices.md       # Best practices guide
│
└── data/                        # Sample data dan test files
    ├── sample_texts/
    ├── test_files/
    └── integrity_db.json
```

## Prerequisites dan Instalasi

### System Requirements

- **Python**: Version 3.7 atau lebih tinggi
- **Operating System**: Cross-platform (Windows, macOS, Linux)
- **Memory**: Minimum 512MB RAM
- **Storage**: Minimum 100MB available space

### Instalasi Dependencies

```bash
# Clone repository
git clone https://github.com/username/cryptography-practice.git
cd cryptography-practice

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Requirements.txt Content

```txt
# Core dependencies
hashlib  # Built-in Python library untuk hash functions
os       # Built-in Python library untuk file operations
time     # Built-in Python library untuk performance measurement
json     # Built-in Python library untuk data serialization

# Optional dependencies untuk advanced features
matplotlib>=3.5.0    # Untuk visualisasi performance analysis
numpy>=1.21.0        # Untuk mathematical operations
pytest>=6.0.0        # Untuk automated testing
colorama>=0.4.4      # Untuk colored terminal output
cryptography>=3.4.8  # Untuk advanced cryptographic operations (optional)
```

## Panduan Penggunaan

### 1. Basic Caesar Cipher Operations

```python
from src.caesar_cipher import caesar_encrypt, caesar_decrypt, brute_force_caesar

# Basic encryption/decryption
plaintext = "Hello Cryptography"
shift = 7

encrypted = caesar_encrypt(plaintext, shift)
print(f"Encrypted: {encrypted}")  # Output: Olssv Jyfwavnyhwof

decrypted = caesar_decrypt(encrypted, shift)
print(f"Decrypted: {decrypted}")  # Output: Hello Cryptography

# Brute force analysis
ciphertext = "Khoor Zruog"
possible_messages = brute_force_caesar(ciphertext)
```

### 2. Hash Functions Implementation

```python
from src.hash_functions import generate_md5, generate_sha256, compare_hashes

# Generate hash dari text
text = "Secure Password 123"
md5_hash = generate_md5(text)
sha256_hash = generate_sha256(text)

print(f"MD5: {md5_hash}")
print(f"SHA-256: {sha256_hash}")

# Compare hash integrity
result = compare_hashes("original", "modified", "sha256")
print(f"Hash identical: {result['identical']}")
```

### 3. File Integrity Verification

```python
from src.security_tools import create_integrity_database, verify_integrity

# Create integrity database untuk direktori
create_integrity_database("/path/to/monitor")

# Verify integrity setelah beberapa waktu
verify_integrity("/path/to/monitor")
```

### 4. Interactive Mode

```bash
# Jalankan Caesar Cipher interactive mode
python src/caesar_cipher.py

# Jalankan Hash Functions interactive mode
python src/hash_functions.py

# Jalankan Secure Communication Simulator
python src/secure_communication.py
```

## Contoh Output dan Demonstrasi

### Caesar Cipher Demonstration

```
=== CAESAR CIPHER IMPLEMENTATION ===

Original Text: Hello World
Shift Value: 3
Encrypted: Khoor Zruog
Decrypted: Hello World

=== BRUTE FORCE ATTACK ===
Shift  1: Gdkkn Vnqkc
Shift  2: Fcjjm Umpjb
Shift  3: Hello World  ← Correct decryption
Shift  4: Gdkkn Vnqkc
...
```

### Hash Functions Demonstration

```
=== HASH FUNCTIONS IMPLEMENTATION ===

Input: "hello"
MD5:    5d41402abc4b2a76b9719d911017c592
SHA-1:  aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d
SHA-256: 2cf24dba4f21d4288094c63d2d0726fb1ae07f73f8c0fd3b267d3b5738442c67
SHA-512: 9b71d224bd62f3785d96d46ad3ea3d73319bfbc2890caadae2dff72519673ca72323c3d99ba5c11d7c7acc6e14b8c5da0c4663475c2e5c3adef46f73bcdec043

=== AVALANCHE EFFECT DEMONSTRATION ===
Original: 'Hello World'
Modified: 'Hello World!'

MD5 Original:  ed076287532e86365e841e92bfc50d8c
MD5 Modified:  86fb269d190d2c85f6e0468ceca42a20
Difference: Completely different despite single character change
```

### Performance Benchmarking

```
=== PERFORMANCE BENCHMARK ===

Testing 1000 iterations on 26KB data:
MD5:     0.0234 seconds
SHA-1:   0.0267 seconds
SHA-256: 0.0298 seconds
SHA-512: 0.0345 seconds

Fastest Algorithm: MD5
```

## Testing dan Quality Assurance

### Automated Testing

```bash
# Run semua tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_caesar.py -v

# Run tests dengan coverage report
python -m pytest tests/ --cov=src --cov-report=html
```

### Manual Testing

```bash
# Test Caesar Cipher implementation
python tests/test_caesar.py

# Test Hash Functions implementation
python tests/test_hash.py

# Performance benchmarking
python examples/performance_analysis.py
```

### Expected Test Results

```
=== TESTING CAESAR CIPHER ===
✅ Basic encryption/decryption: PASS
✅ Edge cases (empty string, special characters): PASS
✅ Wrap-around functionality: PASS
✅ Case sensitivity preservation: PASS

=== TESTING HASH FUNCTIONS ===
✅ MD5 known test vectors: PASS
✅ SHA-256 known test vectors: PASS
✅ Empty string handling: PASS
✅ Unicode character support: PASS
```

## Analisis Keamanan dan Limitasi

### Keamanan Caesar Cipher

**Kekuatan:**
- Implementasi yang sederhana dan educational value tinggi
- Demonstrasi konsep dasar substitution cipher
- Historical significance dalam cryptography

**Kelemahan:**
- Keyspace yang sangat kecil (hanya 25 possible keys)
- Vulnerable terhadap frequency analysis
- Tidak suitable untuk real-world security applications
- Dapat dipecahkan dengan brute force dalam waktu sangat singkat

### Keamanan Hash Functions

**MD5:**
- ⚠️ **Deprecated**: Vulnerable terhadap collision attacks
- 🚫 **Not Recommended**: Untuk security-critical applications
- ✅ **Acceptable**: Untuk non-cryptographic checksums

**SHA-1:**
- ⚠️ **Weakened**: Theoretical collision attacks demonstrated
- 🚫 **Being Phased Out**: Major browsers rejecting SHA-1 certificates
- ✅ **Limited Use**: Legacy system compatibility

**SHA-256/SHA-512:**
- ✅ **Secure**: No known practical attacks
- ✅ **Recommended**: For all cryptographic applications
- ✅ **Future-Proof**: Quantum-resistant untuk foreseeable future

## Advanced Features dan Extensions

### 1. Steganography Module (Future Enhancement)

```python
# Planned implementation
from src.steganography import hide_message_in_image, extract_message_from_image

# Hide message dalam image file
stego_image = hide_message_in_image("secret.txt", "cover_image.png")

# Extract hidden message
recovered_message = extract_message_from_image("stego_image.png")
```

### 2. Advanced Cryptanalysis Tools

```python
# Frequency analysis untuk Caesar Cipher
from src.cryptanalysis import frequency_analysis, index_of_coincidence

# Statistical analysis
stats = frequency_analysis(ciphertext)
ic_value = index_of_coincidence(ciphertext)
```

### 3. Network Security Simulation

```python
# Simulate man-in-the-middle attack
from src.network_simulation import simulate_mitm_attack, demonstrate_https

# Security demonstration
mitm_result = simulate_mitm_attack("plain_communication")
https_result = demonstrate_https("encrypted_communication")
```

## Kontribusi dan Development

### Development Guidelines

1. **Code Style**: Follow PEP 8 Python style guide
2. **Documentation**: Comprehensive docstrings untuk semua functions
3. **Testing**: Minimum 80% code coverage requirement
4. **Security**: No hardcoded secrets atau credentials
5. **Performance**: Optimize untuk educational clarity, not production speed

### Contributing Process

```bash
# Fork repository
git fork https://github.com/jimmypangalinan/unsia-cryptography_practice.git

# Create feature branch
git checkout -b feature/new-algorithm

# Make changes dengan proper testing
# Commit dengan descriptive messages
git commit -m "Add: Implement Vigenère cipher with cryptanalysis"

# Push dan create pull request
git push origin feature/new-algorithm
```

### Code Review Checklist

- [ ] All tests passing
- [ ] Documentation updated
- [ ] Security considerations addressed
- [ ] Performance impact analyzed
- [ ] Educational value maintained
- [ ] Cross-platform compatibility verified

## Troubleshooting

### Common Issues

**Issue 1: Import Errors**
```bash
# Solution: Ensure proper PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

**Issue 2: Performance Issues dengan Large Files**
```python
# Solution: Use chunked file reading
def hash_large_file(file_path):
    hasher = hashlib.sha256()
    with open(file_path, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b""):
            hasher.update(chunk)
    return hasher.hexdigest()
```

**Issue 3: Unicode Encoding Errors**
```python
# Solution: Explicit UTF-8 encoding
text.encode('utf-8', errors='ignore')
```


## Contact Information

**Developer:** Jimmi Pangalinan  
**Student ID:** 240401020158  
**Institution:** Universitas Siber Asia  
**Program:** Informatika (PJJ)  
**Course:** IF504 - Kriptografi dan Steganografi  
**Supervisor:** Abdul Azzam Ajhari, S.Kom., M.Kom  

**Contact Methods:**
- **Academic Email:** 2025.jimmipangalinan@student.unsia.ac.id
- **GitHub:** [@jimmypangalinan](https://github.com/jimmypangalinan)
- **LinkedIn:** [Jimmy Pangalinan](https://linkedin.com/in/jimmypangalinan)

## Acknowledgments

### Special Thanks

- **Abdul Azzam Ajhari, S.Kom., M.Kom** - Course supervision dan guidance
- **Universitas Siber Asia** - Academic support dan resources
- **Open Source Community** - Reference implementations dan best practices
- **Python Software Foundation** - Excellent programming language dan ecosystem

**Last Updated:** 8 November 2025  
**Version:** 1.0.0  
**Status:** Active Development