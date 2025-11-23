import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import './App.css';
import Login from './components/authentification/login';

function App() {
  return (
    <Router>
      <Routes>
        {/* Route Login */}
        <Route path="/login" element={<Login />} />

        {/* Route par défaut */}
        <Route path="*" element={<Login />} />
      </Routes>
    </Router>
  );
}

export default App;
