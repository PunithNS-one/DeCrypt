# HoloCrypt v2.0 - Advanced Multi-Layer Encryption System

![HoloCrypt Logo](https://img.shields.io/badge/HoloCrypt-Secure%20Encryption-blue?style=for-the-badge&logo=lock)
![Version](https://img.shields.io/badge/version-2.0-green?style=for-the-badge)
![Status](https://img.shields.io/badge/status-Production%20Ready-success?style=for-the-badge)

## 🔐 Overview

HoloCrypt is a sophisticated encryption system that combines multiple security layers with a unique two-channel delivery system:

- **Cipher-based encryption** (Caesar, Vigenere, Atbash, Rail Fence, Substitution)
- **AES-256 encryption** for data protection
- **Password-protected PDFs** with AES-256 encryption (NEW v2.0)
- **Two-channel delivery**: Email (PDF only) + SMS (password) (NEW v2.0)
- **LSB Steganography** to hide data in QR codes
- **IPFS storage** for decentralized file hosting
- **NLTK-based puzzle generation** for wrong cipher attempts
- **Live interactive QR codes** with deployment-ready URLs (NEW v2.0)
- **Email delivery via Resend API** with minimal, secure messaging
- **Streamlit web interface** for encryption and decryption

## ✨ Features

### 🔒 Multi-Layer Security
- Data is shuffled/encrypted based on the chosen cipher type
- Multiple cipher algorithms support (Caesar, Vigenere, Atbash, Rail Fence, Substitution)
- AES-256 encryption for additional security layer
- **NEW**: PDF password protection with AES-256
- **NEW**: Two-channel delivery (Email + SMS)
- LSB steganography to hide encrypted data in QR code images
- Riddled cipher clues (not direct parameters)

### 📧 Secure Email System (v2.0)
- **Minimal email content**: No sensitive data in email body
- **PDF-only attachment**: All details secured in password-protected PDF
- Uses **Resend API** for reliable delivery
- Email shows only: "You have received a secure encrypted message. Please open the attached PDF for details."
- Professional and secure communication

### 📱 SMS Password Delivery (v2.0)
- Optional SMS/text message for PDF password
- Separate channel for password delivery
- Custom password hint messages
- Two-factor security approach
- **Note**: Currently simulated (Twilio/AWS SNS integration ready)

### 🌐 Deployment-Ready QR Codes (v2.0)
- Live, interactive QR codes
- Support for both localhost and production URLs
- Environment-based URL configuration
- Seamless deployment to Streamlit Cloud, Heroku, AWS, etc.
- Contains encrypted data in URL parameters

### 🧩 Smart Puzzle System
- **Correct cipher**: Message is decrypted successfully
- **Wrong cipher**: User receives a puzzled version generated using NLTK
- Prevents brute force attacks through intelligent obfuscation
- Cipher clues are riddled, not plaintext

### 🎨 Beautiful Web Interface
- Streamlit-based responsive UI
- Encrypt & Send page with PDF password options
- Decrypt page with manual entry and URL support
- Real-time encryption preview
- Status messages and validations
- About page with cipher documentation

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone or Download

```bash
# If you have this as a git repository
git clone <repository-url>
cd "reetu athige"

# Or simply navigate to the folder
cd "/Users/punithns/Desktop/reetu athige"
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Download NLTK Data

```bash
python -c "import nltk; nltk.download('words')"
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` with your actual values:

```env
# Resend API Configuration (REQUIRED)
RESEND_API_KEY=re_gDc5Qt7T_8XAdPpZx2dRajsS9CHMJhXiP

# Pinata IPFS Configuration (Optional)
PINATA_JWT=your_pinata_jwt_token_here

# Supabase Configuration (Optional)
SUPABASE_URL=your_supabase_url_here
SUPABASE_KEY=your_supabase_key_here

# Website Configuration
WEBSITE_URL=http://localhost:5000/decrypt
```

## 📖 Usage

### Starting the Web Server

```bash
python web_decrypt.py
```

The server will start at `http://localhost:5000`

### Encoding and Sending a Message

```python
from holocrypt_enhanced import encode_and_send

# Example: Send encrypted message
result = encode_and_send(
    original_message="Hello, this is a secret message!",
    receiver_email="receiver@example.com",
    cipher_type="caesar",
    cipher_params={"shift": 5},
    sender_name="Alice",
    website_url="http://localhost:5000/decrypt"
)

print(result)
```

### Supported Cipher Types

#### 1. Caesar Cipher
```python
cipher_params = {"shift": 3}  # Shift value: 1-25
```

#### 2. Vigenere Cipher
```python
cipher_params = {"keyword": "SECRET"}  # Any keyword
```

#### 3. Atbash Cipher
```python
cipher_params = {}  # No parameters needed
```

#### 4. Rail Fence Cipher
```python
cipher_params = {"rails": 3}  # Number of rails: 2-10
```

#### 5. Substitution Cipher
```python
cipher_params = {"substitution_key": "QWERTYUIOPASDFGHJKLZXCVBNM"}  # 26 unique chars
```

## 🔄 Workflow

### Sender Side:
1. **Input message** and choose cipher type
2. **Data is encrypted** using the selected cipher
3. **QR code is generated** with redirect URL containing encrypted data
4. **Email is sent** via Resend API with:
   - Professional HTML email
   - PDF attachment with QR code
   - Cipher information
   - Inline QR code image

### Receiver Side:
1. **Receive email** with QR code
2. **Scan QR code** (redirects to decryption portal)
3. **Enter cipher type** and parameters
4. **Two possible outcomes:**
   - ✅ **Correct cipher**: Message is decrypted
   - ❌ **Wrong cipher**: Puzzled text is shown (NLTK-based)

## 🎨 Web Interface

### Home Page (`/`)
- Welcome page with feature overview
- Information about HoloCrypt system
- Beautiful gradient design

### Decrypt Page (`/decrypt`)
- Displays encrypted message
- Cipher selection dropdown
- Dynamic parameter fields
- Real-time decryption
- Success/error feedback

### Error Page (`/error`)
- User-friendly error messages
- Navigation back to home

## 🔧 API Endpoints

### `GET /decrypt`
Handles QR code redirects with encrypted data

**Query Parameters:**
- `data`: Base64-encoded encrypted text
- `cipher`: Cipher type used
- `params`: Base64-encoded JSON of cipher parameters

### `POST /decrypt`
Validates cipher and returns decrypted or puzzled text

**Request Body:**
```json
{
  "encrypted_data": "encrypted text",
  "provided_cipher": "caesar",
  "provided_params": {"shift": 3},
  "actual_cipher": "caesar",
  "actual_params": {"shift": 3}
}
```

**Response:**
```json
{
  "correct": true,
  "result": "decrypted message",
  "message": "✅ Correct cipher! Message decrypted successfully."
}
```

### `POST /api/decrypt`
Programmatic API for decryption validation

## 🔐 Security Features

### Multi-Layer Protection
1. **Cipher encryption** - First layer of obfuscation
2. **AES-256 encryption** - Industry-standard encryption
3. **LSB Steganography** - Hidden data in QR images
4. **Access code hashing** - SHA-256 hash verification

### NLTK Puzzle Generation
Wrong cipher attempts trigger intelligent puzzling:
- **Easy**: Similar word substitution
- **Medium**: Anagram-style shuffling
- **Hard**: Complete word randomization

### Resend API Integration
- Reliable email delivery
- Professional templates
- Attachment support
- Inline images

## 📁 Project Structure

```
reetu athige/
├── holocrypt_enhanced.py      # Main encryption/decryption logic
├── web_decrypt.py              # Flask web application
├── templates/
│   ├── index.html              # Home page
│   ├── decrypt.html            # Decryption interface
│   └── error.html              # Error page
├── requirements.txt            # Python dependencies
├── .env.example                # Environment template
├── .env                        # Your configuration (create this)
└── README.md                   # This file
```

## 🧪 Testing

### Test Encryption
```python
from holocrypt_enhanced import shuffle_data_by_cipher

encrypted = shuffle_data_by_cipher(
    data="Test message",
    cipher_type="caesar",
    cipher_params={"shift": 3}
)
print(encrypted)  # Output: Whvw phvvdjh
```

### Test Decryption
```python
from holocrypt_enhanced import decipher_data

decrypted = decipher_data(
    encrypted_text="Whvw phvvdjh",
    cipher_type="caesar",
    cipher_params={"shift": 3}
)
print(decrypted)  # Output: Test message
```

### Test Puzzle Generation
```python
from holocrypt_enhanced import generate_puzzle_with_nltk

puzzled = generate_puzzle_with_nltk(
    original_text="Secret message",
    difficulty="medium"
)
print(puzzled)  # Output: Randomized/puzzled text
```

## 🌟 Advanced Features

### IPFS Integration
Upload encrypted images to IPFS for decentralized storage:

```python
from holocrypt_enhanced import upload_to_ipfs

cid = upload_to_ipfs(qr_image, filename="secure_qr.png")
print(f"IPFS CID: {cid}")
```

### Credit System
Track user operations with Supabase:

```python
from holocrypt_enhanced import CreditSystem

credit_system = CreditSystem()
balance = credit_system.get_credits("user123")
credit_system.deduct_credits("user123", 1)
```

## 🐛 Troubleshooting

### Common Issues

**1. NLTK words corpus not found**
```bash
python -c "import nltk; nltk.download('words')"
```

**2. Resend API authentication failed**
- Check your API key in `.env`
- Verify the sender email domain is verified in Resend

**3. Flask module not found**
```bash
pip install Flask
```

**4. QR code scanning doesn't work**
- Ensure `WEBSITE_URL` in `.env` is accessible
- Use HTTPS for production deployments

## 🚀 Deployment

### Production Deployment

1. **Update `.env` with production values**
```env
WEBSITE_URL=https://yourdomain.com/decrypt
```

2. **Deploy Flask app** (using Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 web_decrypt:app
```

3. **Set up HTTPS** (recommended: Let's Encrypt)

4. **Configure Resend** with your verified domain

## 📝 License

This project is for educational purposes. Ensure compliance with encryption laws in your jurisdiction.

## 🤝 Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📧 Support

For issues or questions:
- Open an issue on GitHub
- Contact: your-email@example.com

## 🎉 Acknowledgments

- **Cryptography**: Using industry-standard Fernet encryption
- **NLTK**: Natural Language Toolkit for puzzle generation
- **Resend**: Modern email API for reliable delivery
- **ReportLab**: PDF generation library
- **Pinata**: IPFS pinning service

---

**Made with ❤️ by HoloCrypt Team**

*Secure communication for everyone*
