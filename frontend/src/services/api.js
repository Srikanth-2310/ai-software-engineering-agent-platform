import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8000",
  headers: {
    "Content-Type": "application/json",
  },
});


// =========================================================
// CREATE NEW PROJECT SESSION
// POST /sessions
// =========================================================

export const createProjectSession = async (idea) => {
  const response = await api.post("/sessions", {
    idea: idea,
  });

  return response.data;
};


// =========================================================
// ANALYZE PROJECT INSIDE AN ACTIVE SESSION
// POST /analyze
// =========================================================

export const analyzeProject = async (
  idea,
  sessionId
) => {
  const response = await api.post("/analyze", {
    idea: idea,
    session_id: sessionId,
  });

  return response.data;
};


// =========================================================
// CLOSE PROJECT SESSION
// POST /sessions/{session_id}/close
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
// GET ONE PROJECT SESSION
// GET /sessions/{session_id}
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
// GET ALL PROJECT SESSIONS
// GET /sessions
// =========================================================

export const getProjectSessions = async () => {
  const response = await api.get("/sessions");

  return response.data;
};


// =========================================================
// GET ANALYSES FOR ONE SESSION
// GET /sessions/{session_id}/analyses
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
// GET ALL ANALYSIS HISTORY
// Keeps existing Recent Projects feature working
// =========================================================

export const getAnalyses = async () => {
  const response = await api.get("/analyses");

  return response.data;
};


// =========================================================
// GET ONE ANALYSIS BY DATABASE ID
// Keeps existing history open feature working
// =========================================================

export const getAnalysisById = async (id) => {
  const response = await api.get(
    `/analyses/${id}`
  );

  return response.data;
};


export default api;