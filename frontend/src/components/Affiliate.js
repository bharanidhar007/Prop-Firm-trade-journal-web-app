import React, {useEffect, useState} from 'react';
import axios from 'axios';
export default function Affiliate() {
  const [data, setData] = useState([]);
  useEffect(()=>{
    async function load(){ 
      try{
        const token = localStorage.getItem('access');
        const res = await axios.get((process.env.REACT_APP_API_BASE||'http://localhost:8000') + '/affiliates/', { headers: { Authorization: token ? 'Bearer '+token : undefined } });
        setData(res.data);
      }catch(e){
        setData([]);
      }
    }
    load();
  },[]);
  return (
    <div>
      <h3>Your Affiliates</h3>
      {data.length===0 ? <p>No affiliates (or API blocked). Use Django admin to create them.</p> :
        <ul>{data.map(a=> <li key={a.id}>{a.code} (created: {a.created_at})</li>)}</ul>}
    </div>
  )
}
