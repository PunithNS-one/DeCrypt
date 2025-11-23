# 📨 HoloCrypt - Receiver Workflow Guide

## 🎯 What You'll Receive

When someone sends you a secure message through HoloCrypt, you will receive:

### 1. 📧 Email with PDF Attachment
- **Subject**: "HoloCrypt: You've Received an Encrypted Message"
- **Body**: Minimal text saying "You have received a secure encrypted message. Please open the attached PDF for details."
- **Attachment**: `holocrypt_encrypted_message.pdf` (Password-protected)

### 2. 📱 Text Message (SMS) with Password
- **Content**: Password hint or the actual PDF password
- **Example**: "Your secure PDF password is: SecretPass123. Use it to unlock the encrypted message."

---

## 🔓 Step-by-Step Decryption Process

### Step 1: Receive Text Message
1. Check your phone for a text message from the sender
2. Note down the PDF password mentioned in the SMS
3. **Important**: Keep this password safe!

### Step 2: Open Email
1. Check your email inbox
2. Find the email with subject "HoloCrypt: You've Received an Encrypted Message"
3. Download the PDF attachment: `holocrypt_encrypted_message.pdf`

### Step 3: Open Password-Protected PDF
1. Open the downloaded PDF with any PDF reader
2. You will be prompted for a password
3. Enter the password you received via SMS
4. PDF will unlock and display:
   - QR Code (scannable)
   - Encrypted cipher text
   - Cipher clues (riddled hints about the cipher type and parameters)
   - Instructions

### Step 4: Decode the Cipher Clues
The PDF contains cipher clues like:
- "Cipher Type: CAESAR | The magic number is: 7"
- "Cipher Type: VIGENERE | The secret word is: DRAGON"

**Decode these clues to find:**
- Cipher type (Caesar, Vigenere, Atbash, Rail Fence, Substitution)
- Cipher parameters (shift, keyword, rails, etc.)

### Step 5: Scan QR Code
1. Use your phone's camera or QR scanner app
2. Scan the QR code shown in the PDF
3. You'll be redirected to the HoloCrypt decryption website

### Step 6: Decrypt on Website
1. The website will open with the encrypted data pre-filled
2. Enter the cipher type you decoded from the clues
3. Enter the cipher parameters you decoded
4. Click "Decrypt"

### Step 7: View Decrypted Message
- ✅ **If Correct**: You'll see the original decrypted message!
- ❌ **If Wrong**: You'll see a puzzled version with random words (NLTK puzzle)
- Try again with the correct cipher parameters if you get a puzzle

---

## 📱 QR Code Features

The QR code is **live and interactive**:
- Works on any device with internet access
- Redirects to the web decryption portal
- Contains encrypted data embedded in the URL
- No need to manually type the encrypted text

### How It Works:
1. QR code encodes a URL like: `https://yourapp.streamlit.app?data=...&cipher=...&params=...`
2. When scanned, it opens the decryption page with data pre-filled
3. You just need to solve the cipher clues and enter the parameters

---

## 🧩 Cipher Clue Examples

### Caesar Cipher
**Clue**: "Cipher Type: CAESAR | The magic number is: 7"
- **Type**: Caesar
- **Parameter**: Shift = 7

### Vigenere Cipher
**Clue**: "Cipher Type: VIGENERE | The secret word is: DRAGON"
- **Type**: Vigenere
- **Parameter**: Keyword = DRAGON

### Atbash Cipher
**Clue**: "Cipher Type: ATBASH | Mirror, mirror on the wall"
- **Type**: Atbash
- **Parameters**: None (automatic)

### Rail Fence Cipher
**Clue**: "Cipher Type: RAIL_FENCE | Ride the 4 rails"
- **Type**: Rail Fence
- **Parameter**: Rails = 4

### Substitution Cipher
**Clue**: "Cipher Type: SUBSTITUTION | The key is: QWERTYUIOPASDFGHJKLZXCVBNM"
- **Type**: Substitution
- **Parameter**: Substitution Key = QWERTYUIOPASDFGHJKLZXCVBNM

---

## 🛠️ Troubleshooting

### Can't Open PDF
**Problem**: PDF asks for password but won't open
**Solution**: 
- Make sure you're using the exact password from SMS
- Check for extra spaces or typos
- Try a different PDF reader (Adobe Acrobat, Preview, etc.)

### QR Code Doesn't Scan
**Problem**: QR code won't scan with phone
**Solution**:
- Ensure good lighting
- Hold phone steady
- Try a dedicated QR scanner app
- Alternatively, manually visit the website URL

### Wrong Cipher Gives Puzzle
**Problem**: Getting puzzled text instead of message
**Solution**:
- Re-read the cipher clues carefully
- Check if you decoded the clue correctly
- Verify cipher type matches the clue
- Double-check all parameters
- Try different combinations

### SMS Not Received
**Problem**: Didn't receive password SMS
**Solution**:
- Check spam/junk folder
- Contact the sender for password
- Wait a few minutes (SMS may be delayed)

### Website Not Loading
**Problem**: QR code redirects but site doesn't load
**Solution**:
- Check your internet connection
- Try opening in different browser
- Manually type the URL from QR code
- Contact sender for website URL

---

## 🔐 Security Tips

1. **Keep Password Secure**: Don't share the PDF password
2. **Delete After Reading**: Delete SMS with password after use
3. **Verify Sender**: Make sure the email is from a trusted sender
4. **Don't Forward**: Don't forward the PDF without permission
5. **Use Secure Connection**: Use HTTPS when accessing website

---

## 📊 Complete Example Workflow

**Scenario**: Alice sends a secret message to Bob

### Bob's Experience:

1. **📱 SMS Received** (10:00 AM)
   ```
   From: Alice
   Your secure PDF password is: SecretPass123
   ```

2. **📧 Email Received** (10:01 AM)
   ```
   Subject: HoloCrypt: You've Received an Encrypted Message
   Attachment: holocrypt_encrypted_message.pdf
   ```

3. **🔓 Opens PDF** (10:02 AM)
   - Enters password: `SecretPass123`
   - PDF unlocks successfully

4. **📖 Reads PDF Content** (10:03 AM)
   ```
   Cipher Clue: Cipher Type: CAESAR | The magic number is: 7
   Encrypted Text: Avw zljyla tllapun ha tpkupnoa! 🕛
   ```

5. **🧩 Decodes Clue** (10:04 AM)
   - Cipher: Caesar
   - Shift: 7

6. **📱 Scans QR Code** (10:05 AM)
   - Opens HoloCrypt website
   - Data pre-filled from QR code

7. **🔓 Enters Cipher Info** (10:06 AM)
   - Cipher Type: Caesar
   - Shift: 7
   - Clicks "Decrypt"

8. **✅ Success!** (10:07 AM)
   ```
   Decrypted Message:
   "Top secret meeting at midnight! 🕛"
   ```

---

## 💡 Pro Tips

1. **Save the PDF**: Keep it for reference if you need to decrypt again
2. **Take Screenshot**: Screenshot the decrypted message before closing
3. **Respond Securely**: Reply using HoloCrypt for continued secure communication
4. **Practice First**: Ask sender for a test message to familiarize yourself

---

## 🆘 Need Help?

If you encounter issues:
1. Contact the sender
2. Check the DEPLOYMENT_GUIDE.md for technical details
3. Verify you have the correct password
4. Try the manual decryption method on the website

---

**Happy Decrypting! 🔓**
