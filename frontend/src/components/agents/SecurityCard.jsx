import "../../styles/agents/SecurityCard.css";

function SecurityCard({ security }) {
  if (!security) return null;

  const sections = [
    {
      title: "Authentication",
      code: "AU",
      description: "Identity verification and access",
      items: security.authentication || [],
    },
    {
      title: "Authorization",
      code: "AZ",
      description: "Permissions and access control",
      items: security.authorization || [],
    },
    {
      title: "Security Measures",
      code: "SM",
      description: "Application security controls",
      items: security.security_measures || [],
    },
    {
      title: "Security Tools",
      code: "TL",
      description: "Security tools and technologies",
      items: security.security_tools || [],
    },
    {
      title: "Best Practices",
      code: "BP",
      description: "Recommended security practices",
      items: security.best_practices || [],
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

          <span className="agent-avatar security-avatar">
            SC
          </span>

          <div>

            <span className="agent-meta">
              Agent 10 · Security Intelligence
            </span>

            <h2>
              Security Blueprint
            </h2>

            <p>
              Authentication, authorization and security controls
              recommended for this project.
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

                    <span className="technology-indicator security-indicator"></span>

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

export default SecurityCard;