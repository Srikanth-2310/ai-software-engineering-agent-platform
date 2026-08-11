import "../../styles/agents/UICard.css";

function UiCard({ ui }) {
  if (!ui) return null;

  return (
    <article className="workspace-card">

      {/* ================= HEADER ================= */}

      <div className="workspace-card-header">

        <div className="workspace-agent">

          <span className="agent-avatar ui-avatar">
            UI
          </span>

          <div>

            <span className="agent-meta">
              Agent 06 · Experience Intelligence
            </span>

            <h2>
              UI Design Blueprint
            </h2>

            <p>
              Interface structure, navigation and page
              experience recommended for this project.
            </p>

          </div>

        </div>

        <div className="header-stat">

          <strong>
            {ui.pages?.length || 0}
          </strong>

          <span>
            PAGES
          </span>

        </div>

      </div>


      {/* ================= BODY ================= */}

      <div className="workspace-card-body">


        {/* ================= DESIGN STYLE ================= */}

        <section className="technology-category ui-style-category">

          <div className="technology-category-head">

            <span className="category-symbol">
              DS
            </span>

            <div>
              <h3>
                Design Style
              </h3>

              <p>
                Recommended visual design language
              </p>
            </div>

          </div>

          <div className="technology-items">

            <div className="technology-chip ui-style-chip">

              <span className="technology-indicator ui-indicator"></span>

              {ui.design_style}

            </div>

          </div>

        </section>


        {/* ================= NAVIGATION ================= */}

        <section className="technology-category ui-navigation-category">

          <div className="technology-category-head">

            <span className="category-symbol">
              NV
            </span>

            <div>
              <h3>
                Navigation
              </h3>

              <p>
                Primary application navigation
              </p>
            </div>

            <span className="category-count">
              {ui.navigation?.length || 0}
            </span>

          </div>

          <div className="technology-items">

            {ui.navigation?.map((item, index) => (

              <div
                className="technology-chip"
                key={index}
              >

                <span className="technology-indicator ui-indicator"></span>

                {item}

              </div>

            ))}

          </div>

        </section>


        {/* ================= PAGES ================= */}

        <section className="technology-category ui-pages-section">

          <div className="technology-category-head">

            <span className="category-symbol">
              PG
            </span>

            <div>
              <h3>
                Application Pages
              </h3>

              <p>
                Page structure and component requirements
              </p>
            </div>

            <span className="category-count">
              {ui.pages?.length || 0}
            </span>

          </div>


          <div className="ui-pages-grid">

            {ui.pages?.map((page, index) => (

              <div
                className="ui-page-card"
                key={index}
              >

                <div className="ui-page-header">

                  <span className="ui-page-number">
                    {String(index + 1).padStart(2, "0")}
                  </span>

                  <h4>
                    {page.page_name}
                  </h4>

                </div>

                <p className="ui-page-purpose">
                  {page.purpose}
                </p>


                <div className="ui-components-label">
                  COMPONENTS
                </div>

                <div className="ui-components-list">

                  {page.components?.map(
                    (component, componentIndex) => (

                      <div
                        className="ui-component-chip"
                        key={componentIndex}
                      >

                        <span className="ui-component-dot"></span>

                        {component}

                      </div>

                    )
                  )}

                </div>

              </div>

            ))}

          </div>

        </section>

      </div>

    </article>
  );
}

export default UiCard;