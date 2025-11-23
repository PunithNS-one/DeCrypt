import { useState } from 'react'
import { useAuth } from '../context/AuthContext'
import { useNavigate } from 'react-router-dom'
import PillNav from './PillNav'
import Threads from './Threads'
import '../styles/Dashboard.css'

const Dashboard = () => {
  const { user, signOut } = useAuth()
  const navigate = useNavigate()
  const [activeHref, setActiveHref] = useState('/dashboard')
  const [activeTab, setActiveTab] = useState('encrypt')

  // Encryption state
  const [encryptMessage, setEncryptMessage] = useState('')
  const [encryptCipher, setEncryptCipher] = useState('caesar')
  const [encryptParams, setEncryptParams] = useState({ shift: 5 })
  const [receiverEmail, setReceiverEmail] = useState('')
  const [senderName, setSenderName] = useState('')
  const [pdfPassword, setPdfPassword] = useState('')
  const [receiverPhone, setReceiverPhone] = useState('')
  const [sendSMS, setSendSMS] = useState(false)
  const [encryptResult, setEncryptResult] = useState(null)
  const [encryptLoading, setEncryptLoading] = useState(false)

  // Decryption state
  const [decryptText, setDecryptText] = useState('')
  const [decryptCipher, setDecryptCipher] = useState('caesar')
  const [decryptParams, setDecryptParams] = useState({ shift: 5 })
  const [actualCipher, setActualCipher] = useState('caesar')
  const [actualParams, setActualParams] = useState({ shift: 5 })
  const [decryptResult, setDecryptResult] = useState(null)
  const [decryptLoading, setDecryptLoading] = useState(false)

  const FLASK_API = 'http://localhost:5001/api/v1'

  const handleLogout = async () => {
    await signOut()
    navigate('/login')
  }

  const updateCipherParams = (type, cipher, setParams) => {
    if (cipher === 'caesar') {
      setParams({ shift: 5 })
    } else if (cipher === 'vigenere') {
      setParams({ keyword: 'SECRET' })
    } else if (cipher === 'atbash') {
      setParams({})
    } else if (cipher === 'rail_fence') {
      setParams({ rails: 3 })
    } else if (cipher === 'substitution') {
      setParams({ substitution_key: 'QWERTYUIOPASDFGHJKLZXCVBNM' })
    }
  }

  const handleEncrypt = async (e) => {
    e.preventDefault()
    setEncryptLoading(true)
    setEncryptResult(null)

    try {
      const payload = {
        message: encryptMessage,
        receiver_email: receiverEmail,
        sender_name: senderName,
        cipher_type: encryptCipher,
        cipher_params: encryptParams,
        pdf_password: pdfPassword || null,
        receiver_phone: sendSMS ? receiverPhone : null,
        password_hint: sendSMS && pdfPassword ? `Your PDF password is: ${pdfPassword}` : null
      }

      const response = await fetch(`${FLASK_API}/send-encrypted-email`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`)
      }

      const result = await response.json()
      console.log('Encrypt response:', result)

      if (result.success) {
        setEncryptResult({ 
          success: true, 
          message: result.message || 'Email sent successfully!', 
          encrypted: result.encrypted_text,
          emailId: result.email_status?.email_id,
          emailStatus: result.email_status?.message
        })
      } else {
        setEncryptResult({ 
          success: false, 
          message: result.message || result.error || 'Failed to send email' 
        })
      }
    } catch (error) {
      console.error('Encrypt error:', error)
      setEncryptResult({ 
        success: false, 
        message: error.message || 'Connection error' 
      })
    } finally {
      setEncryptLoading(false)
    }
  }

  const handleDecrypt = async (e) => {
    e.preventDefault()
    setDecryptLoading(true)
    setDecryptResult(null)

    try {
      const payload = {
        encrypted_text: decryptText,
        provided_cipher: decryptCipher,
        provided_params: decryptParams,
        actual_cipher: actualCipher,
        actual_params: actualParams
      }

      const response = await fetch(`${FLASK_API}/validate-decrypt`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })

      const result = await response.json()

      if (result.success) {
        setDecryptResult({
          success: true,
          correct: result.correct,
          result: result.result,
          message: result.correct ? 'Correct cipher!' : 'Wrong cipher - showing puzzle'
        })
      } else {
        setDecryptResult({ 
          success: false, 
          message: result.error || 'Decryption failed' 
        })
      }
    } catch (error) {
      setDecryptResult({ 
        success: false, 
        message: error.message || 'Connection error' 
      })
    } finally {
      setDecryptLoading(false)
    }
  }

  const renderCipherParams = (cipher, params, setParams, prefix = '') => {
    if (cipher === 'caesar') {
      return (
        <div className="form-group">
          <label className="form-label">Shift Value:</label>
          <input
            type="number"
            className="form-input"
            value={params.shift || 5}
            onChange={(e) => setParams({ shift: parseInt(e.target.value) })}
            min="1"
            max="25"
          />
        </div>
      )
    } else if (cipher === 'vigenere') {
      return (
        <div className="form-group">
          <label className="form-label">Keyword:</label>
          <input
            type="text"
            className="form-input"
            value={params.keyword || 'SECRET'}
            onChange={(e) => setParams({ keyword: e.target.value })}
          />
        </div>
      )
    } else if (cipher === 'rail_fence') {
      return (
        <div className="form-group">
          <label className="form-label">Rails:</label>
          <input
            type="number"
            className="form-input"
            value={params.rails || 3}
            onChange={(e) => setParams({ rails: parseInt(e.target.value) })}
            min="2"
            max="10"
          />
        </div>
      )
    } else if (cipher === 'substitution') {
      return (
        <div className="form-group">
          <label className="form-label">Substitution Key:</label>
          <input
            type="text"
            className="form-input"
            value={params.substitution_key || 'QWERTYUIOPASDFGHJKLZXCVBNM'}
            onChange={(e) => setParams({ substitution_key: e.target.value })}
            maxLength="26"
          />
        </div>
      )
    }
    return <div className="cipher-info">No parameters required</div>
  }

  return (
    <div className="dashboard-container">
      {/* Threads Background */}
      <div style={{ position: 'absolute', width: '100%', height: '100%', top: 0, left: 0, zIndex: 1 }}>
        <Threads
          amplitude={1}
          distance={0}
          enableMouseInteraction={true}
        />
      </div>

      {/* Pill Navigation Bar */}
      <PillNav
        logo="/holocrypt-logo.png"
        logoAlt="HoloCrypt"
        items={[
          { label: 'Home', href: '/dashboard' },
          { label: 'About', href: '/about' },
          { label: 'Profile', href: '/profile' }
        ]}
        activeHref={activeHref}
        ease="power2.easeOut"
        baseColor="#000000"
        pillColor="#ffffff"
        hoveredPillTextColor="#ffffff"
        pillTextColor="#000000"
      />

      <div className="dashboard-content">
        <div className="dashboard-card-wide">
          <div className="dashboard-header">
            <h1 className="dashboard-title">🔐 HoloCrypt</h1>
            <div className="user-badge">
              <span className="user-email">{user?.email}</span>
              <button onClick={handleLogout} className="btn-logout-mini">Logout</button>
            </div>
          </div>

          {/* Tab Navigation */}
          <div className="tab-nav">
            <button 
              className={`tab-btn ${activeTab === 'encrypt' ? 'active' : ''}`}
              onClick={() => setActiveTab('encrypt')}
            >
              🔒 Encrypt & Send
            </button>
            <button 
              className={`tab-btn ${activeTab === 'decrypt' ? 'active' : ''}`}
              onClick={() => setActiveTab('decrypt')}
            >
              🔓 Decrypt Message
            </button>
          </div>

          {/* Encrypt Tab */}
          {activeTab === 'encrypt' && (
            <div className="tab-content">
              <div className="alert-warning">
                ⚠️ <strong>Test Mode:</strong> Email can only be sent to <code>punithns26@gmail.com</code>
              </div>

              <form onSubmit={handleEncrypt} className="crypto-form">
                <div className="form-group">
                  <label className="form-label">Secret Message:</label>
                  <textarea
                    className="form-textarea"
                    value={encryptMessage}
                    onChange={(e) => setEncryptMessage(e.target.value)}
                    placeholder="Enter your secret message..."
                    required
                  />
                </div>

                <div className="form-row">
                  <div className="form-group">
                    <label className="form-label">Receiver Email:</label>
                    <input
                      type="email"
                      className="form-input"
                      value={receiverEmail}
                      onChange={(e) => setReceiverEmail(e.target.value)}
                      placeholder="punithns26@gmail.com"
                      required
                    />
                  </div>
                  <div className="form-group">
                    <label className="form-label">Your Name:</label>
                    <input
                      type="text"
                      className="form-input"
                      value={senderName}
                      onChange={(e) => setSenderName(e.target.value)}
                      placeholder="Your name"
                      required
                    />
                  </div>
                </div>

                <div className="form-row">
                  <div className="form-group">
                    <label className="form-label">Cipher Type:</label>
                    <select
                      className="form-select"
                      value={encryptCipher}
                      onChange={(e) => {
                        setEncryptCipher(e.target.value)
                        updateCipherParams('encrypt', e.target.value, setEncryptParams)
                      }}
                    >
                      <option value="caesar">Caesar Cipher</option>
                      <option value="vigenere">Vigenere Cipher</option>
                      <option value="atbash">Atbash Cipher</option>
                      <option value="rail_fence">Rail Fence Cipher</option>
                      <option value="substitution">Substitution Cipher</option>
                    </select>
                  </div>
                  <div className="form-group-params">
                    {renderCipherParams(encryptCipher, encryptParams, setEncryptParams)}
                  </div>
                </div>

                <div className="form-group">
                  <label className="form-label">PDF Password (optional):</label>
                  <input
                    type="password"
                    className="form-input"
                    value={pdfPassword}
                    onChange={(e) => setPdfPassword(e.target.value)}
                    placeholder="Password to protect PDF"
                  />
                </div>

                <div className="checkbox-group">
                  <input
                    type="checkbox"
                    id="sendSMS"
                    checked={sendSMS}
                    onChange={(e) => setSendSMS(e.target.checked)}
                  />
                  <label htmlFor="sendSMS">Send password via SMS</label>
                </div>

                {sendSMS && (
                  <div className="form-group">
                    <label className="form-label">Phone Number:</label>
                    <input
                      type="tel"
                      className="form-input"
                      value={receiverPhone}
                      onChange={(e) => setReceiverPhone(e.target.value)}
                      placeholder="+1234567890"
                    />
                  </div>
                )}

                <button type="submit" className="btn-primary" disabled={encryptLoading}>
                  {encryptLoading ? '🔄 Encrypting...' : '🚀 Encrypt & Send Email'}
                </button>
              </form>

              {encryptResult && (
                <div className={`alert ${encryptResult.success ? 'alert-success' : 'alert-error'}`}>
                  <h3>{encryptResult.success ? '✅ Success!' : '❌ Error'}</h3>
                  <p>{encryptResult.message}</p>
                  {encryptResult.emailStatus && (
                    <p style={{ fontSize: '14px', marginTop: '8px', opacity: 0.9 }}>
                      📧 {encryptResult.emailStatus}
                    </p>
                  )}
                  {encryptResult.emailId && (
                    <p style={{ fontSize: '12px', marginTop: '4px', opacity: 0.7 }}>
                      Email ID: {encryptResult.emailId}
                    </p>
                  )}
                  {encryptResult.encrypted && (
                    <>
                      <p style={{ marginTop: '12px', fontWeight: 'bold' }}>Encrypted Text:</p>
                      <div className="code-box">{encryptResult.encrypted}</div>
                    </>
                  )}
                  {!encryptResult.success && (
                    <div style={{ marginTop: '12px', fontSize: '13px', opacity: 0.8 }}>
                      <p>💡 <strong>Troubleshooting:</strong></p>
                      <ul style={{ marginLeft: '20px', marginTop: '8px' }}>
                        <li>Check that all fields are filled correctly</li>
                        <li>Email must be: punithns26@gmail.com (test mode)</li>
                        <li>Verify Flask server is running on port 5001</li>
                      </ul>
                    </div>
                  )}
                </div>
              )}
            </div>
          )}

          {/* Decrypt Tab */}
          {activeTab === 'decrypt' && (
            <div className="tab-content">
              <form onSubmit={handleDecrypt} className="crypto-form">
                <div className="form-group">
                  <label className="form-label">Encrypted Message:</label>
                  <textarea
                    className="form-textarea"
                    value={decryptText}
                    onChange={(e) => setDecryptText(e.target.value)}
                    placeholder="Paste encrypted message..."
                    required
                  />
                </div>

                <div className="decrypt-columns">
                  <div className="decrypt-col">
                    <h3 className="col-title">Actual Cipher (Correct)</h3>
                    <div className="form-group">
                      <label className="form-label">Cipher Type:</label>
                      <select
                        className="form-select"
                        value={actualCipher}
                        onChange={(e) => {
                          setActualCipher(e.target.value)
                          updateCipherParams('actual', e.target.value, setActualParams)
                        }}
                      >
                        <option value="caesar">Caesar</option>
                        <option value="vigenere">Vigenere</option>
                        <option value="atbash">Atbash</option>
                        <option value="rail_fence">Rail Fence</option>
                        <option value="substitution">Substitution</option>
                      </select>
                    </div>
                    {renderCipherParams(actualCipher, actualParams, setActualParams, 'actual_')}
                  </div>

                  <div className="decrypt-col">
                    <h3 className="col-title">Your Attempt</h3>
                    <div className="form-group">
                      <label className="form-label">Cipher Type:</label>
                      <select
                        className="form-select"
                        value={decryptCipher}
                        onChange={(e) => {
                          setDecryptCipher(e.target.value)
                          updateCipherParams('decrypt', e.target.value, setDecryptParams)
                        }}
                      >
                        <option value="caesar">Caesar</option>
                        <option value="vigenere">Vigenere</option>
                        <option value="atbash">Atbash</option>
                        <option value="rail_fence">Rail Fence</option>
                        <option value="substitution">Substitution</option>
                      </select>
                    </div>
                    {renderCipherParams(decryptCipher, decryptParams, setDecryptParams, 'decrypt_')}
                  </div>
                </div>

                <button type="submit" className="btn-primary" disabled={decryptLoading}>
                  {decryptLoading ? '🔄 Decrypting...' : '🔓 Decrypt Message'}
                </button>
              </form>

              {decryptResult && (
                <div className={`alert ${decryptResult.success && decryptResult.correct ? 'alert-success' : 'alert-error'}`}>
                  <h3>{decryptResult.success && decryptResult.correct ? '✅ Correct!' : '❌ Wrong Cipher!'}</h3>
                  <p>{decryptResult.message}</p>
                  <div className="code-box">{decryptResult.result}</div>
                </div>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default Dashboard
