import { useState } from "react";

import ProjectIdeaForm from "./components/ProjectIdeaForm";
import AgentProgress from "./components/AgentProgress";
import RecentProjects from "./components/RecentProjects";
import RequirementsCard from "./components/RequirementsCard";
import TechnologyCard from "./components/TechnologyCard";
import ArchitectureCard from "./components/ArchitectureCard";

import { analyzeProject } from "./services/api";

import "./App.css";


function App() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");


  // ==========================================
  // ANALYZE NEW PROJECT
  // ==========================================
  const handleAnalyze = async (idea) => {
    setLoading(true);
    setError("");
    setResult(null);

    try {
      const data = await analyzeProject(idea);

      setResult(data);
    } catch (err) {
      console.error(err);

      setError(
        "Failed to analyze project. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };


  // ==========================================
  // OPEN SAVED PROJECT FROM HISTORY
  // ==========================================
  const handleProjectOpen = (data) => {
    setResult(data);
    setError("");

    setTimeout(() => {
      document
        .getElementById("requirements")
        ?.scrollIntoView({
          behavior: "smooth",
          block: "start",
        });
    }, 100);
  };


  return (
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
          3 Agents Online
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
              Analysis failed
            </strong>

            <span>
              {error}
            </span>
          </div>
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
                  Generated collaboratively by three
                  specialized AI agents.
                </p>
              </div>

              <div className="blueprint-state">
                <span className="state-check">
                  ✓
                </span>

                Ready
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
                        3 agents completed
                      </small>
                    </div>
                  </div>


                  {/* DIVIDER */}
                  <div className="nav-module-divider"></div>


                  {/* =====================================
                      RECENT PROJECT HISTORY
                  ====================================== */}
                  <RecentProjects
                    onProjectOpen={handleProjectOpen}
                  />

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
  );
}


export default App;