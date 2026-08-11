import "../../styles/agents/DatabaseCard.css";

function DatabaseCard({ database }) {
  if (!database) return null;

  const sections = [
    {
      title: "Tables",
      code: "TB",
      description: "Database tables",
      items: database.tables || [],
    },
    {
      title: "Primary Keys",
      code: "PK",
      description: "Unique identifiers",
      items: database.primary_keys || [],
    },
    {
      title: "Foreign Keys",
      code: "FK",
      description: "Relationships between tables",
      items: database.foreign_keys || [],
    },
    {
      title: "Relationships",
      code: "RL",
      description: "Entity relationships",
      items: database.relationships || [],
    },
    {
      title: "Indexes",
      code: "IX",
      description: "Performance optimization",
      items: database.indexes || [],
    },
  ];

  const totalItems = sections.reduce(
    (total, section) => total + section.items.length,
    0
  );

  return (
    <article className="workspace-card">

      {/* ================= HEADER ================= */}

      <div className="workspace-card-header">

        <div className="workspace-agent">

          <span className="agent-avatar database-avatar">
            D
          </span>

          <div>

            <span className="agent-meta">
              Agent 04 · Data Intelligence
            </span>

            <h2>
              Database Blueprint
            </h2>

            <p>
              Database schema, relationships and storage design
              recommended for this project.
            </p>

          </div>

        </div>

        <div className="header-stat">

          <strong>
            {totalItems}
          </strong>

          <span>
            Objects
          </span>

        </div>

      </div>


      {/* ================= BODY ================= */}

      <div className="workspace-card-body">

        <div className="technology-matrix">

          {sections.map((section) => (

            <section
              className="technology-category"
              key={section.title}
            >

              <div className="technology-category-head">

                <span className="category-symbol">
                  {section.code}
                </span>

                <div>

                  <h3>
                    {section.title}
                  </h3>

                  <p>
                    {section.description}
                  </p>

                </div>

                <span className="category-count">
                  {section.items.length}
                </span>

              </div>


              <div className="technology-items">

                {section.items.map((item, index) => (

                  <div
                    className="technology-chip"
                    key={index}
                  >

                    <span className="technology-indicator"></span>

                    {item}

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

export default DatabaseCard;