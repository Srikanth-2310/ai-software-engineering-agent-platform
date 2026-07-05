function TechnologyCard({ technologyStack }) {
  const categories = [
    {
      title: "Frontend",
      code: "FE",
      description: "Client experience and interface layer",
      items: technologyStack.frontend,
    },
    {
      title: "Backend",
      code: "BE",
      description: "Application services and API layer",
      items: technologyStack.backend,
    },
    {
      title: "Database",
      code: "DB",
      description: "Persistent data and storage layer",
      items: technologyStack.database,
    },
    {
      title: "Engineering Tools",
      code: "TL",
      description: "Runtime and development infrastructure",
      items: technologyStack.tools,
    },
    {
      title: "Deployment",
      code: "DP",
      description: "Cloud delivery and production runtime",
      items: technologyStack.deployment,
    },
  ];

  const totalTechnologies = categories.reduce(
    (total, category) => total + category.items.length,
    0
  );

  return (
    <article className="workspace-card technology-workspace">
      <div className="workspace-card-header">
        <div className="workspace-agent">
          <div className="agent-avatar technology-avatar">
            T
          </div>

          <div>
            <span className="agent-meta">
              Agent 02 · Stack Intelligence
            </span>
            <h2>Technology Blueprint</h2>
            <p>
              Recommended technologies across application, data,
              infrastructure and delivery layers.
            </p>
          </div>
        </div>

        <div className="header-stat">
          <strong>{totalTechnologies}</strong>
          <span>Technologies</span>
        </div>
      </div>

      <div className="workspace-card-body">
        <div className="technology-matrix">
          {categories.map((category) => (
            <section
              className="technology-category"
              key={category.title}
            >
              <div className="technology-category-head">
                <span className="category-symbol">
                  {category.code}
                </span>

                <div>
                  <h3>{category.title}</h3>
                  <p>{category.description}</p>
                </div>

                <span className="category-count">
                  {category.items.length}
                </span>
              </div>

              <div className="technology-items">
                {category.items.map((technology, index) => (
                  <div
                    className="technology-chip"
                    key={index}
                  >
                    <span className="technology-indicator"></span>
                    {technology}
                  </div>
                ))}
              </div>
            </section>
          ))}
        </div>
      </div>
    </article>
  );
}

export default TechnologyCard;