import axios from "axios";

const API = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
});

export const calculateMortgage = (data) => API.post("/mortgage", data);