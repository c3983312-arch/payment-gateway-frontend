export function authHeader(){
  const token = localStorage.getItem('token');
  return token ? { 'Authorization': 'Bearer ' + token } : {};
}
export async function postJSON(url, body, withAuth = false){
  const headers = { 'Content-Type':'application/json', ...(withAuth?authHeader():{}) };
  const r = await fetch(url, { method:'POST', headers, body: JSON.stringify(body) });
  return r;
}
export function currencyBRL(v){ return Number(v).toLocaleString('pt-BR',{style:'currency', currency:'BRL'}); }
