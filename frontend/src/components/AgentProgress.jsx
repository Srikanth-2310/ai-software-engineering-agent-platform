function AgentProgress({ loading }) {
  const agents = [
    {
      id: 1,
      code: "01",
      name: "Requirement Agent",
      role: "Analyzing product requirements",
    },
    {
      id: 2,
      code: "02",
      name: "Technology Agent",
      role: "Evaluating technology stack",
    },
    {
      id: 3,
      code: "03",
      name: "Architecture Agent",
      role: "Designing system architecture",
    },
  ];

  if (!loading) {
    return null;
  }

  return (
    <section className="agent-progress">
      <div className="progress-header">
        <div>
          <span className="eyebrow">
            AI Pipeline Running
          </span>

          <h3>Engineering agents are analyzing your project</h3>
        </div>

        <div className="progress-live">
          <span className="live-dot"></span>
          Processing
        </div>
      </div>

      <div className="progress-agent-list">
        {agents.map((agent) => (
          <div
            className="progress-agent"
            key={agent.id}
          >
            <span className="progress-agent-number">
              {agent.code}
            </span>

            <div className="progress-agent-info">
              <strong>{agent.name}</strong>
              <small>{agent.role}</small>
            </div>

            <div className="progress-agent-state">
              <span className="progress-spinner"></span>
              Analyzing
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}

export default AgentProgress;