function ArchitectureCard({ architecture }) {
  const layers = [
    {
      number: "01",
      code: "UI",
      title: "Frontend Layer",
      description: "User experience and presentation",
      items: architecture.frontend_layer,
    },
    {
      number: "02",
      code: "API",
      title: "Backend Layer",
      description: "Business logic and application services",
      items: architecture.backend_layer,
    },
    {
      number: "03",
      code: "DB",
      title: "Database Layer",
      description: "Persistence and data management",
      items: architecture.database_layer,
    },
    {
      number: "04",
      code: "AI",
      title: "AI Layer",
      description: "Intelligence and model capabilities",
      items: architecture.ai_layer,
    },
    {
      number: "05",
      code: "OPS",
      title: "Deployment Layer",
      description: "Production infrastructure and delivery",
      items: architecture.deployment_layer,
    },
  ];

  return (
    <article className="workspace-card architecture-workspace">
      <div className="workspace-card-header">
        <div className="workspace-agent">
          <div className="agent-avatar architecture-avatar">
            A
          </div>

          <div>
            <span className="agent-meta">
              Agent 03 · System Intelligence
            </span>
            <h2>Architecture Blueprint</h2>
            <p>
              Layered view of system responsibilities and technology
              boundaries.
            </p>
          </div>
        </div>

        <div className="architecture-style-badge">
          <small>ARCHITECTURE STYLE</small>
          <strong>{architecture.architecture_style}</strong>
        </div>
      </div>

      <div className="workspace-card-body">
        <div className="architecture-canvas">
          <div className="canvas-grid"></div>

          <div className="architecture-flow">
            {layers.map((layer, index) => (
              <div className="layer-wrapper" key={layer.title}>
                <section className="architecture-layer">
                  <div className="layer-number">
                    {layer.number}
                  </div>

                  <div className="layer-symbol">
                    {layer.code}
                  </div>

                  <div className="layer-information">
                    <span>{layer.description}</span>
                    <h3>{layer.title}</h3>

                    <div className="layer-technologies">
                      {layer.items.map((item, itemIndex) => (
                        <span key={itemIndex}>
                          {item}
                        </span>
                      ))}
                    </div>
                  </div>

                  <div className="layer-state">
                    <span></span>
                    Active
                  </div>
                </section>

                {index < layers.length - 1 && (
                  <div className="flow-connector">
                    <span></span>
                    <small>DATA FLOW</small>
                    <span></span>
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      </div>
    </article>
  );
}

export default ArchitectureCard;