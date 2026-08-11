import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";

import { loginUser } from "../services/authService";

import { MdEmail } from "react-icons/md";
import { RiLockPasswordFill } from "react-icons/ri";

import Navbar from "../components/common/Navbar";
import Input from "../components/common/Input";
import Button from "../components/common/Button";
import Logo from "../components/common/Logo";

import StatCard from "../components/ui/StatCard";

import "./../styles/Login.css";

function Login() {

  // Used to navigate to Dashboard after successful login
  const navigate = useNavigate();

  // Stores Email
  const [email, setEmail] = useState("");

  // Stores Password
  const [password, setPassword] = useState("");

  // Loading State
  const [loading, setLoading] = useState(false);

  // Error Message
  const [error, setError] = useState("");

  // ==========================
  // Login Function
  // ==========================
  const handleLogin = async (e) => {

    // Prevent page refresh
    e.preventDefault();

    // Start Loading
    setLoading(true);

    // Clear previous error
    setError("");

    try {

      // Call Login API
      const response = await loginUser({
        email,
        password,
      });

      // Save JWT Token
      localStorage.setItem(
        "token",
        response.access_token
      );

      // Save Username
      localStorage.setItem(
        "username",
        response.username
      );

      // Navigate to Dashboard
      navigate("/dashboard");

    } catch (err) {

      // Show Backend Error
      setError(
        err.response?.data?.detail ||
        "Login Failed"
      );

    } finally {

      // Stop Loading
      setLoading(false);

    }
  };

  return (
    <>
      {/* ================= Navbar ================= */}
      <Navbar />

      {/* ================= Main Container ================= */}
      <div className="login-container">

        {/* ================= Left Section ================= */}
        <div className="login-left">

          {/* Logo */}
          <Logo />

          {/* Description */}
          <p>
            Build complete software projects with intelligent AI Agents.
          </p>

          {/* Features */}
          <div className="features">

            <div className="feature-card">
              🤖 Requirement Analysis
            </div>

            <div className="feature-card">
              🤖 Technology Recommendation
            </div>

            <div className="feature-card">
              🤖 Architecture Generation
            </div>

            <div className="feature-card">
              🤖 Database Design
            </div>

            <div className="feature-card">
              🚀 Code Generation (Coming Soon)
            </div>

          </div>

          {/* Statistics */}
          <div className="stats">

            <StatCard
              number="6+"
              label="AI Agents"
            />

            <StatCard
              number="100%"
              label="Automation"
            />

            <StatCard
              number="24/7"
              label="Support"
            />

          </div>

        </div>

        {/* ================= Right Section ================= */}
        <div className="login-right">

          {/* Login Card */}
          <div className="login-card">

            <h2>Welcome Back 👋</h2>

            <p>Login to continue</p>

            {/* Login Form */}
            <form onSubmit={handleLogin}>

              {/* Email */}
              <Input
                type="email"
                placeholder="Email Address"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                icon={<MdEmail />}
                required
              />

              {/* Password */}
              <Input
                type="password"
                placeholder="Password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                icon={<RiLockPasswordFill />}
                required
              />

              {/* Error Message */}
              {error && (
                <p className="error">
                  {error}
                </p>
              )}

              {/* Login Button */}
              <Button
                type="submit"
                disabled={loading}
              >
                {loading ? "Logging in..." : "Login"}
              </Button>

            </form>

            {/* Register Link */}
            <p className="register-text">

              Don't have an account?{" "}

              <Link to="/register">
                Register
              </Link>

            </p>

          </div>

        </div>

      </div>
      {/* ===== End login-container ===== */}

    </>
  );
}

export default Login;