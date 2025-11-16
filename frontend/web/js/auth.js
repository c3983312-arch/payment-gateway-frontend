import { API_URL } from './config.js';
import { postJSON } from './utils.js';

console.log("auth.js carregado");

const loginEl = document.getElementById('loginForm');

if (loginEl) {
  console.log("loginForm encontrado");

  loginEl.addEventListener('submit', async (e) => {
    e.preventDefault();
    console.log("submit disparado");

    const email = document.getElementById('email')?.value;
    const password = document.getElementById('password')?.value;

    if (!email || !password) {
      alert("Preencha e-mail e senha.");
      return;
    }

    console.log("Enviando request para:", `${API_URL}/auth/login`);

    const res = await postJSON(`${API_URL}/auth/login`, { email, password });

    if (!res.ok) {
      console.error("Erro no login:", await res.text());
      alert("Email ou senha incorretos.");
      return;
    }

    const data = await res.json();
    localStorage.setItem('token', data.access_token);

    console.log("Login OK — redirecionando...");
    location.href = "dashboard.html";
  });

} else {
  console.error("loginForm **NÃO** encontrado no DOM!");
}
