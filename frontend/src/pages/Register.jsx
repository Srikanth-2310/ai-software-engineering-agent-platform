import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";

import Navbar from "../components/common/Navbar";
import { registerUser } from "../services/authService";

import Input from "../components/common/Input";
import Button from "../components/common/Button";

import { MdEmail } from "react-icons/md";
import { RiLockPasswordFill } from "react-icons/ri";
import { FaUser } from "react-icons/fa";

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

      <div className="register-page">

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

              <Input
                type="text"
                placeholder="Username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                icon={<FaUser />}
                required
              />

              <Input
                type="email"
                placeholder="Email Address"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                icon={<MdEmail />}
                required
              />

              <Input
                type="password"
                placeholder="Password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                icon={<RiLockPasswordFill />}
                required
              />

              <Input
                type="password"
                placeholder="Confirm Password"
                value={confirmPassword}
                onChange={(e) => setConfirmPassword(e.target.value)}
                icon={<RiLockPasswordFill />}
                required
              />

              {error && <p className="error">{error}</p>}

              {success && <p className="success">{success}</p>}

              <Button
                type="submit"
                disabled={loading}
              >
                {loading ? "Creating Account..." : "Register"}
              </Button>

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

      </div>
    </>
  );
}

export default Register;