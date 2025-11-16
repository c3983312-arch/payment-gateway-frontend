import React, {useState} from 'react';
import axios from 'axios';
export default function Dashboard(){
  const [email, setEmail] = useState('cliente@example.com');
  const [amount, setAmount] = useState('10.00');
  const [resp, setResp] = useState(null);

  const createPix = async () => {
    try{
      const r = await axios.post('/api/payments/pix', { amount: parseFloat(amount), customer_email: email });
      setResp(r.data);
    }catch(e){ setResp({error: e.message}) }
  };

  return (
    <div>
      <h2>Merchant Dashboard (dev)</h2>
      <div>
        <label>Customer email: <input value={email} onChange={e=>setEmail(e.target.value)} /></label>
      </div>
      <div>
        <label>Amount: <input value={amount} onChange={e=>setAmount(e.target.value)} /></label>
      </div>
      <button onClick={createPix}>Create PIX</button>
      <pre>{JSON.stringify(resp, null, 2)}</pre>
    </div>
  )
}