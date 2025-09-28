import React, {useState} from 'react';
import axios from 'axios';
export default function Signup(){ const [u,setU]=useState(''); const [p,setP]=useState(''); const [msg,setMsg]=useState(null);
 const onSignup=async ()=>{ try{ const res=await axios.post((process.env.REACT_APP_API_BASE||'http://localhost:8000') + '/auth/signup/', {username:u, password:p}); setMsg(res.data); }catch(e){ setMsg(e.response?.data || 'error'); } };
 return (<div><h3>Signup</h3><input placeholder='username' value={u} onChange={e=>setU(e.target.value)} /><br/><input placeholder='password' type='password' value={p} onChange={e=>setP(e.target.value)} /><br/><button onClick={onSignup}>Signup</button><pre>{JSON.stringify(msg,null,2)}</pre></div>) }
