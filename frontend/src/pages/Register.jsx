import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";

import Navbar from "../components/common/Navbar";
import { registerUser } from "../services/authService";

import "./../styles/Register.css";

function Register() {

  const navigate = useNavigate();

  const [username, setUsername] = useState("");

  const [email, setEmail] = useState("");

  const [password, setPassword] = useState("");

  const [confirmPassword, setConfirmPassword] = useState("");

  const [loading, setLoading] = useState(false);

  const [error, setError] = useState("");

  const [success, setSuccess] = useState("");

  const handleRegister = async (e) => {

    e.preventDefault();

    setError("");
    setSuccess("");

    if (password !== confirmPassword) {
      setError("Passwords do not match");
      return;
    }

    setLoading(true);

    try {

      await registerUser({
        username,
        email,
        password,
      });

      setSuccess("Registration Successful!");

      setTimeout(() => {
        navigate("/login");
      }, 1500);

    } catch (err) {

      setError(
        err.response?.data?.detail ||
        "Registration Failed"
      );

    } finally {

      setLoading(false);

    }

  };

  return (
    <>
      <Navbar />

      <div className="register-container">

       <div className="register-left">

            <h1>Join AI Software Engineering Platform</h1>

            <p>
                Build intelligent software with the power of AI Agents.
            </p>

            <div className="features">

                <div className="feature-card">
                    🤖 AI Requirement Analysis
                </div>

                <div className="feature-card">
                    💻 Smart Technology Recommendation
                </div>

                <div className="feature-card">
                    🏗 AI Architecture Generation
                </div>

                <div className="feature-card">
                    🚀 Automatic Code Generation
                </div>

            </div>

        </div>

        <div className="register-right">

          <div className="register-card">

            <h2>Create Account 🚀</h2>

            <form onSubmit={handleRegister}>

              <input
                type="text"
                placeholder="Username"
                value={username}
                onChange={(e)=>setUsername(e.target.value)}
                required
              />

              <input
                type="email"
                placeholder="Email"
                value={email}
                onChange={(e)=>setEmail(e.target.value)}
                required
              />

              <input
                type="password"
                placeholder="Password"
                value={password}
                onChange={(e)=>setPassword(e.target.value)}
                required
              />

              <input
                type="password"
                placeholder="Confirm Password"
                value={confirmPassword}
                onChange={(e)=>setConfirmPassword(e.target.value)}
                required
              />

              {error && <p className="error">{error}</p>}

              {success && <p className="success">{success}</p>}

              <button
                type="submit"
                disabled={loading}
              >
                {loading ? "Creating Account..." : "Register"}
              </button>

            </form>

            <p className="register-link">
              Already have an account?{" "}
              <Link to="/login">
                Login
              </Link>
            </p>

          </div>

        </div>

      </div>
    </>
  );
}

export default Register;