// Ajuste aqui para o seu backend
const API_BASE = ""; // ex: "http://localhost:8000"
const LOGIN_ENDPOINT = "/auth/login";

const form = document.getElementById("loginForm");
const identifierEl = document.getElementById("identifier");
const passwordEl = document.getElementById("password");
const errorBox = document.getElementById("errorBox");
const submitBtn = document.getElementById("submitBtn");

function showError(msg) {
  errorBox.textContent = msg;
  errorBox.style.display = "block";
}

function clearError() {
  errorBox.textContent = "";
  errorBox.style.display = "none";
}

function isEmailLike(value) {
  return value.includes("@");
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  clearError();

  const identifier = (identifierEl.value || "").trim();
  const password = passwordEl.value || "";

  if (!identifier) return showError("Informe seu e-mail ou RF.");
  if (!password) return showError("Informe sua senha.");

  // Validação leve para UX. O backend é a autoridade.
  if (isEmailLike(identifier)) {
    // dá pra validar melhor, mas sem exagero no client
    if (!identifier.includes(".")) return showError("E-mail parece inválido.");
  }

  submitBtn.disabled = true;
  submitBtn.textContent = "Entrando...";

  try {
    const resp = await fetch(API_BASE + LOGIN_ENDPOINT, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ identifier, password })
    });

    if (!resp.ok) {
      // tenta ler json de erro, senão texto
      let msg = "Falha no login.";
      try {
        const data = await resp.json();
        msg = data?.detail || data?.message || msg;
      } catch {
        const text = await resp.text();
        if (text) msg = text;
      }
      return showError(msg);
    }

    const data = await resp.json().catch(() => ({}));

    // Assumindo JWT retornado; ajuste conforme seu backend
    if (data?.access_token) {
      localStorage.setItem("access_token", data.access_token);
    }

    // Ajuste para sua rota pós-login
    window.location.href = "/dashboard";
  } catch (err) {
    showError("Erro de rede. Verifique sua conexão e tente novamente.");
  } finally {
    submitBtn.disabled = false;
    submitBtn.textContent = "Entrar";
  }
});