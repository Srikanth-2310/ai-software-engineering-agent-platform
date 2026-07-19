import { Link } from "react-router-dom";
import Logo from "./Logo";
import "../../styles/Navbar.css";

function Navbar() {
  return (
    <nav className="navbar">

      {/* Logo */}
      <Logo size="small" />

      {/* Navigation Links */}
      <ul className="nav-links">

        <li>
          <Link to="/">Home</Link>
        </li>

        <li>
          <Link to="/features">Features</Link>
        </li>

        <li>
          <Link to="/about">About</Link>
        </li>

        <li>
          <Link to="/contact">Contact</Link>
        </li>

      </ul>

      {/* Login Button */}
      <Link to="/login" className="login-link">
        <button className="login-btn">
          Login
        </button>
      </Link>

    </nav>
  );
}

export default Navbar;