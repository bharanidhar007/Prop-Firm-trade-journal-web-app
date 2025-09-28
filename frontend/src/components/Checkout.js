import React, {useState} from 'react';
import axios from 'axios';
export default function Checkout(){
  const [code, setCode] = useState('');
  const [result, setResult] = useState(null);
  const onCheck = async ()=>{
    try{
      const res = await axios.post((process.env.REACT_APP_API_BASE||'http://localhost:8000') + '/coupons/validate_coupon/', { code });
      setResult(res.data);
    }catch(e){
      setResult({error: e.response?.data || 'Network error'});
    }
  }
  return (
    <div>
      <h3>Checkout (Demo)</h3>
      <p>Enter coupon code to validate against backend.</p>
      <input value={code} onChange={e=>setCode(e.target.value)} placeholder='COUPON' />
      <button onClick={onCheck}>Validate</button>
      <pre>{JSON.stringify(result, null, 2)}</pre>
    </div>
  )
}
