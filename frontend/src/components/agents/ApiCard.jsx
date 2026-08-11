import "../../styles/agents/APICard.css";

function ApiCard({ api }) {
  if (!api) return null;

  return (
    <article className="workspace-card">

      {/* ================= HEADER ================= */}

      <div className="workspace-card-header">

        <div className="workspace-agent">

          <span className="agent-avatar api-avatar">
            A
          </span>

          <div>
            <span className="agent-meta">
              Agent 05 · API Intelligence
            </span>

            <h2>
              API Blueprint
            </h2>

            <p>
              REST API design and endpoints recommended
              for this project.
            </p>
          </div>

        </div>

        <div className="header-stat">
          <strong>API</strong>
          <span>ENDPOINTS</span>
        </div>

      </div>


      {/* ================= BODY ================= */}

      <div className="workspace-card-body">

        <section className="technology-category">

          <div className="technology-category-head">

            <span className="category-symbol">
              API
            </span>

            <div>
              <h3>
                REST API Design
              </h3>

              <p>
                Generated API architecture and endpoint
                recommendations
              </p>
            </div>

          </div>


          <div className="api-output-box">

            <pre>
              {JSON.stringify(api, null, 2)}
            </pre>

          </div>

        </section>

      </div>

    </article>
  );
}

export default ApiCard;