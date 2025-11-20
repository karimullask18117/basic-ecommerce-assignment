import React, {useState} from 'react'
import axios from 'axios'

export default function CheckoutForm() {
  const [email, setEmail] = useState('')
  const [otpSent, setOtpSent] = useState(false)
  const [otp, setOtp] = useState('')
  const [orderId, setOrderId] = useState<string|null>(null)
  const [status, setStatus] = useState('')

  const sendOtp = async () => {
    setStatus('Sending OTP...')
    try {
      await axios.post((process.env.NEXT_PUBLIC_BACKEND_URL||'http://localhost:8000') + '/send-otp', {email})
      setOtpSent(true)
      setStatus('OTP sent. Check console or email (if SMTP configured).')
    } catch(e:any){ setStatus('Error sending OTP: '+(e.message||e)) }
  }

  const verifyAndPlace = async () => {
    setStatus('Verifying OTP...')
    try {
      const v = await axios.post((process.env.NEXT_PUBLIC_BACKEND_URL||'http://localhost:8000') + '/verify-otp', {email, otp})
      if(!v.data.ok) { setStatus('OTP invalid'); return }
      // place a dummy order
      const order = await axios.post((process.env.NEXT_PUBLIC_BACKEND_URL||'http://localhost:8000') + '/orders', {
        email, items: [{product_id:1, qty:1}], total: 99.99
      })
      setOrderId(order.data.id)
      setStatus('Order placed. Confirmation email will be sent.')
    } catch(e:any){ setStatus('Error: '+(e.message||e)) }
  }

  return (
    <div className='bg-white p-6 rounded shadow max-w-md'>
      <h2 className='text-xl font-semibold mb-4'>Checkout</h2>
      <label className='block text-sm'>Email</label>
      <input value={email} onChange={e=>setEmail(e.target.value)} className='w-full border p-2 rounded mb-2' />
      {!otpSent ? (
        <button onClick={sendOtp} className='bg-blue-600 text-white px-4 py-2 rounded'>Send OTP</button>
      ) : (
        <>
          <label className='block text-sm mt-2'>Enter OTP</label>
          <input value={otp} onChange={e=>setOtp(e.target.value)} className='w-full border p-2 rounded mb-2' />
          <div className='flex gap-2'>
            <button onClick={verifyAndPlace} className='bg-green-600 text-white px-4 py-2 rounded'>Verify & Place Order</button>
          </div>
        </>
      )}
      <p className='mt-3 text-sm text-gray-600'>{status}</p>
      {orderId && <p className='mt-2 text-sm text-green-700'>Order ID: {orderId}</p>}
    </div>
  )
}
