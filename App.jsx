import React, { useEffect, useState } from 'react'
import Login from './pages/Login'
import Dashboard from './pages/Dashboard'
import { getToken } from './services/auth'

export default function App(){
  const [token, setToken] = useState(getToken())

  useEffect(()=>{
    const onAuth = (e)=>{
      if(e.detail && e.detail.token){ setToken(e.detail.token) }
    }
    window.addEventListener('auth', onAuth)
    return ()=> window.removeEventListener('auth', onAuth)
  }, [])

  if(!token) return <Login/>
  return <Dashboard/>
}
