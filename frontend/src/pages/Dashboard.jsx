import { useEffect, useState } from "react";
import { useLocation } from "react-router-dom";

import Sidebar from "../components/dashboard/Sidebar";
import ProjectIdeaForm from "../components/dashboard/ProjectIdeaForm";
// import RecentProjects from "../components/dashboard/RecentProjects";

import AgentProgress from "../components/agents/AgentProgress";
import RequirementsCard from "../components/agents/RequirementsCard";
import TechnologyCard from "../components/agents/TechnologyCard";
import ArchitectureCard from "../components/agents/ArchitectureCard";
import DatabaseCard from "../components/agents/DatabaseCard";
import ApiCard from "../components/agents/ApiCard";
import UiCard from "../components/agents/UiCard";
import FrontendCard from "../components/agents/FrontendCard";
import BackendCard from "../components/agents/BackendCard";
import TestingCard from "../components/agents/TestingCard";
import SecurityCard from "../components/agents/SecurityCard";
import DevOpsCard from "../components/agents/DevOpsCard";

import { exportBlueprintAsPDF } from "../utils/exportPdf";


import {
  createProjectSession,
  analyzeProject,
  closeProjectSession,
  getProjectSession,
} from "../services/api";

import "../App.css";


function Dashboard() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const [activeSessionId, setActiveSessionId] =
    useState(() => {
      return sessionStorage.getItem(
        "active_project_session_id"
      );
    });

  const [sessionStatus, setSessionStatus] =
    useState(() => {
      return sessionStorage.getItem(
        "active_project_session_status"
      ) || null;
    });

  const [closingSession, setClosingSession] =
    useState(false);

  const location = useLocation();


  // ==========================================
  // ANALYZE NEW PROJECT
  // ==========================================
  const handleAnalyze = async (idea) => {
  setLoading(true);
  setError("");
  setResult(null);

  // Keep the newly created session ID available
  // even if /analyze fails later.
  let newSessionId = null;

  try {
    // --------------------------------------
    // STEP 1: CREATE A NEW PROJECT SESSION
    // --------------------------------------
    const sessionData =
      await createProjectSession(idea);

    newSessionId =
      sessionData.session_id;

    // --------------------------------------
    // STEP 2: STORE ACTIVE SESSION
    // --------------------------------------
    setActiveSessionId(newSessionId);
    setSessionStatus(sessionData.status);

    sessionStorage.setItem(
      "active_project_session_id",
      newSessionId
    );

    sessionStorage.setItem(
      "active_project_session_status",
      sessionData.status
    );

    // --------------------------------------
    // STEP 3: ANALYZE INSIDE THAT SESSION
    // --------------------------------------
    const data = await analyzeProject(
      idea,
      newSessionId
    );


    // console.log("🔥 FULL AI RESULT:", data);

    // --------------------------------------
    // STEP 4: SHOW BLUEPRINT
    // --------------------------------------
    setResult(data);

    setTimeout(() => {
      document
        .getElementById("blueprint-top")
        ?.scrollIntoView({
          behavior: "smooth",
          block: "start",
        });
    }, 100);

  } catch (err) {
    console.error(err);

    const backendMessage =
      err?.response?.data?.detail;

    // --------------------------------------
    // STEP 5: SYNCHRONIZE SESSION STATUS
    // --------------------------------------
    // If session creation succeeded but
    // analysis failed, ask backend for the
    // authoritative latest status.
    if (newSessionId) {
      try {
        const latestSession =
          await getProjectSession(
            newSessionId
          );

        setSessionStatus(
          latestSession.status
        );

        sessionStorage.setItem(
          "active_project_session_status",
          latestSession.status
        );

      } catch (syncError) {
        console.error(
          "Failed to synchronize session status:",
          syncError
        );
      }
    }

    // --------------------------------------
    // STEP 6: SHOW ORIGINAL ERROR
    // --------------------------------------
    setError(
      backendMessage ||
      "Failed to analyze project. Please try again."
    );

  } finally {
    setLoading(false);
  }
};


  // ==========================================
  // CLOSE ACTIVE PROJECT SESSION
  // ==========================================
  const handleCloseSession = async () => {
    if (!activeSessionId) {
      setError(
        "No active project session was found."
      );
      return;
    }

    setClosingSession(true);
    setError("");

    try {
      const closedSession =
        await closeProjectSession(
          activeSessionId
        );

      setSessionStatus(
        closedSession.status
      );

      sessionStorage.setItem(
        "active_project_session_status",
        closedSession.status
      );

    } catch (err) {
      console.error(err);

      const backendMessage =
        err?.response?.data?.detail;

      setError(
        backendMessage ||
        "Failed to close project session."
      );
    } finally {
      setClosingSession(false);
    }
  };


  // ==========================================
  // OPEN SAVED PROJECT FROM HISTORY
  // ==========================================
  // const handleProjectOpen = (data) => {
  //   setResult(data);
  const handleProjectOpen = (data) => {

  console.log("🔥 HISTORY BLUEPRINT:", data);

  console.log("UI:", data?.ui);
  console.log("FRONTEND:", data?.frontend);
  console.log("BACKEND:", data?.backend);
  console.log("TESTING:", data?.testing);
  console.log("SECURITY:", data?.security);
  console.log("DEVOPS:", data?.devops);

  setResult(data);
    setError("");

    // History view is not treated as
    // the current active writable session.
    setActiveSessionId(null);
    setSessionStatus(null);

    sessionStorage.removeItem(
      "active_project_session_id"
    );

    sessionStorage.removeItem(
      "active_project_session_status"
    );

    setTimeout(() => {
      document
        .getElementById("requirements")
        ?.scrollIntoView({
          behavior: "smooth",
          block: "start",
        });
    }, 100);
  };

// ==========================================
// LOAD BLUEPRINT FROM HISTORY
// ==========================================
useEffect(() => {

  if (location.state?.analysis) {

    handleProjectOpen(location.state.analysis);

    // Clear navigation state so refreshing
    // the page doesn't reload it again.
    window.history.replaceState({}, document.title);

  }

}, [location.state]);



  return (

    <>
    <Sidebar />

    {/* Existing Dashboard Content */}

    <div
      className="app-shell"
      id="page-top"
    >
      {/* Background Ambient Effects */}
      <div className="ambient ambient-one"></div>
      <div className="ambient ambient-two"></div>


      {/* =====================================
          TOP HEADER
      ====================================== */}
      <header className="topbar">
        <div className="brand">
          <div className="brand-mark">
            AI
          </div>

          <div>
            <strong>
              EngineerOS
            </strong>

            <span>
              Multi-Agent Workspace
            </span>
          </div>
        </div>

        <div className="topbar-status">
          <span className="live-dot"></span>
          11 AI Agents Online
        </div>
      </header>


      {/* =====================================
          MAIN WORKSPACE
      ====================================== */}
      <main className="workspace">

        {/* HERO SECTION */}
        <section className="hero">
          <div className="hero-badge">
            AI Software Engineering Agent Platform
          </div>

          <h1>
            From product idea to
            <span>
              {" "}engineering blueprint.
            </span>
          </h1>

          <p>
            A multi-agent engineering workspace that
            analyzes requirements, recommends technologies,
            and generates a complete software architecture.
          </p>


          {/* AGENT STRIP */}
          <div className="agent-strip">

            <div className="agent-chip">
              <span className="agent-chip-index">
                01
              </span>

              <div>
                <strong>
                  Requirement Agent
                </strong>

                <small>
                  Product intelligence
                </small>
              </div>
            </div>


            <div className="agent-connector"></div>


            <div className="agent-chip">
              <span className="agent-chip-index">
                02
              </span>

              <div>
                <strong>
                  Technology Agent
                </strong>

                <small>
                  Stack intelligence
                </small>
              </div>
            </div>


            <div className="agent-connector"></div>


            <div className="agent-chip">
              <span className="agent-chip-index">
                03
              </span>

              <div>
                <strong>
                  Architecture Agent
                </strong>

                <small>
                  System intelligence
                </small>
              </div>
            </div>

            <div className="agent-connector"></div>

          <div className="agent-chip">
            <span className="agent-chip-index">
              04
            </span>
                
            <div>
              <strong>
                Database Agent
              </strong>
                
              <small>
                Database Intelligence
              </small>
            </div>
          </div>

          </div>
        </section>

        {/* =====================================
            PROJECT ANALYZER
        ====================================== */}
        <section className="analyzer-panel">
          <ProjectIdeaForm
            onAnalyze={handleAnalyze}
            loading={loading}
          />
        </section>


        {/* =====================================
            MULTI-AGENT PROGRESS
        ====================================== */}
        <AgentProgress
          loading={loading}
        />


        {/* =====================================
            ERROR MESSAGE
        ====================================== */}
        {error && (
          <div className="error-message">
            <strong>
              Operation failed
            </strong>

            <span>
              {error}
            </span>
          </div>
        )}

        {/* =====================================
    FAILED SESSION STATUS
====================================== */}
{sessionStatus === "FAILED" &&
  activeSessionId && (
    <section className="failed-session-panel">

      <div className="failed-session-icon">
        !
      </div>

      <div className="failed-session-content">

        <span className="failed-session-kicker">
          SESSION FAILURE
        </span>

        <h3>
          Project Session Failed
        </h3>

        <p>
          The AI analysis could not be completed.
          This session has been locked to prevent
          additional work from being saved into an
          inconsistent project state.
        </p>

        <div className="failed-session-meta">

          <div className="failed-session-status">
            <span className="failed-session-dot"></span>

            <div>
              <strong>
                FAILED
              </strong>

              <small>
                Session is no longer writable
              </small>
            </div>
          </div>

          <div className="failed-session-id">
            <span>
              Session
            </span>

            <code>
              {activeSessionId.slice(0, 8)}...
            </code>
          </div>

        </div>

        <div className="failed-session-note">
          Enter the project idea again to create
          a fresh isolated session and retry the
          analysis.
        </div>

      </div>
    </section>
  )}


        {/* =====================================
            ENGINEERING BLUEPRINT
        ====================================== */}
        {result && (
          <section
            className="blueprint-section"
            id="blueprint-top"
          >

            {/* BLUEPRINT HEADER */}
            <div className="blueprint-heading">
              <div>
                <span className="eyebrow">
                  Analysis Complete
                </span>

                <h2>
                  Engineering Blueprint
                </h2>

                <p>
                  Generated collaboratively by eleven
                  specialized AI agents.
                </p>
              </div>


              {/* SESSION CONTROLS */}
              <div className="blueprint-session-controls">

                <div className="blueprint-state">
                  <span className="state-check">
                    ✓
                  </span>

                  Ready
                </div>


                {activeSessionId && (
                  <div className="session-control-panel">

                    <div className="session-status-info">
                      <span
                        className={
                          sessionStatus === "CLOSED"
                            ? "session-dot session-dot-closed"
                            : "session-dot"
                        }
                      ></span>

                      <div>
                        <strong>
                          {sessionStatus === "CLOSED"
                            ? "Session Closed"
                            : "Session Active"}
                        </strong>

                        <small>
                          {activeSessionId.slice(0, 8)}...
                        </small>
                      </div>
                    </div>


                    <button
                      type="button"
                      className="close-session-button"
                      onClick={handleCloseSession}
                      disabled={
                        closingSession ||
                        sessionStatus === "CLOSED"
                      }
                    >
                      {closingSession
                        ? "Closing..."
                        : sessionStatus === "CLOSED"
                          ? "Closed"
                          : "Close Session"}
                    </button>

                  </div>
                )}

                <button
                  type="button"
                  className="download-pdf-button"
                  onClick={() => exportBlueprintAsPDF(result)}
                  >
                  📄 Download PDF
                </button>

              </div>
            </div>


            {/* =====================================
                TWO-MODULE RESULT WORKSPACE
            ====================================== */}
            <div className="blueprint-workspace">


              {/* =====================================
                  LEFT MODULE
                  Navigation + Recent Projects
              ====================================== */}
              <aside className="blueprint-nav-module">

                <div className="nav-module-inner">

                  {/* NAVIGATION HEADER */}
                  <div className="nav-module-header">
                    <span className="nav-module-kicker">
                      BLUEPRINT
                    </span>

                    <h3>
                      Navigation
                    </h3>

                    <p>
                      Jump between AI agent outputs
                    </p>
                  </div>


                  {/* AGENT NAVIGATION */}
                  <nav className="agent-navigation">

                    <a href="#requirements">
                      <span className="nav-agent-number">
                        01
                      </span>

                      <div className="nav-agent-info">
                        <strong>
                          Requirements
                        </strong>

                        <small>
                          Product Intelligence
                        </small>
                      </div>

                      <span className="nav-arrow">
                        →
                      </span>
                    </a>


                    <a href="#technology">
                      <span className="nav-agent-number">
                        02
                      </span>

                      <div className="nav-agent-info">
                        <strong>
                          Technology
                        </strong>

                        <small>
                          Stack Intelligence
                        </small>
                      </div>

                      <span className="nav-arrow">
                        →
                      </span>
                    </a>


                    <a href="#architecture">
                      <span className="nav-agent-number">
                        03
                      </span>

                      <div className="nav-agent-info">
                        <strong>
                          Architecture
                        </strong>

                        <small>
                          System Intelligence
                        </small>
                      </div>

                      <span className="nav-arrow">
                        →
                      </span>
                    </a>

                    <a href="#database">
                      <span className="nav-agent-number">
                        04
                      </span>

                      <div className="nav-agent-info">
                        <strong>
                          Database
                        </strong>

                        <small>
                          Database Intelligence
                        </small>
                      </div>

                      <span className="nav-arrow">
                        →
                      </span>
                    </a>

                    <a href="#api">
                      <span className="nav-agent-number">
                        05
                      </span>
                                  
                      <div className="nav-agent-info">
                        <strong>
                          API
                        </strong>
                                  
                        <small>
                          REST API Design
                        </small>
                      </div>
                                  
                      <span className="nav-arrow">
                        →
                      </span>
                    </a>

                    <a href="#ui">
                      <span className="nav-agent-number">
                        06
                      </span>

                      <div className="nav-agent-info">
                        <strong>
                          UI
                        </strong>

                        <small>
                          UI Design
                        </small>
                      </div>

                      <span className="nav-arrow">
                        →
                      </span>
                    </a>

                    <a href="#frontend">
                      <span className="nav-agent-number">
                        07
                      </span>

                      <div className="nav-agent-info">
                        <strong>
                          Frontend
                        </strong>

                        <small>
                          Frontend Development
                        </small>
                      </div>

                      <span className="nav-arrow">→</span>
                    </a>

                    <a href="#backend">
                      <span className="nav-agent-number">
                        08
                      </span>

                      <div className="nav-agent-info">
                        <strong>
                          Backend
                        </strong>

                        <small>
                          Backend Development
                        </small>
                      </div>

                      <span className="nav-arrow">
                        →
                      </span>
                    </a>

                    <a href="#testing">
                      <span className="nav-agent-number">
                        09
                      </span>

                      <div className="nav-agent-info">
                        <strong>
                          Testing
                        </strong>

                        <small>
                          Testing Strategy
                        </small>
                      </div>

                      <span className="nav-arrow">→</span>
                    </a>

                    <a href="#security">
                      <span className="nav-agent-number">
                        10
                      </span>
                                  
                      <div className="nav-agent-info">
                        <strong>
                          Security
                        </strong>

                        <small>
                          Application Security
                        </small>
                      </div>
                                  
                      <span className="nav-arrow">
                        →
                      </span>
                    </a>

                    <a href="#devops">
                      <span className="nav-agent-number">
                        11
                      </span>

                      <div className="nav-agent-info">
                        <strong>
                          DevOps
                        </strong>

                        <small>
                          Deployment & CI/CD
                        </small>
                       </div>

                       <span className="nav-arrow">
                        →
                      </span>
                      </a>

                  </nav>


                  {/* DIVIDER */}
                  <div className="nav-module-divider"></div>


                  {/* QUICK ACTIONS */}
                  <div className="nav-quick-actions">

                    <a href="#blueprint-top">
                      <span>
                        ↑
                      </span>

                      Blueprint Top
                    </a>

                    <a href="#page-top">
                      <span>
                        ⇡
                      </span>

                      Page Top
                    </a>

                  </div>


                  {/* AGENT STATUS */}
                  <div className="nav-agent-status">
                    <span className="live-dot"></span>

                    <div>
                      <strong>
                        Blueprint Ready
                      </strong>

                      <small>
                        11 agents completed
                      </small>
                    </div>
                  </div>


                  {/* DIVIDER */}
                  <div className="nav-module-divider"></div>


                  {/* =====================================
                      RECENT PROJECT HISTORY
                  ====================================== */}
                  {/* <RecentProjects
                    onProjectOpen={handleProjectOpen}
                  /> */}

                </div>
              </aside>


              {/* =====================================
                  RIGHT MODULE
                  AI AGENT OUTPUTS
              ====================================== */}
              <div className="agent-output-module">


                {/* REQUIREMENTS */}
                <section
                  id="requirements"
                  className="agent-output-section"
                >
                  <RequirementsCard
                    requirements={
                      result.requirements
                    }
                  />
                </section>


                {/* TECHNOLOGY STACK */}
                <section
                  id="technology"
                  className="agent-output-section"
                >
                  <TechnologyCard
                    technologyStack={
                      result.technology_stack
                    }
                  />
                </section>


                {/* ARCHITECTURE */}
                <section
                  id="architecture"
                  className="agent-output-section"
                >
                  <ArchitectureCard
                    architecture={
                      result.architecture
                    }
                  />
                </section>

                {/* DATABASE */}
                <section
                  id="database"
                  className="agent-output-section"
                >
                  <DatabaseCard
                    database={result.database}
                  />
                </section>

                {/*Api Card */}
                <section
                  id="api"
                  className="agent-output-section"
                >
                  <ApiCard
                    api={result.api}
                  />
                </section>

                {/* UI */}
                <section
                  id="ui"
                  className="agent-output-section"
                >
                  <UiCard
                    ui={result.ui}
                  />
                </section>

                {/* FRONTEND */}
                <section
                  id="frontend"
                  className="agent-output-section"
                >
                  <FrontendCard
                    frontend={result.frontend}
                  />
                </section>

                {/* BACKEND */}
                <section
                  id="backend"
                  className="agent-output-section"
                >
                  <BackendCard
                    backend={result.backend}
                  />
                </section>

                {/* TESTING */}
                <section
                  id="testing"
                  className="agent-output-section"
                >
                  <TestingCard
                    testing={result.testing}
                  />
                </section>

                {/* SECURITY */}
                <section
                  id="security"
                  className="agent-output-section"
                >
                  <SecurityCard
                    security={result.security}
                  />
                </section>

                {/* DEVOPS */}
                <section
                  id="devops"
                  className="agent-output-section"
                >
                  <DevOpsCard
                    devops={result.devops}
                  />
                </section>

              </div>
            </div>
          </section>
        )}

      </main>


      {/* =====================================
          FOOTER
      ====================================== */}
      <footer className="app-footer">

        <span>
          AI Software Engineering Agent Platform
        </span>

        <span>
          React · FastAPI · Multi-LLM Architecture
        </span>

      </footer>
    </div>

  </>

  );
}


export default Dashboard;