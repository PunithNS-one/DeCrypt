"""
Flask web application for HoloCrypt decryption interface.
This is where users land after scanning the QR code.
"""

from flask import Flask, request, render_template, jsonify
import urllib.parse
import base64
import json
from holocrypt_enhanced import validate_and_decrypt, decode_qr_params

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/decrypt', methods=['GET', 'POST'])
def decrypt():
    """
    Decryption endpoint. Handles QR code redirects and decryption attempts.
    """
    if request.method == 'GET':
        # User scanned QR code - extract parameters
        try:
            query_string = request.query_string.decode()
            qr_data = decode_qr_params(query_string)
            
            return render_template('decrypt.html', 
                                 encrypted_data=qr_data['encrypted_data'],
                                 cipher_type=qr_data['cipher_type'],
                                 cipher_params=qr_data['cipher_params'])
        except Exception as e:
            return render_template('error.html', error=str(e))
    
    elif request.method == 'POST':
        # User submitted decryption attempt
        try:
            data = request.json
            
            result = validate_and_decrypt(
                encrypted_data=data['encrypted_data'],
                provided_cipher=data['provided_cipher'],
                provided_params=data['provided_params'],
                actual_cipher=data['actual_cipher'],
                actual_params=data['actual_params']
            )
            
            return jsonify(result)
        except Exception as e:
            return jsonify({
                'correct': False,
                'result': '',
                'message': f'Error: {str(e)}'
            })

@app.route('/api/decrypt', methods=['POST'])
def api_decrypt():
    """
    API endpoint for programmatic decryption.
    """
    try:
        data = request.json
        
        result = validate_and_decrypt(
            encrypted_data=data['encrypted_data'],
            provided_cipher=data['provided_cipher'],
            provided_params=data['provided_params'],
            actual_cipher=data['actual_cipher'],
            actual_params=data['actual_params']
        )
        
        return jsonify(result)
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
