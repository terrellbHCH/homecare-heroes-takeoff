export function setToken(token){
  localStorage.setItem('token', token)
  window.dispatchEvent(new CustomEvent('auth', {detail:{token}}))
}
export function getToken(){
  return localStorage.getItem('token')
}
export function clearToken(){
  localStorage.removeItem('token')
  window.dispatchEvent(new Event('auth'))
}
