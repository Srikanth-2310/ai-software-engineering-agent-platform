function RequirementsCard({ requirements }) {
  const metrics = [
    {
      value: requirements.actors.length,
      label: "Actors",
      code: "AC",
    },
    {
      value: requirements.modules.length,
      label: "Modules",
      code: "MO",
    },
    {
      value: requirements.functional_requirements.length,
      label: "Functional",
      code: "FR",
    },
    {
      value: requirements.non_functional_requirements.length,
      label: "Quality",
      code: "NFR",
    },
  ];

  return (
    <article className="workspace-card requirements-workspace">
      <div className="workspace-card-header">
        <div className="workspace-agent">
          <div className="agent-avatar requirement-avatar">
            R
          </div>

          <div>
            <span className="agent-meta">
              Agent 01 · Product Intelligence
            </span>
            <h2>Requirements Intelligence</h2>
            <p>
              Actors, system capabilities and quality expectations extracted
              from the project brief.
            </p>
          </div>
        </div>

        <span className="complete-pill">
          <span>✓</span>
          Completed
        </span>
      </div>

      <div className="workspace-card-body">
        <div className="project-identity">
          <span>ANALYZED PRODUCT</span>
          <h3>{requirements.project_name}</h3>
        </div>

        <div className="metric-grid">
          {metrics.map((metric) => (
            <div className="metric-card" key={metric.label}>
              <div className="metric-code">
                {metric.code}
              </div>

              <div>
                <strong>{metric.value}</strong>
                <span>{metric.label}</span>
              </div>
            </div>
          ))}
        </div>

        <div className="intelligence-grid">
          <section className="intelligence-panel">
            <div className="panel-heading">
              <div>
                <span className="panel-kicker">
                  Stakeholders
                </span>
                <h3>System Actors</h3>
              </div>

              <span className="panel-count">
                {requirements.actors.length}
              </span>
            </div>

            <div className="actor-list">
              {requirements.actors.map((actor, index) => (
                <div className="actor-card" key={index}>
                  <span className="actor-avatar">
                    {actor.charAt(0).toUpperCase()}
                  </span>

                  <div>
                    <small>
                      ACTOR {String(index + 1).padStart(2, "0")}
                    </small>
                    <strong>{actor}</strong>
                  </div>
                </div>
              ))}
            </div>
          </section>

          <section className="intelligence-panel">
            <div className="panel-heading">
              <div>
                <span className="panel-kicker">
                  Capabilities
                </span>
                <h3>Core Modules</h3>
              </div>

              <span className="panel-count">
                {requirements.modules.length}
              </span>
            </div>

            <div className="module-list">
              {requirements.modules.map((module, index) => (
                <div className="module-card" key={index}>
                  <span className="module-number">
                    {String(index + 1).padStart(2, "0")}
                  </span>

                  <span>{module}</span>
                </div>
              ))}
            </div>
          </section>
        </div>

        <section className="requirement-section">
          <div className="panel-heading">
            <div>
              <span className="panel-kicker">
                System Behaviour
              </span>
              <h3>Functional Requirements</h3>
            </div>

            <span className="panel-count">
              {requirements.functional_requirements.length}
            </span>
          </div>

          <div className="requirement-table">
            {requirements.functional_requirements.map(
              (requirement, index) => (
                <div className="requirement-entry" key={index}>
                  <span className="requirement-code functional-code">
                    FR-{String(index + 1).padStart(2, "0")}
                  </span>

                  <p>{requirement}</p>

                  <span className="requirement-status">
                    Defined
                  </span>
                </div>
              )
            )}
          </div>
        </section>

        <section className="requirement-section">
          <div className="panel-heading">
            <div>
              <span className="panel-kicker">
                Quality Attributes
              </span>
              <h3>Non-Functional Requirements</h3>
            </div>

            <span className="panel-count">
              {requirements.non_functional_requirements.length}
            </span>
          </div>

          <div className="requirement-table">
            {requirements.non_functional_requirements.map(
              (requirement, index) => (
                <div className="requirement-entry" key={index}>
                  <span className="requirement-code quality-code">
                    NFR-{String(index + 1).padStart(2, "0")}
                  </span>

                  <p>{requirement}</p>

                  <span className="requirement-status quality-status">
                    Quality
                  </span>
                </div>
              )
            )}
          </div>
        </section>
      </div>
    </article>
  );
}

export default RequirementsCard;