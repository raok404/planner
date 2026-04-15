import { Outlet } from "react-router";
import Navbar from "../ui/Navbar/Navbar";

export default function Layout() {
    return (
        <div>
            <Navbar />
            <Outlet />
        </div>
    );
}