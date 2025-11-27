import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { toast, ToastContainer } from "react-toastify";
import { signin } from "../../services/authServices";
import "./Login.css"; // Import du fichier CSS externe

const Login = () => {
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [motdepasse, setMotdepasse] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    const userData = { email, motdepasse };

    try {
      const res = await signin(userData);
      const result = res.data;

      localStorage.setItem("token", result.token);
      const tokenPayload = JSON.parse(atob(result.token.split(".")[1]));
      const role = tokenPayload.role;

      toast.success("Connexion réussie !", { autoClose: 1500 });

      setTimeout(() => {
        if (role === "medecin") navigate("/medecin");
        else if (role === "secretaire") navigate("/secretaire");
        else navigate("/");
      }, 1500);
    } catch (err) {
      console.error(err);
      toast.error("Identifiants invalides !", { autoClose: 2000 });
    }
  };

  return (
    <div className="login-container">
      <form onSubmit={handleSubmit} className="login-card">
        <h2 className="login-title">Connexion</h2>

        <div className="form-group">
          <label>Email</label>
          <input
            type="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            placeholder="votre.email@example.com"
            required
          />
        </div>

        <div className="form-group">
          <label>Mot de passe</label>
          <input
            type="password"
            value={motdepasse}
            onChange={(e) => setMotdepasse(e.target.value)}
            placeholder="••••••••"
            required
          />
        </div>

        <button type="submit" className="login-btn">
          Se connecter
        </button>

        <p className="register-text">
          Pas encore de compte ?{" "}
          <span onClick={() => navigate("/register")}>S'inscrire</span>
        </p>
      </form>

      <ToastContainer position="top-right" />
    </div>
  );
};

export default Login;
