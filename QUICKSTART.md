# 🚀 Quick Start Guide - HoloCrypt

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Download NLTK Data

```bash
python -c "import nltk; nltk.download('words')"
```

## Step 3: Run Examples

```bash
python examples.py
```

This will demonstrate:
- ✅ Caesar cipher encryption/decryption
- ✅ Vigenere cipher
- ✅ Rail Fence cipher
- ✅ Atbash cipher
- ✅ Wrong cipher puzzle generation
- ✅ NLTK puzzle with different difficulties

## Step 4: Start the Web Server

```bash
python web_decrypt.py
```

Open your browser to: `http://localhost:5000`

## Step 5: Send Your First Encrypted Email

### Option A: Using Python Script

Create a file `send_message.py`:

```python
from holocrypt_enhanced import encode_and_send

result = encode_and_send(
    original_message="Hello! This is my secret message.",
    receiver_email="receiver@example.com",  # Change this
    cipher_type="caesar",
    cipher_params={"shift": 5},
    sender_name="Your Name",  # Change this
    website_url="http://localhost:5000/decrypt"
)

print(result)
```

Run it:
```bash
python send_message.py
```

### Option B: Using Python Interactive Shell

```bash
python
```

```python
from holocrypt_enhanced import encode_and_send

encode_and_send(
    "Your secret message here",
    "receiver@example.com",
    "vigenere",
    {"keyword": "SECRET"},
    "Your Name"
)
```

## Step 6: Receive and Decrypt

The receiver will:
1. 📧 Get an email with a QR code
2. 📱 Scan the QR code
3. 🌐 Land on your decryption portal
4. 🔑 Enter the cipher details
5. ✅ See the decrypted message (or puzzle if wrong cipher)

## Available Cipher Types

### 1. Caesar Cipher
```python
cipher_type = "caesar"
cipher_params = {"shift": 5}  # Any number 1-25
```

### 2. Vigenere Cipher
```python
cipher_type = "vigenere"
cipher_params = {"keyword": "SECRET"}  # Any word
```

### 3. Atbash Cipher
```python
cipher_type = "atbash"
cipher_params = {}  # No parameters
```

### 4. Rail Fence Cipher
```python
cipher_type = "rail_fence"
cipher_params = {"rails": 3}  # Any number 2-10
```

### 5. Substitution Cipher
```python
cipher_type = "substitution"
cipher_params = {"substitution_key": "QWERTYUIOPASDFGHJKLZXCVBNM"}
```

## Testing Wrong Cipher (Puzzle Feature)

1. Send a message with Caesar cipher (shift=5)
2. Receiver enters Caesar cipher with shift=3 (wrong)
3. System shows puzzled text using NLTK
4. Receiver must try again with correct cipher

## Production Deployment

For production use:

1. Update `.env`:
```env
WEBSITE_URL=https://yourdomain.com/decrypt
```

2. Deploy with Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 web_decrypt:app
```

3. Set up HTTPS (recommended)

4. Configure Resend with your verified domain

## Troubleshooting

### Issue: "NLTK words not found"
```bash
python -c "import nltk; nltk.download('words')"
```

### Issue: "Module not found"
```bash
pip install -r requirements.txt
```

### Issue: "Resend authentication failed"
- Check your API key in `.env`
- Verify it matches: `re_gDc5Qt7T_8XAdPpZx2dRajsS9CHMJhXiP`

### Issue: "QR code doesn't redirect"
- Make sure the web server is running
- Check `WEBSITE_URL` in `.env`

## Next Steps

- 📖 Read the full [README.md](README.md)
- 🔧 Customize the HTML templates
- 🎨 Modify email templates
- 🔐 Add more cipher types
- 🌐 Deploy to production

## Support

If you encounter issues:
1. Check the error messages
2. Review the README.md
3. Run examples.py to test functionality
4. Ensure all dependencies are installed

---

**Happy Encrypting! 🔐**
