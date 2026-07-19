import { FaRobot } from "react-icons/fa";

function Logo({ size = "large" }) {

    return (

        <div className={`logo ${size}`}>

            <div className="logo-icon">
                <FaRobot />
            </div>

            <div className="logo-text">

                <h2>AISEP</h2>

                <p>AI Software Engineering Platform</p>

            </div>

        </div>

    );

}

export default Logo;