import "../../styles/agents/TestingCard.css";

function TestingCard({ testing }) {
  if (!testing) return null;

  const sections = [
    {
      title: "Testing Types",
      code: "TT",
      description: "Recommended testing approaches",
      items: testing.testing_types || [],
    },
    {
      title: "Testing Tools",
      code: "TL",
      description: "Tools for quality validation",
      items: testing.testing_tools || [],
    },
    {
      title: "Automation Tools",
      code: "AT",
      description: "Automated testing technologies",
      items: testing.automation_tools || [],
    },
    {
      title: "Sample Test Cases",
      code: "TC",
      description: "Representative test scenarios",
      items: testing.test_cases || [],
    },
    {
      title: "Best Practices",
      code: "BP",
      description: "Recommended testing practices",
      items: testing.best_practices || [],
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

          <span className="agent-avatar testing-avatar">
            QA
          </span>

          <div>

            <span className="agent-meta">
              Agent 09 · Quality Intelligence
            </span>

            <h2>
              Testing Blueprint
            </h2>

            <p>
              Testing strategy, automation and quality practices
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

                    <span className="technology-indicator testing-indicator"></span>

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

export default TestingCard;