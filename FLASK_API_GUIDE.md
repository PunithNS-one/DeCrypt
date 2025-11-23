# 🔐 HoloCrypt Flask API

## ✅ SUCCESSFULLY DEPLOYED!

Your Flask API is now running alongside the Streamlit app:
- **Streamlit UI:** http://localhost:8502
- **Flask API:** http://localhost:5001
- **API Docs:** http://localhost:5001/api/docs

---

## 🚀 Quick Start

### Start the Flask API

```bash
# Option 1: Using the script
./run_flask.sh

# Option 2: Direct command
python3 app.py

# Option 3: With Gunicorn (production)
gunicorn -w 4 -b 0.0.0.0:5001 app:app
```

### Test the API

```bash
# Health check
curl http://localhost:5001/api/v1/health

# Encrypt a message
curl -X POST http://localhost:5001/api/v1/encrypt \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello World", "cipher_type": "caesar", "cipher_params": {"shift": 5}}'

# Decrypt a message
curl -X POST http://localhost:5001/api/v1/decrypt \
  -H "Content-Type: application/json" \
  -d '{"encrypted_text": "Mjqqt Btwqi", "cipher_type": "caesar", "cipher_params": {"shift": 5}}'
```

---

## 📚 API Endpoints

### 1. Health Check
```
GET /api/v1/health
```

**Response:**
```json
{
  "status": "healthy",
  "service": "HoloCrypt API",
  "version": "1.0.0"
}
```

### 2. Encrypt Message
```
POST /api/v1/encrypt
```

**Request:**
```json
{
  "message": "Your secret message",
  "cipher_type": "caesar",
  "cipher_params": {"shift": 5}
}
```

**Response:**
```json
{
  "success": true,
  "encrypted_text": "Mjqqt Btwqi",
  "cipher_type": "caesar",
  "cipher_params": {"shift": 5},
  "original_length": 11,
  "encrypted_length": 11
}
```

### 3. Decrypt Message
```
POST /api/v1/decrypt
```

**Request:**
```json
{
  "encrypted_text": "Mjqqt Btwqi",
  "cipher_type": "caesar",
  "cipher_params": {"shift": 5}
}
```

**Response:**
```json
{
  "success": true,
  "decrypted_text": "Hello World",
  "cipher_type": "caesar",
  "cipher_params": {"shift": 5}
}
```

### 4. Send Encrypted Email
```
POST /api/v1/send-encrypted-email
```

**Request:**
```json
{
  "message": "Your secret message",
  "receiver_email": "punithns26@gmail.com",
  "sender_name": "Alice",
  "cipher_type": "caesar",
  "cipher_params": {"shift": 5},
  "pdf_password": "secret123",
  "receiver_phone": "+1234567890",
  "password_hint": "Your PDF password is: secret123"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Email sent successfully",
  "encrypted_text": "...",
  "email_status": {...},
  "sms_status": {...}
}
```

### 5. Generate QR Code
```
POST /api/v1/generate-qr
```

**Request:**
```json
{
  "encrypted_text": "Mjqqt Btwqi",
  "cipher_type": "caesar",
  "cipher_params": {"shift": 5}
}
```

**Response:** PNG image

### 6. List Ciphers
```
GET /api/v1/ciphers
```

**Response:**
```json
{
  "success": true,
  "ciphers": [...],
  "total": 5
}
```

---

## 🔤 Cipher Types

| Cipher Type | Parameters | Example |
|------------|------------|---------|
| **caesar** | `shift` (1-25) | HELLO → MJQQT (shift=5) |
| **vigenere** | `keyword` (string) | HELLO → ZINCS (key=SECRET) |
| **atbash** | None | HELLO → SVOOL |
| **rail_fence** | `rails` (2-10) | HELLO → HOELL (rails=3) |
| **substitution** | `substitution_key` (26 chars) | Custom mapping |

---

## 🧪 Testing

### Using cURL

```bash
# Encrypt
curl -X POST http://localhost:5001/api/v1/encrypt \
  -H "Content-Type: application/json" \
  -d '{"message": "Secret message", "cipher_type": "caesar", "cipher_params": {"shift": 5}}'

# Decrypt
curl -X POST http://localhost:5001/api/v1/decrypt \
  -H "Content-Type: application/json" \
  -d '{"encrypted_text": "Xjhwjy rjxxflj", "cipher_type": "caesar", "cipher_params": {"shift": 5}}'
```

### Using Python

```python
import requests

# Encrypt
response = requests.post('http://localhost:5001/api/v1/encrypt', json={
    'message': 'Hello World',
    'cipher_type': 'caesar',
    'cipher_params': {'shift': 5}
})
print(response.json())

# Decrypt
encrypted = response.json()['encrypted_text']
response = requests.post('http://localhost:5001/api/v1/decrypt', json={
    'encrypted_text': encrypted,
    'cipher_type': 'caesar',
    'cipher_params': {'shift': 5}
})
print(response.json())
```

### Using Test Script

```bash
python3 test_api.py
```

### Using Postman

Import the collection:
```
HoloCrypt_API.postman_collection.json
```

---

## 🔗 Integration Examples

### JavaScript/Node.js

```javascript
const axios = require('axios');

async function encryptMessage(message) {
  const response = await axios.post('http://localhost:5001/api/v1/encrypt', {
    message: message,
    cipher_type: 'caesar',
    cipher_params: { shift: 5 }
  });
  return response.data;
}

async function decryptMessage(encrypted) {
  const response = await axios.post('http://localhost:5001/api/v1/decrypt', {
    encrypted_text: encrypted,
    cipher_type: 'caesar',
    cipher_params: { shift: 5 }
  });
  return response.data;
}
```

### PHP

```php
<?php
$data = array(
    'message' => 'Hello World',
    'cipher_type' => 'caesar',
    'cipher_params' => array('shift' => 5)
);

$options = array(
    'http' => array(
        'method' => 'POST',
        'header' => 'Content-Type: application/json',
        'content' => json_encode($data)
    )
);

$context = stream_context_create($options);
$result = file_get_contents('http://localhost:5001/api/v1/encrypt', false, $context);
$response = json_decode($result);
?>
```

### Ruby

```ruby
require 'net/http'
require 'json'

uri = URI('http://localhost:5001/api/v1/encrypt')
data = {
  message: 'Hello World',
  cipher_type: 'caesar',
  cipher_params: { shift: 5 }
}

response = Net::HTTP.post(uri, data.to_json, 'Content-Type' => 'application/json')
result = JSON.parse(response.body)
```

---

## 🌐 Production Deployment

### Using Gunicorn

```bash
# Install gunicorn
pip install gunicorn

# Run with 4 workers
gunicorn -w 4 -b 0.0.0.0:5001 app:app

# With logs
gunicorn -w 4 -b 0.0.0.0:5001 --access-logfile - --error-logfile - app:app
```

### Using Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5001

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5001", "app:app"]
```

```bash
# Build
docker build -t holocrypt-api .

# Run
docker run -p 5001:5001 --env-file .env holocrypt-api
```

### Environment Variables

```bash
# .env file
PORT=5001
FLASK_DEBUG=False
RESEND_API_KEY=your_key
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
TWILIO_PHONE_NUMBER=+1234567890
DEPLOYMENT_URL=https://your-domain.com
```

---

## 📊 API Response Codes

| Code | Description |
|------|-------------|
| **200** | Success |
| **400** | Bad Request - Invalid parameters |
| **404** | Not Found - Endpoint doesn't exist |
| **413** | Payload Too Large - Exceeds 16MB |
| **500** | Internal Server Error |

---

## 🔒 Security

### Best Practices

1. **Use HTTPS** in production
2. **Implement API keys** for authentication
3. **Rate limiting** to prevent abuse
4. **Input validation** on all endpoints
5. **CORS configuration** for specific domains
6. **Environment variables** for secrets

### Adding API Key Authentication

```python
from functools import wraps
from flask import request

def require_api_key(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        if api_key != os.getenv('API_KEY'):
            return jsonify({'error': 'Invalid API key'}), 401
        return f(*args, **kwargs)
    return decorated_function

@app.route('/api/v1/encrypt', methods=['POST'])
@require_api_key
def api_encrypt():
    # ... existing code
```

---

## 📝 Files Created

- ✅ `app.py` - Flask application with REST API
- ✅ `templates/api_docs.html` - API documentation page
- ✅ `run_flask.sh` - Flask server runner
- ✅ `test_api.py` - API test script
- ✅ `HoloCrypt_API.postman_collection.json` - Postman collection
- ✅ `FLASK_API_GUIDE.md` - This guide

---

## 🎯 Next Steps

1. ✅ Test all API endpoints
2. 🔐 Add API key authentication
3. ⚡ Implement rate limiting
4. 📊 Add logging and monitoring
5. 🌐 Deploy to cloud (Heroku, AWS, etc.)
6. 📚 Expand API documentation
7. 🧪 Add unit tests

---

## 🆘 Troubleshooting

### Port Already in Use
```bash
# Use different port
PORT=5002 python3 app.py
```

### CORS Issues
```python
# Update CORS settings in app.py
CORS(app, resources={r"/api/*": {"origins": "https://your-domain.com"}})
```

### Module Not Found
```bash
pip install -r requirements.txt
```

---

## 📞 Support

- **Flask Docs:** https://flask.palletsprojects.com/
- **API Docs:** http://localhost:5001/api/docs
- **Test Script:** `python3 test_api.py`

---

**🎉 Your Flask API is ready to integrate with any application!**

*Built with Flask, Python, and state-of-the-art encryption*
