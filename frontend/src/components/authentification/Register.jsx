import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { toast, ToastContainer } from "react-toastify";
import { signup } from "../../services/authServices";
import "./Register.css";

const Register = () => {
  const navigate = useNavigate();

  const [nom, setNom] = useState("");
  const [prenom, setPrenom] = useState("");
  const [email, setEmail] = useState("");
  const [telephone, setTelephone] = useState("");
  const [motdepasse, setMotdepasse] = useState("");
  const [confirmMotdepasse, setConfirmMotdepasse] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();

    // Vérification mot de passe
    if (motdepasse !== confirmMotdepasse) {
      toast.error("Les mots de passe ne correspondent pas !", { autoClose: 2000 });
      return;
    }

    // Vérification du numéro de téléphone (ex: +216 12345678)
    const telRegex = /^\+216\s\d{8}$/;
    if (telephone && !telRegex.test(telephone)) {
      toast.error("Numéro de téléphone invalide ! Format: +216 12345678", { autoClose: 3000 });
      return;
    }

    const secretaireData = { nom, prenom, email, telephone, motdepasse };

    try {
      await signup(secretaireData);
      toast.success("Secrétaire créée avec succès !", { autoClose: 2000 });
      setTimeout(() => navigate("/login"), 2000);
    } catch (err) {
      console.error(err);
      toast.error("Erreur lors de la création !", { autoClose: 2000 });
    }
  };

  return (
    <div className="register-container">
      <form onSubmit={handleSubmit} className="register-card">
        <h2 className="register-title">Créer un compte Secrétaire</h2>

        <div className="form-group">
          <label>Nom</label>
          <input type="text" value={nom} onChange={(e) => setNom(e.target.value)} placeholder="Nom" required />
        </div>

        <div className="form-group">
          <label>Prénom</label>
          <input type="text" value={prenom} onChange={(e) => setPrenom(e.target.value)} placeholder="Prénom" required />
        </div>

        <div className="form-group">
          <label>Email</label>
          <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} placeholder="votre.email@example.com" required />
        </div>

        <div className="form-group">
          <label>Téléphone</label>
          <input type="tel" value={telephone} onChange={(e) => setTelephone(e.target.value)} placeholder="+216 12345678" />
        </div>

        <div className="form-group">
          <label>Mot de passe</label>
          <input type="password" value={motdepasse} onChange={(e) => setMotdepasse(e.target.value)} placeholder="••••••••" required />
        </div>

        <div className="form-group">
          <label>Confirmer le mot de passe</label>
          <input type="password" value={confirmMotdepasse} onChange={(e) => setConfirmMotdepasse(e.target.value)} placeholder="••••••••" required />
        </div>

        <button type="submit" className="register-btn">Créer un compte</button>

        <p className="register-text">
          Déjà un compte ? <span onClick={() => navigate("/login")}>Se connecter</span>
        </p>
      </form>

      <ToastContainer position="top-right" />
    </div>
  );
};

export default Register;
