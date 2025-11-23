"""
Test script for sending encrypted emails with HoloCrypt
"""

import os
from dotenv import load_dotenv
from holocrypt_enhanced import encode_and_send
import json

# Load environment variables
load_dotenv()

def test_email_send():
    """
    Test sending an encrypted email via Resend API
    """
    print("🔐 HoloCrypt Email Test")
    print("=" * 60)
    print()
    
    # Get configuration
    api_key = os.getenv('RESEND_API_KEY')
    website_url = os.getenv('WEBSITE_URL', 'http://localhost:5000/decrypt')
    
    print("Configuration:")
    print(f"✓ Resend API Key: {api_key[:20]}..." if api_key else "✗ No API key found")
    print(f"✓ Website URL: {website_url}")
    print()
    
    if not api_key:
        print("❌ Error: RESEND_API_KEY not found in .env file")
        print("Please add your Resend API key to the .env file")
        return
    
    # Get user input
    print("Enter the following details to send a test email:")
    print()
    
    receiver_email = input("Receiver's email address: ").strip()
    if not receiver_email:
        print("❌ Email address is required")
        return
    
    message = input("Your secret message: ").strip()
    if not message:
        message = "This is a test message from HoloCrypt!"
    
    print()
    print("Choose a cipher type:")
    print("1. Caesar Cipher")
    print("2. Vigenere Cipher")
    print("3. Atbash Cipher")
    print("4. Rail Fence Cipher")
    
    choice = input("Enter choice (1-4): ").strip()
    
    if choice == "1":
        cipher_type = "caesar"
        shift = input("Enter shift value (1-25, default: 5): ").strip()
        shift = int(shift) if shift else 5
        cipher_params = {"shift": shift}
    elif choice == "2":
        cipher_type = "vigenere"
        keyword = input("Enter keyword (default: SECRET): ").strip()
        keyword = keyword if keyword else "SECRET"
        cipher_params = {"keyword": keyword.upper()}
    elif choice == "3":
        cipher_type = "atbash"
        cipher_params = {}
    elif choice == "4":
        cipher_type = "rail_fence"
        rails = input("Enter number of rails (2-10, default: 3): ").strip()
        rails = int(rails) if rails else 3
        cipher_params = {"rails": rails}
    else:
        print("Invalid choice, using Caesar cipher with shift 5")
        cipher_type = "caesar"
        cipher_params = {"shift": 5}
    
    sender_name = input("Your name (default: HoloCrypt User): ").strip()
    sender_name = sender_name if sender_name else "HoloCrypt User"
    
    print()
    print("=" * 60)
    print("Sending encrypted email...")
    print("=" * 60)
    print()
    
    # Send the email
    try:
        result = encode_and_send(
            original_message=message,
            receiver_email=receiver_email,
            cipher_type=cipher_type,
            cipher_params=cipher_params,
            sender_name=sender_name,
            website_url=website_url
        )
        
        print("Result:")
        print(json.dumps(result, indent=2))
        print()
        
        if result.get('success'):
            print("✅ Email sent successfully!")
            print()
            print("Next steps:")
            print(f"1. Check the inbox of {receiver_email}")
            print("2. The receiver should scan the QR code")
            print("3. They'll be redirected to: " + website_url)
            print(f"4. Enter cipher type: {cipher_type}")
            print(f"5. Enter parameters: {cipher_params}")
            print("6. ✅ Correct cipher = Decrypted message")
            print("7. ❌ Wrong cipher = Puzzled text")
        else:
            print("❌ Failed to send email")
            print(f"Error: {result.get('message')}")
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        print()
        print("Troubleshooting:")
        print("1. Check your .env file has the correct RESEND_API_KEY")
        print("2. Ensure all dependencies are installed: pip install -r requirements.txt")
        print("3. Make sure the Flask server is running: python web_decrypt.py")

if __name__ == "__main__":
    test_email_send()
