import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { toast, ToastContainer } from "react-toastify";
import { signin } from "../../services/authServices";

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

      // Sauvegarde du token
      localStorage.setItem("token", result.token);

      // Décodage du token pour récupérer le rôle
      const tokenPayload = JSON.parse(atob(result.token.split(".")[1]));
      const role = tokenPayload.role;

      toast.success("Connexion réussie !", { autoClose: 1500 });

      // 🔥 Redirection selon le rôle
      setTimeout(() => {
        if (role === "medecin") navigate("/medecin");
        else if (role === "secretaire") navigate("/secretaire");
        else navigate("/"); // sécurité
      }, 1500);

    } catch (err) {
      console.error(err);
      toast.error("Identifiants invalides !", { autoClose: 2000 });
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100 px-4">
      <form
        onSubmit={handleSubmit}
        className="bg-white shadow-lg rounded-xl p-6 w-full max-w-md"
      >
        <h2 className="text-2xl font-bold text-center mb-6">
          Connexion
        </h2>

        <div className="mb-4">
          <label className="block mb-1 font-medium">Email</label>
          <input
            type="email"
            className="w-full border rounded-lg p-2"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />
        </div>

        <div className="mb-4">
          <label className="block mb-1 font-medium">Mot de passe</label>
          <input
            type="password"
            className="w-full border rounded-lg p-2"
            value={motdepasse}
            onChange={(e) => setMotdepasse(e.target.value)}
            required
          />
        </div>

        <button
          type="submit"
          className="w-full bg-blue-600 text-white font-bold py-2 rounded-lg hover:bg-blue-700"
        >
          Se connecter
        </button>

      </form>

      <ToastContainer position="top-right" />
    </div>
  );
};

export default Login;
