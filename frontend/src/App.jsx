import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Register from "./components/authentification/Register";
import Medecin from "./components/pages/medecin/Medecin";
import Secretaire from "./components/pages/secretaire/Secretaire";
import Login from "./components/authentification/login";


function App() {
  return (
    <Router>
      <Routes>
        {/* Auth Routes */}
        <Route path="/login" element={<Login/>} />
        <Route path="/register" element={<Register />} />

        {/* Dashboard Routes */}
        <Route path="/medecin" element={<Medecin />} />
        <Route path="/secretaire" element={<Secretaire />} />

        {/* Default */}
        <Route path="*" element={<Login />} />
      </Routes>
    </Router>
  );
}

export default App;
