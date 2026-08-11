import "../../styles/agents/BackendCard.css";

function BackendCard({ backend }) {
  if (!backend) return null;

  const sections = [
    {
      title: "Middleware",
      code: "MW",
      description: "Request processing and backend middleware",
      items: backend.middleware || [],
    },
    {
      title: "Folder Structure",
      code: "FS",
      description: "Recommended backend organization",
      items: backend.folders || [],
    },
    {
      title: "Best Practices",
      code: "BP",
      description: "Backend engineering practices",
      items: backend.best_practices || [],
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

          <span className="agent-avatar backend-avatar">
            BE
          </span>

          <div>

            <span className="agent-meta">
              Agent 08 · Backend Intelligence
            </span>

            <h2>
              Backend Blueprint
            </h2>

            <p>
              Backend framework, architecture and service
              design recommended for this project.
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


        {/* ================= CORE BACKEND ================= */}

        <div className="backend-core-grid">

          <section className="technology-category">

            <div className="technology-category-head">

              <span className="category-symbol">
                FW
              </span>

              <div>
                <h3>
                  Framework
                </h3>

                <p>
                  Recommended backend framework
                </p>
              </div>

            </div>

            <div className="technology-items">

              <div className="technology-chip">

                <span className="technology-indicator backend-indicator"></span>

                {backend.framework}

              </div>

            </div>

          </section>


          <section className="technology-category">

            <div className="technology-category-head">

              <span className="category-symbol">
                AP
              </span>

              <div>
                <h3>
                  Architecture Pattern
                </h3>

                <p>
                  Backend application architecture
                </p>
              </div>

            </div>

            <div className="technology-items">

              <div className="technology-chip">

                <span className="technology-indicator backend-indicator"></span>

                {backend.architecture_pattern}

              </div>

            </div>

          </section>


          <section className="technology-category">

            <div className="technology-category-head">

              <span className="category-symbol">
                AU
              </span>

              <div>
                <h3>
                  Authentication
                </h3>

                <p>
                  Backend authentication strategy
                </p>
              </div>

            </div>

            <div className="technology-items">

              <div className="technology-chip">

                <span className="technology-indicator backend-indicator"></span>

                {backend.authentication}

              </div>

            </div>

          </section>


          <section className="technology-category">

            <div className="technology-category-head">

              <span className="category-symbol">
                ORM
              </span>

              <div>
                <h3>
                  Database ORM
                </h3>

                <p>
                  Database interaction layer
                </p>
              </div>

            </div>

            <div className="technology-items">

              <div className="technology-chip">

                <span className="technology-indicator backend-indicator"></span>

                {backend.database_orm}

              </div>

            </div>

          </section>

        </div>


        {/* ================= BACKEND SECTIONS ================= */}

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

                    <span className="technology-indicator backend-indicator"></span>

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

export default BackendCard;