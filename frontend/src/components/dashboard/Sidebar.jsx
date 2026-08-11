import {
  FiHome,
  FiPlusSquare,
  FiClock,
  FiSettings,
  FiLogOut,
} from "react-icons/fi";

import { useNavigate } from "react-router-dom";
import "./Sidebar.css";

function Sidebar() {

  const navigate = useNavigate();

  const logout = () => {

    localStorage.removeItem("token");
    localStorage.removeItem("username");

    navigate("/login");

  };

  return (

    <aside className="sidebar">

      <div>

        <div className="sidebar-logo">

          🤖

          <div>
            <h2>AISEP</h2>
            <span>EngineerOS</span>
          </div>

        </div>

        <nav>

          <button
            className="sidebar-item"
            onClick={() => navigate("/dashboard")}
          >
          <FiHome />
           Dashboard
          </button>

          <button className="sidebar-item">
            <FiPlusSquare />
            New Project
          </button>

          <button
            className="sidebar-item"
            onClick={() => navigate("/history")}
          >         
          <FiClock />
          History
          </button>

          <button className="sidebar-item">
            <FiSettings />
            Settings
          </button>

        </nav>

      </div>

      <button
        className="sidebar-item logout"
        onClick={logout}
      >
        <FiLogOut />
        Logout
      </button>

    </aside>

  );

}

export default Sidebar;