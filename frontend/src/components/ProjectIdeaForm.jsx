import { useState } from "react";

function ProjectIdeaForm({ onAnalyze, loading }) {
  const [idea, setIdea] = useState("");

  const handleSubmit = (event) => {
    event.preventDefault();

    if (!idea.trim()) {
      return;
    }

    onAnalyze(idea);
  };

  return (
    <form className="project-form" onSubmit={handleSubmit}>
      <div className="form-topline">
        <div>
          <span className="eyebrow">
            Project Intelligence
          </span>

          <h2>What are you building?</h2>

          <p>
            Describe your users, business goal, core features, constraints,
            or technical expectations.
          </p>
        </div>

        <div className="ready-badge">
          <span className="live-dot"></span>
          Agents ready
        </div>
      </div>

      <div className="prompt-shell">
        <div className="prompt-toolbar">
          <span>PROJECT BRIEF</span>
          <span>{idea.length} characters</span>
        </div>

        <textarea
          className="project-textarea"
          value={idea}
          onChange={(event) => setIdea(event.target.value)}
          placeholder="Example: Build a smart campus placement platform where students manage profiles and applications, recruiters publish jobs, placement officers manage drives, and AI recommends opportunities based on skills..."
          rows="8"
        />

        <div className="prompt-footer">
          <span>
            Add users, workflows and constraints for stronger results
          </span>

          <button
            className="analyze-button"
            type="submit"
            disabled={loading}
          >
            {loading ? (
              <>
                <span className="button-spinner"></span>
                Agents analyzing
              </>
            ) : (
              <>
                Analyze project
                <span className="button-arrow">→</span>
              </>
            )}
          </button>
        </div>
      </div>
    </form>
  );
}

export default ProjectIdeaForm;