import { Outlet } from "react-router";
import Navbar from "../ui/Navbar/Navbar";
import styles from "./Layout.module.css";

export default function Layout() {
    return (
        <div className={styles.pageWrapper}>
            <Navbar />
            <Outlet />
        </div>
    );
}