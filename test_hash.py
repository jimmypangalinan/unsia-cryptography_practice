def test_hash_functions():
    """
    Test suite untuk hash functions
    """
    test_cases = [
        ("hello", {
            'md5': '5d41402abc4b2a76b9719d911017c592',
            'sha256': '2cf24dba4f21d4288094c63d2d0726fb1ae07f73f8c0fd3b267d3b5738442c67'
        }),
        ("", {
            'md5': 'd41d8cd98f00b204e9800998ecf8427e',
            'sha256': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
        })
    ]
    
    print("=== TESTING HASH FUNCTIONS ===\n")
    
    for text, expected in test_cases:
        print(f"Testing: '{text}'")
        
        md5_result = generate_md5(text)
        sha256_result = generate_sha256(text)
        
        md5_pass = md5_result == expected['md5']
        sha256_pass = sha256_result == expected['sha256']
        
        print(f"MD5 Expected: {expected['md5']}")
        print(f"MD5 Got:      {md5_result}")
        print(f"MD5 Test:     {'PASS' if md5_pass else 'FAIL'}")
        
        print(f"SHA256 Expected: {expected['sha256']}")
        print(f"SHA256 Got:      {sha256_result}")
        print(f"SHA256 Test:     {'PASS' if sha256_pass else 'FAIL'}")
        print("-" * 60)

test_hash_functions()