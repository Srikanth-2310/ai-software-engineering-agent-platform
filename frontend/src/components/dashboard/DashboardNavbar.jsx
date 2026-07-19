import { useNavigate } from "react-router-dom";

function DashboardNavbar() {

    const navigate = useNavigate();

    const username = localStorage.getItem("username");

    const handleLogout = () => {

        localStorage.removeItem("token");
        localStorage.removeItem("username");

        navigate("/login");

    };

    return (

        <nav className="dashboard-navbar">

            <div className="logo">
                🤖 AISEP
            </div>

            <div className="navbar-right">

                <span className="username">
                    Welcome, {username}
                </span>

                <button
                    className="logout-btn"
                    onClick={handleLogout}
                >
                    Logout
                </button>

            </div>

        </nav>

    );
}

export default DashboardNavbar;