import React, { useEffect, useState } from 'react'
import { api } from '../services/api'
import { getToken } from '../services/auth'

export default function Dashboard(){
  const [projects, setProjects] = useState([])
  const token = getToken()

  useEffect(()=>{
    api('/projects', {token}).then(setProjects).catch(console.error)
  }, [])

  return (
    <div style={{maxWidth:980, margin:'40px auto'}}>
      <h1>Projects</h1>
      {projects.length===0 ? <div>No projects yet.</div> :
        <ul>{projects.map(p=>(<li key={p.id}>{p.name}</li>))}</ul>
      }
    </div>
  )
}
