import { useEffect, useState } from "react";
import {
  getAnalyses,
  getAnalysisById,
} from "../../services/api";

function RecentProjects({ onProjectOpen }) {
  const [projects, setProjects] = useState([]);
  const [loadingHistory, setLoadingHistory] = useState(true);
  const [historyError, setHistoryError] = useState("");
  const [openingId, setOpeningId] = useState(null);

  useEffect(() => {
    const loadProjects = async () => {
      try {
        setHistoryError("");

        const data = await getAnalyses();

        setProjects(data);
      } catch (error) {
        console.error(error);

        setHistoryError(
          "Unable to load recent projects."
        );
      } finally {
        setLoadingHistory(false);
      }
    };

    loadProjects();
  }, []);

  const handleProjectClick = async (id) => {
    try {
      setOpeningId(id);
      setHistoryError("");

      const data = await getAnalysisById(id);

      onProjectOpen(data);
    } catch (error) {
      console.error(error);

      setHistoryError(
        "Unable to open this project."
      );
    } finally {
      setOpeningId(null);
    }
  };

  return (
    <aside className="recent-projects">
      <div className="recent-projects-header">
        <div>
          <span className="eyebrow">
            Workspace History
          </span>

          <h3>Recent Projects</h3>
        </div>

        <span className="project-count">
          {projects.length}
        </span>
      </div>

      {loadingHistory && (
        <div className="history-message">
          Loading projects...
        </div>
      )}

      {historyError && (
        <div className="history-error">
          {historyError}
        </div>
      )}

      {!loadingHistory &&
        !historyError &&
        projects.length === 0 && (
          <div className="history-message">
            No saved projects yet.
          </div>
        )}

      <div className="recent-project-list">
        {projects.map((project) => (
          <button
            key={project.id}
            type="button"
            className="recent-project-item"
            onClick={() =>
              handleProjectClick(project.id)
            }
            disabled={openingId === project.id}
          >
            <span className="recent-project-icon">
              {project.project_name
                ?.charAt(0)
                .toUpperCase() || "P"}
            </span>

            <span className="recent-project-content">
              <strong>
                {project.project_name}
              </strong>

              <small>
                {openingId === project.id
                  ? "Opening blueprint..."
                  : project.project_idea}
              </small>
            </span>

            <span className="recent-project-arrow">
              →
            </span>
          </button>
        ))}
      </div>
    </aside>
  );
}

export default RecentProjects;