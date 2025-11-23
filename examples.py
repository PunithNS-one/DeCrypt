"""
Example script demonstrating HoloCrypt usage
"""

from holocrypt_enhanced import (
    encode_and_send,
    validate_and_decrypt,
    generate_puzzle_with_nltk,
    shuffle_data_by_cipher,
    decipher_data
)
import json

def example_1_basic_encryption():
    """Example 1: Basic encryption and decryption"""
    print("=" * 60)
    print("Example 1: Basic Encryption and Decryption")
    print("=" * 60)
    
    message = "Hello World! This is a secret message."
    
    # Encrypt with Caesar cipher
    encrypted = shuffle_data_by_cipher(
        data=message,
        cipher_type="caesar",
        cipher_params={"shift": 5}
    )
    
    print(f"Original: {message}")
    print(f"Encrypted: {encrypted}")
    
    # Decrypt
    decrypted = decipher_data(
        encrypted_text=encrypted,
        cipher_type="caesar",
        cipher_params={"shift": 5}
    )
    
    print(f"Decrypted: {decrypted}")
    print()

def example_2_vigenere_cipher():
    """Example 2: Vigenere cipher"""
    print("=" * 60)
    print("Example 2: Vigenere Cipher")
    print("=" * 60)
    
    message = "ATTACK AT DAWN"
    
    encrypted = shuffle_data_by_cipher(
        data=message,
        cipher_type="vigenere",
        cipher_params={"keyword": "SECRET"}
    )
    
    print(f"Original: {message}")
    print(f"Encrypted with keyword 'SECRET': {encrypted}")
    
    decrypted = decipher_data(
        encrypted_text=encrypted,
        cipher_type="vigenere",
        cipher_params={"keyword": "SECRET"}
    )
    
    print(f"Decrypted: {decrypted}")
    print()

def example_3_wrong_cipher_puzzle():
    """Example 3: Wrong cipher generates puzzle"""
    print("=" * 60)
    print("Example 3: Wrong Cipher - Puzzle Generation")
    print("=" * 60)
    
    message = "This is the secret message"
    
    # Encrypt with Caesar
    encrypted = shuffle_data_by_cipher(
        data=message,
        cipher_type="caesar",
        cipher_params={"shift": 3}
    )
    
    print(f"Original: {message}")
    print(f"Encrypted (Caesar, shift=3): {encrypted}")
    print()
    
    # Try correct cipher
    result_correct = validate_and_decrypt(
        encrypted_data=encrypted,
        provided_cipher="caesar",
        provided_params={"shift": 3},
        actual_cipher="caesar",
        actual_params={"shift": 3}
    )
    
    print("Attempting decryption with CORRECT cipher:")
    print(f"Result: {result_correct['message']}")
    print(f"Output: {result_correct['result']}")
    print()
    
    # Try wrong cipher
    result_wrong = validate_and_decrypt(
        encrypted_data=encrypted,
        provided_cipher="caesar",
        provided_params={"shift": 5},  # Wrong shift
        actual_cipher="caesar",
        actual_params={"shift": 3}
    )
    
    print("Attempting decryption with WRONG cipher:")
    print(f"Result: {result_wrong['message']}")
    print(f"Puzzled output: {result_wrong['result']}")
    print()

def example_4_rail_fence():
    """Example 4: Rail Fence cipher"""
    print("=" * 60)
    print("Example 4: Rail Fence Cipher")
    print("=" * 60)
    
    message = "WEAREDISCOVEREDFLEEATONCE"
    
    encrypted = shuffle_data_by_cipher(
        data=message,
        cipher_type="rail_fence",
        cipher_params={"rails": 3}
    )
    
    print(f"Original: {message}")
    print(f"Encrypted (3 rails): {encrypted}")
    
    decrypted = decipher_data(
        encrypted_text=encrypted,
        cipher_type="rail_fence",
        cipher_params={"rails": 3}
    )
    
    print(f"Decrypted: {decrypted}")
    print()

def example_5_atbash():
    """Example 5: Atbash cipher"""
    print("=" * 60)
    print("Example 5: Atbash Cipher")
    print("=" * 60)
    
    message = "HELLO WORLD"
    
    encrypted = shuffle_data_by_cipher(
        data=message,
        cipher_type="atbash",
        cipher_params={}
    )
    
    print(f"Original: {message}")
    print(f"Encrypted: {encrypted}")
    
    # Atbash is its own inverse
    decrypted = decipher_data(
        encrypted_text=encrypted,
        cipher_type="atbash",
        cipher_params={}
    )
    
    print(f"Decrypted: {decrypted}")
    print()

def example_6_send_email():
    """Example 6: Send encrypted email (requires .env configuration)"""
    print("=" * 60)
    print("Example 6: Send Encrypted Email")
    print("=" * 60)
    
    print("NOTE: This requires proper .env configuration with Resend API key")
    print()
    
    # Uncomment and modify these lines to actually send an email
    """
    result = encode_and_send(
        original_message="This is a confidential message!",
        receiver_email="your-email@example.com",
        cipher_type="caesar",
        cipher_params={"shift": 7},
        sender_name="Your Name",
        website_url="http://localhost:5000/decrypt"
    )
    
    print(json.dumps(result, indent=2))
    """
    
    print("Example code (commented out):")
    print("""
    result = encode_and_send(
        original_message="This is a confidential message!",
        receiver_email="your-email@example.com",
        cipher_type="caesar",
        cipher_params={"shift": 7},
        sender_name="Your Name",
        website_url="http://localhost:5000/decrypt"
    )
    """)
    print()

def example_7_puzzle_generation():
    """Example 7: NLTK puzzle generation"""
    print("=" * 60)
    print("Example 7: NLTK Puzzle Generation")
    print("=" * 60)
    
    message = "The quick brown fox jumps over the lazy dog"
    
    print(f"Original: {message}")
    print()
    
    # Generate puzzles with different difficulty levels
    for difficulty in ["easy", "medium", "hard"]:
        puzzled = generate_puzzle_with_nltk(message, difficulty=difficulty)
        print(f"Puzzled ({difficulty}): {puzzled}")
    
    print()

def main():
    """Run all examples"""
    print("\n")
    print("🔐" * 30)
    print(" " * 20 + "HoloCrypt Examples")
    print("🔐" * 30)
    print("\n")
    
    try:
        example_1_basic_encryption()
        example_2_vigenere_cipher()
        example_3_wrong_cipher_puzzle()
        example_4_rail_fence()
        example_5_atbash()
        example_7_puzzle_generation()
        example_6_send_email()
        
        print("=" * 60)
        print("All examples completed!")
        print("=" * 60)
        print()
        print("To send actual emails, configure .env and uncomment example_6_send_email()")
        print("To test the web interface, run: python web_decrypt.py")
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("Make sure all dependencies are installed: pip install -r requirements.txt")
        print("And NLTK data is downloaded: python -c \"import nltk; nltk.download('words')\"")

if __name__ == "__main__":
    main()
