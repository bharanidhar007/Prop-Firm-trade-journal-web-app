import React, {useState} from 'react';
import axios from 'axios';
export default function Login(){ const [u,setU]=useState(''); const [p,setP]=useState(''); const [msg,setMsg]=useState(null);
 const onLogin=async ()=>{ try{ const res=await axios.post((process.env.REACT_APP_API_BASE||'http://localhost:8000') + '/auth/token/', {username:u, password:p}); localStorage.setItem('access', res.data.access); localStorage.setItem('refresh', res.data.refresh); setMsg({ok:true}); }catch(e){ setMsg(e.response?.data || 'error'); } };
 return (<div><h3>Login</h3><input placeholder='username' value={u} onChange={e=>setU(e.target.value)} /><br/><input placeholder='password' type='password' value={p} onChange={e=>setP(e.target.value)} /><br/><button onClick={onLogin}>Login</button><pre>{JSON.stringify(msg,null,2)}</pre></div>) }
