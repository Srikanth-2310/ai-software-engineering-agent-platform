import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8000",
  headers: {
    "Content-Type": "application/json",
  },
});


export const analyzeProject = async (idea) => {
  const response = await api.post("/analyze", {
    idea: idea,
  });

  return response.data;
};


export const getAnalyses = async () => {
  const response = await api.get("/analyses");

  return response.data;
};


export const getAnalysisById = async (id) => {
  const response = await api.get(
    `/analyses/${id}`
  );

  return response.data;
};


export default api;