import "../../styles/agents/FrontendCard.css";

function FrontendCard({ frontend }) {
  if (!frontend) return null;

  const sections = [
    {
      title: "Styling",
      code: "ST",
      description: "Frontend styling and visual system",
      items: frontend.styling || [],
    },
    {
      title: "Folder Structure",
      code: "FS",
      description: "Recommended frontend organization",
      items: frontend.folder_structure || [],
    },
    {
      title: "Libraries",
      code: "LB",
      description: "Recommended frontend libraries",
      items: frontend.libraries || [],
    },
    {
      title: "Best Practices",
      code: "BP",
      description: "Frontend engineering practices",
      items: frontend.best_practices || [],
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

          <span className="agent-avatar frontend-avatar">
            FE
          </span>

          <div>

            <span className="agent-meta">
              Agent 07 · Frontend Intelligence
            </span>

            <h2>
              Frontend Blueprint
            </h2>

            <p>
              Frontend framework, architecture and development
              practices recommended for this project.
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

        {/* ================= CORE FRONTEND ================= */}

        <div className="frontend-core-grid">

          <section className="technology-category">

            <div className="technology-category-head">

              <span className="category-symbol">
                FW
              </span>

              <div>
                <h3>Framework</h3>

                <p>
                  Recommended frontend framework
                </p>
              </div>

            </div>

            <div className="technology-items">

              <div className="technology-chip">

                <span className="technology-indicator frontend-indicator"></span>

                {frontend.framework}

              </div>

            </div>

          </section>


          <section className="technology-category">

            <div className="technology-category-head">

              <span className="category-symbol">
                RT
              </span>

              <div>
                <h3>Routing</h3>

                <p>
                  Application navigation
                </p>
              </div>

            </div>

            <div className="technology-items">

              <div className="technology-chip">

                <span className="technology-indicator frontend-indicator"></span>

                {frontend.routing}

              </div>

            </div>

          </section>


          <section className="technology-category">

            <div className="technology-category-head">

              <span className="category-symbol">
                SM
              </span>

              <div>
                <h3>State Management</h3>

                <p>
                  Application state architecture
                </p>
              </div>

            </div>

            <div className="technology-items">

              <div className="technology-chip">

                <span className="technology-indicator frontend-indicator"></span>

                {frontend.state_management}

              </div>

            </div>

          </section>

        </div>


        {/* ================= FRONTEND SECTIONS ================= */}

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

                    <span className="technology-indicator frontend-indicator"></span>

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

export default FrontendCard;