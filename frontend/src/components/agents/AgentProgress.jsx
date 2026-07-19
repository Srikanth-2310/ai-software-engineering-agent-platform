import "./AgentProgress.css";

function AgentProgress({ loading }) {
  const agents = [
    {
      id: 1,
      code: "01",
      name: "Requirement Agent",
      role: "Analyzing product requirements",
      progress: 100,
      status: "Completed",
    },
    {
      id: 2,
      code: "02",
      name: "Technology Agent",
      role: "Evaluating technology stack",
      progress: 70,
      status: "Running",
    },
    {
      id: 3,
      code: "03",
      name: "Architecture Agent",
      role: "Designing system architecture",
      progress: 20,
      status: "Waiting",
    },
  ];

  if (!loading) {
    return null;
  }

  return (
    <section className="agent-progress">
      <div className="progress-header">
        <div>
          <span className="eyebrow">AI Pipeline Running</span>
          <h3>Engineering agents are analyzing your project</h3>
        </div>

        <div className="progress-live">
          <span className="live-dot"></span>
          Processing
        </div>
      </div>

      <div className="progress-agent-list">
        {agents.map((agent) => (
          <div className="progress-agent" key={agent.id}>
            <span className="progress-agent-number">
              {agent.code}
            </span>

            <div className="progress-agent-info">
              <strong>{agent.name}</strong>

              <div className="agent-role-header">
                <small>{agent.role}</small>
                <span>{agent.progress}%</span>
              </div>

              <div className="agent-progress-bar">
                <div
                  className="agent-progress-fill"
                  style={{
                    width: `${agent.progress}%`,
                  }}
                ></div>
              </div>
            </div>

            <div className="progress-agent-state">
              {agent.status === "Completed" && (
                <>
                  <span className="status-complete">✔</span>
                  <span className="status-text complete">
                    Completed
                  </span>
                </>
              )}

              {agent.status === "Running" && (
                <>
                  <span className="progress-spinner"></span>
                  <span className="status-text running">
                    Running
                  </span>
                </>
              )}

              {agent.status === "Waiting" && (
                <>
                  <span className="status-waiting"></span>
                  <span className="status-text waiting">
                    Waiting
                  </span>
                </>
              )}
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}

export default AgentProgress;