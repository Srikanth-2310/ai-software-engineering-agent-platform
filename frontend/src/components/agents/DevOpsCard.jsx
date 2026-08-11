import "../../styles/agents/DevOpsCard.css";

function DevOpsCard({ devops }) {
  if (!devops) return null;

  const sections = [
    {
      title: "CI/CD",
      code: "CD",
      description: "Continuous integration and delivery",
      items: devops.ci_cd || [],
    },
    {
      title: "Containerization",
      code: "CT",
      description: "Application containerization",
      items: devops.containerization || [],
    },
    {
      title: "Orchestration",
      code: "OR",
      description: "Container orchestration",
      items: devops.orchestration || [],
    },
    {
      title: "Cloud Platform",
      code: "CL",
      description: "Cloud infrastructure and deployment",
      items: devops.cloud_platform || [],
    },
    {
      title: "Monitoring",
      code: "MN",
      description: "Application and infrastructure monitoring",
      items: devops.monitoring || [],
    },
    {
      title: "Best Practices",
      code: "BP",
      description: "Recommended DevOps practices",
      items: devops.best_practices || [],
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

          <span className="agent-avatar devops-avatar">
            DO
          </span>

          <div>

            <span className="agent-meta">
              Agent 11 · DevOps Intelligence
            </span>

            <h2>
              DevOps Blueprint
            </h2>

            <p>
              Deployment, infrastructure, automation and
              monitoring recommendations for this project.
            </p>

          </div>

        </div>

        <div className="header-stat">

          <strong>
            {totalItems}
          </strong>

          <span>
            ITEMS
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

                    <span className="technology-indicator devops-indicator"></span>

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

export default DevOpsCard;