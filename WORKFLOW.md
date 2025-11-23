# 🔄 HoloCrypt System Workflow

## Complete Data Flow Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                         SENDER SIDE                                  │
└─────────────────────────────────────────────────────────────────────┘

    📝 Original Message: "Hello World"
              ↓
    ┌─────────────────────────┐
    │   Choose Cipher Type    │
    │  - Caesar (shift: 5)    │
    │  - Vigenere (key: XYZ)  │
    │  - Atbash               │
    │  - Rail Fence (rails:3) │
    │  - Substitution         │
    └─────────────────────────┘
              ↓
    🔀 CIPHER ENCRYPTION
    shuffle_data_by_cipher()
              ↓
    🔒 Encrypted: "Mjqqt Btwqi"
              ↓
    ┌─────────────────────────┐
    │  Generate QR Code       │
    │  with Website Redirect  │
    └─────────────────────────┘
              ↓
    📱 QR Code Generated
    Contains: website_url?data=base64&cipher=caesar&params=base64
              ↓
    ┌─────────────────────────┐
    │   Create PDF with QR    │
    │   + Cipher Info         │
    └─────────────────────────┘
              ↓
    ┌─────────────────────────┐
    │   Send via Resend API   │
    │   API Key: re_gDc5...   │
    └─────────────────────────┘
              ↓
    📧 Email Sent!


┌─────────────────────────────────────────────────────────────────────┐
│                         EMAIL CONTENT                                │
└─────────────────────────────────────────────────────────────────────┘

    ┌───────────────────────────────────┐
    │  📧 Email from HoloCrypt           │
    │                                    │
    │  🔐 Subject: Encrypted Message     │
    │                                    │
    │  ┌──────────────────────┐         │
    │  │  📱 QR Code          │         │
    │  │  [Scan to Decrypt]   │         │
    │  └──────────────────────┘         │
    │                                    │
    │  📜 Puzzle Message:                │
    │  "Mjqqt Btwqi"                     │
    │                                    │
    │  🔑 Cipher: Caesar                 │
    │  📊 Parameters: shift=5            │
    │                                    │
    │  📎 Attachment:                    │
    │  holocrypt_encrypted_message.pdf   │
    └───────────────────────────────────┘


┌─────────────────────────────────────────────────────────────────────┐
│                        RECEIVER SIDE                                 │
└─────────────────────────────────────────────────────────────────────┘

    📧 Receives Email
              ↓
    📱 Scans QR Code
              ↓
    🌐 Redirected to Website
    http://localhost:5000/decrypt?data=...
              ↓
    ┌─────────────────────────┐
    │  Decryption Portal      │
    │  (decrypt.html)         │
    │                         │
    │  Encrypted: "Mjqqt..."  │
    │                         │
    │  Select Cipher: [____]  │
    │  Enter Params:  [____]  │
    │                         │
    │  [🔓 Decrypt]           │
    └─────────────────────────┘
              ↓
    🔍 Validate Cipher
    validate_and_decrypt()
              ↓
         ┌────┴────┐
         │         │
    ✅ CORRECT  ❌ WRONG
         │         │
         ↓         ↓
    decipher   generate_puzzle
         │         │
         ↓         ↓
    "Hello     "Hleol Dlrow"
     World"    (NLTK puzzled)
         │         │
         └────┬────┘
              ↓
    📄 Display Result


┌─────────────────────────────────────────────────────────────────────┐
│                   CIPHER VALIDATION LOGIC                            │
└─────────────────────────────────────────────────────────────────────┘

    User Enters Cipher
         ↓
    Compare with Actual
         ↓
    ┌─────────────────┐
    │ Does it match?  │
    └─────────────────┘
         │
    ┌────┴────┐
    │         │
   YES       NO
    │         │
    ↓         ↓
✅ Decrypt  ❌ Puzzle
    │         │
    ↓         ↓
 SUCCESS   NLTK Puzzle
    │         │
    │         ├─ Easy: Similar words
    │         ├─ Medium: Anagram shuffle
    │         └─ Hard: Random words
    │         │
    └────┬────┘
         ↓
    Show Result


┌─────────────────────────────────────────────────────────────────────┐
│                    SECURITY LAYERS                                   │
└─────────────────────────────────────────────────────────────────────┘

    Original Data
         ↓
    Layer 1: Cipher Encryption (Caesar/Vigenere/etc.)
         ↓
    Layer 2: AES-256 Encryption (optional)
         ↓
    Layer 3: LSB Steganography (in QR image)
         ↓
    Layer 4: Access Code Hashing (SHA-256)
         ↓
    Layer 5: NLTK Puzzling (wrong cipher protection)
         ↓
    Multi-Layer Protected Data


┌─────────────────────────────────────────────────────────────────────┐
│                    SYSTEM COMPONENTS                                 │
└─────────────────────────────────────────────────────────────────────┘

┌──────────────────┐     ┌──────────────────┐     ┌──────────────────┐
│ holocrypt_       │────▶│  web_decrypt.py  │────▶│  templates/      │
│ enhanced.py      │     │  (Flask App)     │     │  - index.html    │
│                  │     │                  │     │  - decrypt.html  │
│ - Ciphers        │     │ Routes:          │     │  - error.html    │
│ - Encryption     │     │ - /              │     │                  │
│ - QR Generation  │     │ - /decrypt GET   │     │ Beautiful UI     │
│ - Email Sending  │     │ - /decrypt POST  │     │ Responsive       │
│ - NLTK Puzzles   │     │ - /api/decrypt   │     │ Interactive      │
└──────────────────┘     └──────────────────┘     └──────────────────┘
         │                        │                        │
         │                        │                        │
         ▼                        ▼                        ▼
┌──────────────────┐     ┌──────────────────┐     ┌──────────────────┐
│  Resend API      │     │  NLTK Words      │     │  User Browser    │
│  Email Service   │     │  Corpus          │     │  QR Scanner      │
└──────────────────┘     └──────────────────┘     └──────────────────┘


┌─────────────────────────────────────────────────────────────────────┐
│                    DATA FLOW SUMMARY                                 │
└─────────────────────────────────────────────────────────────────────┘

1. USER INPUT → "Hello World"
                    ↓
2. CIPHER ENCRYPT → "Mjqqt Btwqi" (Caesar, shift=5)
                    ↓
3. QR GENERATE → Contains URL + encrypted data
                    ↓
4. EMAIL SEND → Via Resend API with QR + PDF
                    ↓
5. RECEIVER SCANS → Redirects to website
                    ↓
6. ENTER CIPHER → User inputs cipher type/params
                    ↓
7. VALIDATE → Check if cipher matches
                    ↓
        ┌───────┴───────┐
        │               │
     MATCH           NO MATCH
        │               │
        ↓               ↓
   DECRYPT         PUZZLEIFY
        │               │
        └───────┬───────┘
                ↓
           SHOW RESULT


┌─────────────────────────────────────────────────────────────────────┐
│                    FILE DEPENDENCIES                                 │
└─────────────────────────────────────────────────────────────────────┘

holocrypt_enhanced.py
    ├── Uses: cryptography, qrcode, PIL, numpy, nltk
    ├── Uses: requests (Resend API)
    ├── Uses: reportlab (PDF generation)
    └── Provides: All encryption/decryption functions

web_decrypt.py
    ├── Uses: Flask
    ├── Imports: holocrypt_enhanced
    └── Serves: HTML templates

templates/
    ├── index.html (Home page)
    ├── decrypt.html (Decryption UI)
    └── error.html (Error handling)

.env
    └── Contains: RESEND_API_KEY, WEBSITE_URL


┌─────────────────────────────────────────────────────────────────────┐
│                    QUICK COMMANDS                                    │
└─────────────────────────────────────────────────────────────────────┘

Setup:
    $ python setup.py

Examples:
    $ python examples.py

Test Email:
    $ python test_email.py

Start Server:
    $ python web_decrypt.py

Install:
    $ pip install -r requirements.txt

NLTK Data:
    $ python -c "import nltk; nltk.download('words')"


┌─────────────────────────────────────────────────────────────────────┐
│                    SUCCESS METRICS                                   │
└─────────────────────────────────────────────────────────────────────┘

✅ Resend API Integration      → DONE
✅ Cipher-Based Shuffling       → DONE (5 types)
✅ QR Code with Redirect        → DONE
✅ NLTK Puzzle Generation       → DONE (3 difficulties)
✅ Web Decryption Interface     → DONE
✅ Email with PDF Attachment    → DONE
✅ Real-time Validation         → DONE
✅ Error Handling               → DONE
✅ Documentation                → DONE (4 docs)
✅ Examples & Tests             → DONE (3 scripts)

STATUS: 🎉 ALL FEATURES IMPLEMENTED! 🎉


┌─────────────────────────────────────────────────────────────────────┐
│                    END-TO-END EXAMPLE                                │
└─────────────────────────────────────────────────────────────────────┘

Sender: Alice
Receiver: Bob
Message: "Meet at the park at 5pm"
Cipher: Vigenere, keyword: "SECRET"

1. Alice runs:
   encode_and_send("Meet at the park at 5pm", "bob@email.com", 
                   "vigenere", {"keyword": "SECRET"}, "Alice")

2. System encrypts:
   "Meet at the park at 5pm" → "Eqgx kx tfq nktw kx 5ne"

3. QR generated with:
   http://localhost:5000/decrypt?data=base64(encrypted)...

4. Bob receives email with QR code

5. Bob scans QR → Opens website

6. Bob enters:
   Cipher: Vigenere
   Keyword: SECRET

7. System validates → ✅ MATCH!

8. Bob sees:
   "Meet at the park at 5pm"

Alternative: If Bob enters wrong keyword:
   System shows: "Etme ta het karp ta 5pm" (puzzled)


════════════════════════════════════════════════════════════════════════

                    🔐 HoloCrypt v1.0 - Complete! 🔐

════════════════════════════════════════════════════════════════════════
