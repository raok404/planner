import styles from "./Navbar.module.css";

export default function Navbar() {
    return (
        <div className={styles.nav}>
            <div className={styles.leftNav}>
                <p>Logo</p>
                <p>Gator Planner</p>
            </div>
            <div className = {styles.rightNav}>
                <p>Placeholder</p>
            </div>
        </div>
    );
}