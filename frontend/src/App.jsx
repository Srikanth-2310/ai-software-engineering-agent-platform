// import { useState } from "react";

// import ProjectIdeaForm from "./components/ProjectIdeaForm";
// import AgentProgress from "./components/AgentProgress";
// import RecentProjects from "./components/RecentProjects";
// import RequirementsCard from "./components/RequirementsCard";
// import TechnologyCard from "./components/TechnologyCard";
// import ArchitectureCard from "./components/ArchitectureCard";

// import {
//   createProjectSession,
//   analyzeProject,
//   closeProjectSession,
//   getProjectSession,
// } from "./services/api";

// import "./App.css";


// function App() {
//   const [result, setResult] = useState(null);
//   const [loading, setLoading] = useState(false);
//   const [error, setError] = useState("");

//   const [activeSessionId, setActiveSessionId] =
//     useState(() => {
//       return sessionStorage.getItem(
//         "active_project_session_id"
//       );
//     });

//   const [sessionStatus, setSessionStatus] =
//     useState(() => {
//       return sessionStorage.getItem(
//         "active_project_session_status"
//       ) || null;
//     });

//   const [closingSession, setClosingSession] =
//     useState(false);


//   // ==========================================
//   // ANALYZE NEW PROJECT
//   // ==========================================
//   const handleAnalyze = async (idea) => {
//   setLoading(true);
//   setError("");
//   setResult(null);

//   // Keep the newly created session ID available
//   // even if /analyze fails later.
//   let newSessionId = null;

//   try {
//     // --------------------------------------
//     // STEP 1: CREATE A NEW PROJECT SESSION
//     // --------------------------------------
//     const sessionData =
//       await createProjectSession(idea);

//     newSessionId =
//       sessionData.session_id;

//     // --------------------------------------
//     // STEP 2: STORE ACTIVE SESSION
//     // --------------------------------------
//     setActiveSessionId(newSessionId);
//     setSessionStatus(sessionData.status);

//     sessionStorage.setItem(
//       "active_project_session_id",
//       newSessionId
//     );

//     sessionStorage.setItem(
//       "active_project_session_status",
//       sessionData.status
//     );

//     // --------------------------------------
//     // STEP 3: ANALYZE INSIDE THAT SESSION
//     // --------------------------------------
//     const data = await analyzeProject(
//       idea,
//       newSessionId
//     );

//     // --------------------------------------
//     // STEP 4: SHOW BLUEPRINT
//     // --------------------------------------
//     setResult(data);

//     setTimeout(() => {
//       document
//         .getElementById("blueprint-top")
//         ?.scrollIntoView({
//           behavior: "smooth",
//           block: "start",
//         });
//     }, 100);

//   } catch (err) {
//     console.error(err);

//     const backendMessage =
//       err?.response?.data?.detail;

//     // --------------------------------------
//     // STEP 5: SYNCHRONIZE SESSION STATUS
//     // --------------------------------------
//     // If session creation succeeded but
//     // analysis failed, ask backend for the
//     // authoritative latest status.
//     if (newSessionId) {
//       try {
//         const latestSession =
//           await getProjectSession(
//             newSessionId
//           );

//         setSessionStatus(
//           latestSession.status
//         );

//         sessionStorage.setItem(
//           "active_project_session_status",
//           latestSession.status
//         );

//       } catch (syncError) {
//         console.error(
//           "Failed to synchronize session status:",
//           syncError
//         );
//       }
//     }

//     // --------------------------------------
//     // STEP 6: SHOW ORIGINAL ERROR
//     // --------------------------------------
//     setError(
//       backendMessage ||
//       "Failed to analyze project. Please try again."
//     );

//   } finally {
//     setLoading(false);
//   }
// };


//   // ==========================================
//   // CLOSE ACTIVE PROJECT SESSION
//   // ==========================================
//   const handleCloseSession = async () => {
//     if (!activeSessionId) {
//       setError(
//         "No active project session was found."
//       );
//       return;
//     }

//     setClosingSession(true);
//     setError("");

//     try {
//       const closedSession =
//         await closeProjectSession(
//           activeSessionId
//         );

//       setSessionStatus(
//         closedSession.status
//       );

//       sessionStorage.setItem(
//         "active_project_session_status",
//         closedSession.status
//       );

//     } catch (err) {
//       console.error(err);

//       const backendMessage =
//         err?.response?.data?.detail;

//       setError(
//         backendMessage ||
//         "Failed to close project session."
//       );
//     } finally {
//       setClosingSession(false);
//     }
//   };


//   // ==========================================
//   // OPEN SAVED PROJECT FROM HISTORY
//   // ==========================================
//   const handleProjectOpen = (data) => {
//     setResult(data);
//     setError("");

//     // History view is not treated as
//     // the current active writable session.
//     setActiveSessionId(null);
//     setSessionStatus(null);

//     sessionStorage.removeItem(
//       "active_project_session_id"
//     );

//     sessionStorage.removeItem(
//       "active_project_session_status"
//     );

//     setTimeout(() => {
//       document
//         .getElementById("requirements")
//         ?.scrollIntoView({
//           behavior: "smooth",
//           block: "start",
//         });
//     }, 100);
//   };


//   return (
//     <div
//       className="app-shell"
//       id="page-top"
//     >
//       {/* Background Ambient Effects */}
//       <div className="ambient ambient-one"></div>
//       <div className="ambient ambient-two"></div>


//       {/* =====================================
//           TOP HEADER
//       ====================================== */}
//       <header className="topbar">
//         <div className="brand">
//           <div className="brand-mark">
//             AI
//           </div>

//           <div>
//             <strong>
//               EngineerOS
//             </strong>

//             <span>
//               Multi-Agent Workspace
//             </span>
//           </div>
//         </div>

//         <div className="topbar-status">
//           <span className="live-dot"></span>
//           3 Agents Online
//         </div>
//       </header>


//       {/* =====================================
//           MAIN WORKSPACE
//       ====================================== */}
//       <main className="workspace">

//         {/* HERO SECTION */}
//         <section className="hero">
//           <div className="hero-badge">
//             AI Software Engineering Agent Platform
//           </div>

//           <h1>
//             From product idea to
//             <span>
//               {" "}engineering blueprint.
//             </span>
//           </h1>

//           <p>
//             A multi-agent engineering workspace that
//             analyzes requirements, recommends technologies,
//             and generates a complete software architecture.
//           </p>


//           {/* AGENT STRIP */}
//           <div className="agent-strip">

//             <div className="agent-chip">
//               <span className="agent-chip-index">
//                 01
//               </span>

//               <div>
//                 <strong>
//                   Requirement Agent
//                 </strong>

//                 <small>
//                   Product intelligence
//                 </small>
//               </div>
//             </div>


//             <div className="agent-connector"></div>


//             <div className="agent-chip">
//               <span className="agent-chip-index">
//                 02
//               </span>

//               <div>
//                 <strong>
//                   Technology Agent
//                 </strong>

//                 <small>
//                   Stack intelligence
//                 </small>
//               </div>
//             </div>


//             <div className="agent-connector"></div>


//             <div className="agent-chip">
//               <span className="agent-chip-index">
//                 03
//               </span>

//               <div>
//                 <strong>
//                   Architecture Agent
//                 </strong>

//                 <small>
//                   System intelligence
//                 </small>
//               </div>
//             </div>

//           </div>
//         </section>


//         {/* =====================================
//             PROJECT ANALYZER
//         ====================================== */}
//         <section className="analyzer-panel">
//           <ProjectIdeaForm
//             onAnalyze={handleAnalyze}
//             loading={loading}
//           />
//         </section>


//         {/* =====================================
//             MULTI-AGENT PROGRESS
//         ====================================== */}
//         <AgentProgress
//           loading={loading}
//         />


//         {/* =====================================
//             ERROR MESSAGE
//         ====================================== */}
//         {error && (
//           <div className="error-message">
//             <strong>
//               Operation failed
//             </strong>

//             <span>
//               {error}
//             </span>
//           </div>
//         )}

//         {/* =====================================
//     FAILED SESSION STATUS
// ====================================== */}
// {sessionStatus === "FAILED" &&
//   activeSessionId && (
//     <section className="failed-session-panel">

//       <div className="failed-session-icon">
//         !
//       </div>

//       <div className="failed-session-content">

//         <span className="failed-session-kicker">
//           SESSION FAILURE
//         </span>

//         <h3>
//           Project Session Failed
//         </h3>

//         <p>
//           The AI analysis could not be completed.
//           This session has been locked to prevent
//           additional work from being saved into an
//           inconsistent project state.
//         </p>

//         <div className="failed-session-meta">

//           <div className="failed-session-status">
//             <span className="failed-session-dot"></span>

//             <div>
//               <strong>
//                 FAILED
//               </strong>

//               <small>
//                 Session is no longer writable
//               </small>
//             </div>
//           </div>

//           <div className="failed-session-id">
//             <span>
//               Session
//             </span>

//             <code>
//               {activeSessionId.slice(0, 8)}...
//             </code>
//           </div>

//         </div>

//         <div className="failed-session-note">
//           Enter the project idea again to create
//           a fresh isolated session and retry the
//           analysis.
//         </div>

//       </div>
//     </section>
//   )}


//         {/* =====================================
//             ENGINEERING BLUEPRINT
//         ====================================== */}
//         {result && (
//           <section
//             className="blueprint-section"
//             id="blueprint-top"
//           >

//             {/* BLUEPRINT HEADER */}
//             <div className="blueprint-heading">
//               <div>
//                 <span className="eyebrow">
//                   Analysis Complete
//                 </span>

//                 <h2>
//                   Engineering Blueprint
//                 </h2>

//                 <p>
//                   Generated collaboratively by three
//                   specialized AI agents.
//                 </p>
//               </div>


//               {/* SESSION CONTROLS */}
//               <div className="blueprint-session-controls">

//                 <div className="blueprint-state">
//                   <span className="state-check">
//                     ✓
//                   </span>

//                   Ready
//                 </div>


//                 {activeSessionId && (
//                   <div className="session-control-panel">

//                     <div className="session-status-info">
//                       <span
//                         className={
//                           sessionStatus === "CLOSED"
//                             ? "session-dot session-dot-closed"
//                             : "session-dot"
//                         }
//                       ></span>

//                       <div>
//                         <strong>
//                           {sessionStatus === "CLOSED"
//                             ? "Session Closed"
//                             : "Session Active"}
//                         </strong>

//                         <small>
//                           {activeSessionId.slice(0, 8)}...
//                         </small>
//                       </div>
//                     </div>


//                     <button
//                       type="button"
//                       className="close-session-button"
//                       onClick={handleCloseSession}
//                       disabled={
//                         closingSession ||
//                         sessionStatus === "CLOSED"
//                       }
//                     >
//                       {closingSession
//                         ? "Closing..."
//                         : sessionStatus === "CLOSED"
//                           ? "Closed"
//                           : "Close Session"}
//                     </button>

//                   </div>
//                 )}

//               </div>
//             </div>


//             {/* =====================================
//                 TWO-MODULE RESULT WORKSPACE
//             ====================================== */}
//             <div className="blueprint-workspace">


//               {/* =====================================
//                   LEFT MODULE
//                   Navigation + Recent Projects
//               ====================================== */}
//               <aside className="blueprint-nav-module">

//                 <div className="nav-module-inner">

//                   {/* NAVIGATION HEADER */}
//                   <div className="nav-module-header">
//                     <span className="nav-module-kicker">
//                       BLUEPRINT
//                     </span>

//                     <h3>
//                       Navigation
//                     </h3>

//                     <p>
//                       Jump between AI agent outputs
//                     </p>
//                   </div>


//                   {/* AGENT NAVIGATION */}
//                   <nav className="agent-navigation">

//                     <a href="#requirements">
//                       <span className="nav-agent-number">
//                         01
//                       </span>

//                       <div className="nav-agent-info">
//                         <strong>
//                           Requirements
//                         </strong>

//                         <small>
//                           Product Intelligence
//                         </small>
//                       </div>

//                       <span className="nav-arrow">
//                         →
//                       </span>
//                     </a>


//                     <a href="#technology">
//                       <span className="nav-agent-number">
//                         02
//                       </span>

//                       <div className="nav-agent-info">
//                         <strong>
//                           Technology
//                         </strong>

//                         <small>
//                           Stack Intelligence
//                         </small>
//                       </div>

//                       <span className="nav-arrow">
//                         →
//                       </span>
//                     </a>


//                     <a href="#architecture">
//                       <span className="nav-agent-number">
//                         03
//                       </span>

//                       <div className="nav-agent-info">
//                         <strong>
//                           Architecture
//                         </strong>

//                         <small>
//                           System Intelligence
//                         </small>
//                       </div>

//                       <span className="nav-arrow">
//                         →
//                       </span>
//                     </a>

//                   </nav>


//                   {/* DIVIDER */}
//                   <div className="nav-module-divider"></div>


//                   {/* QUICK ACTIONS */}
//                   <div className="nav-quick-actions">

//                     <a href="#blueprint-top">
//                       <span>
//                         ↑
//                       </span>

//                       Blueprint Top
//                     </a>

//                     <a href="#page-top">
//                       <span>
//                         ⇡
//                       </span>

//                       Page Top
//                     </a>

//                   </div>


//                   {/* AGENT STATUS */}
//                   <div className="nav-agent-status">
//                     <span className="live-dot"></span>

//                     <div>
//                       <strong>
//                         Blueprint Ready
//                       </strong>

//                       <small>
//                         3 agents completed
//                       </small>
//                     </div>
//                   </div>


//                   {/* DIVIDER */}
//                   <div className="nav-module-divider"></div>


//                   {/* =====================================
//                       RECENT PROJECT HISTORY
//                   ====================================== */}
//                   <RecentProjects
//                     onProjectOpen={handleProjectOpen}
//                   />

//                 </div>
//               </aside>


//               {/* =====================================
//                   RIGHT MODULE
//                   AI AGENT OUTPUTS
//               ====================================== */}
//               <div className="agent-output-module">


//                 {/* REQUIREMENTS */}
//                 <section
//                   id="requirements"
//                   className="agent-output-section"
//                 >
//                   <RequirementsCard
//                     requirements={
//                       result.requirements
//                     }
//                   />
//                 </section>


//                 {/* TECHNOLOGY STACK */}
//                 <section
//                   id="technology"
//                   className="agent-output-section"
//                 >
//                   <TechnologyCard
//                     technologyStack={
//                       result.technology_stack
//                     }
//                   />
//                 </section>


//                 {/* ARCHITECTURE */}
//                 <section
//                   id="architecture"
//                   className="agent-output-section"
//                 >
//                   <ArchitectureCard
//                     architecture={
//                       result.architecture
//                     }
//                   />
//                 </section>

//               </div>
//             </div>
//           </section>
//         )}

//       </main>


//       {/* =====================================
//           FOOTER
//       ====================================== */}
//       <footer className="app-footer">

//         <span>
//           AI Software Engineering Agent Platform
//         </span>

//         <span>
//           React · FastAPI · Multi-LLM Architecture
//         </span>

//       </footer>
//     </div>
//   );
// }


// export default App;


// import Login from "./pages/Login";

// function App() {
//   return <Login />;
// }

// export default App;

import { BrowserRouter, Routes, Route } from "react-router-dom";

import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./pages/Dashboard";

function App() {
  return (
    <BrowserRouter>
      <Routes>

        <Route path="/" element={<Login />} />

        <Route path="/login" element={<Login />} />

        <Route path="/register" element={<Register />} />

        <Route path="/dashboard" element={<Dashboard />} />

      </Routes>
    </BrowserRouter>
  );
}

export default App;