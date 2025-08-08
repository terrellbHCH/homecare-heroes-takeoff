import React, { useState } from 'react'
import { api } from '../services/api'
import { setToken } from '../services/auth'

export default function Login(){
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  async function handleLogin(e){
    e.preventDefault()
    setLoading(true); setError(null)
    try{
      const res = await api('/auth/login', {method:'POST', body:{email, password}})
      setToken(res.access_token)
    }catch(err){
      setError('Invalid email or password')
    }finally{
      setLoading(false)
    }
  }

  return (
    <div style={{display:'grid', placeItems:'center', minHeight:'100vh', background:'#f7f9fc'}}>
      <form onSubmit={handleLogin} style={{width:320, padding:24, background:'white', border:'1px solid #e5e7eb', borderRadius:8}}>
        <h2 style={{marginBottom:16}}>Homecare Heroes</h2>
        <p style={{marginTop:0, color:'#555'}}>Material Take-Offs</p>
        <label>Email</label>
        <input value={email} onChange={e=>setEmail(e.target.value)} type="email" required style={{width:'100%', padding:8, marginBottom:12}}/>
        <label>Password</label>
        <input value={password} onChange={e=>setPassword(e.target.value)} type="password" required style={{width:'100%', padding:8, marginBottom:12}}/>
        <button disabled={loading} type="submit" style={{width:'100%', padding:10}}>{loading?'Logging in...':'Login'}</button>
        {error && <div style={{color:'crimson', marginTop:8}}>{error}</div>}
      </form>
    </div>
  )
}
