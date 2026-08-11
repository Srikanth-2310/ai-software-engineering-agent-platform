import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8000",
  headers: {
    "Content-Type": "application/json",
  },
});

// =========================================
// Automatically attach JWT Token
// =========================================
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("token");

    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }

    return config;
  },
  (error) => Promise.reject(error)
);

// =========================================================
// CREATE NEW PROJECT SESSION
// =========================================================
export const createProjectSession = async (idea) => {
  const response = await api.post("/sessions", {
    idea,
  });

  return response.data;
};

// =========================================================
// ANALYZE PROJECT
// =========================================================
export const analyzeProject = async (
  idea,
  sessionId
) => {
  const response = await api.post("/analyze", {
    idea,
    session_id: sessionId,
  });

  return response.data;
};

// =========================================================
// CLOSE SESSION
// =========================================================
export const closeProjectSession = async (
  sessionId
) => {
  const response = await api.post(
    `/sessions/${sessionId}/close`
  );

  return response.data;
};

// =========================================================
// GET SESSION
// =========================================================
export const getProjectSession = async (
  sessionId
) => {
  const response = await api.get(
    `/sessions/${sessionId}`
  );

  return response.data;
};

// =========================================================
// GET ALL SESSIONS
// =========================================================
export const getProjectSessions = async () => {
  const response = await api.get("/sessions");

  return response.data;
};

// =========================================================
// GET ANALYSES OF SESSION
// =========================================================
export const getSessionAnalyses = async (
  sessionId
) => {
  const response = await api.get(
    `/sessions/${sessionId}/analyses`
  );

  return response.data;
};

// =========================================================
// GET ALL ANALYSES
// =========================================================
export const getAnalyses = async () => {
  const response = await api.get("/analyses");

  return response.data;
};

// =========================================================
// GET ANALYSIS BY ID
// =========================================================
export const getAnalysisById = async (id) => {
  const response = await api.get(
    `/analyses/${id}`
  );

  return response.data;
};

// =========================================================
// DELETE ANALYSIS
// =========================================================
export const deleteAnalysis = async (id) => {
  const response = await api.delete(`/analyses/${id}`);
  return response.data;
};

// =========================================================
// DELETE ALL ANALYSES
// =========================================================

export const deleteAllAnalyses = async () => {
  const response = await api.delete("/analyses");
  return response.data;
};

export default api;