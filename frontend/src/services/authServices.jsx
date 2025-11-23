import axios from "axios";

const API_BASE_URL = "http://localhost:8000/auth"; 


export const signup = async (formData) => {
  // formData = { nom, prenom, email, password, telephone, role? }
  return await axios.post(`${API_BASE_URL}/signup`, formData);
};

export const signin = async (user) => {
  // user = { email, password }
  return await axios.post(`${API_BASE_URL}/login`, user);
};

export const logout = async () => {
  return await axios.post(`${API_BASE_URL}/logout`);
};
