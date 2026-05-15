import styles from "./Navbar.module.css";
import { useNavigate } from "react-router";

export default function Navbar() {
    const navigate = useNavigate();

    const handleAboutClick = () => {
        navigate("/about");
    }

    const handlePlannerClick = () => {
        navigate("/");
    }

    return (
        <div className={styles.nav}>
            <div className={styles.leftNav}>
                <p className={styles.link} onClick={handlePlannerClick}>Gator Planner</p>
            </div>
            <div className = {styles.rightNav}>
                <p className={styles.link} onClick={handleAboutClick}>About</p>
            </div>
        </div>
    );
}