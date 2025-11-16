import { API_URL } from "./config.js";

const form = document.getElementById("registerForm");

if (form) {
  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    try {
      const response = await fetch(`${API_URL}/auth/register`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password })
      });

      if (!response.ok) {
        const err = await response.json();
        alert("Erro: " + err.detail);
        return;
      }

      const data = await response.json();

      // RESOLVE O [object Object]
      alert(data.message);

      // Vai para tela de login
      window.location.href = "login.html";

    } catch (error) {
      alert("Erro ao conectar com o servidor.");
      console.error(error);
    }
  });
}
