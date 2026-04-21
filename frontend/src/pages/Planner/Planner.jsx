import styles from "./Planner.module.css"
import { useState, useEffect } from "react";
import SidePanel from "../../ui/SidePanel/SidePanel";

export default function Planner() {
    const [plan, setPlan] = useState({"Semester 1": []})
    const [courses, setCourses] = useState()
    const [programOptions, setProgramOptions] = useState([])
    const [courseOptions, setCourseOptions] = useState([])
    const [programID, setProgramID] = useState(0)

    useEffect(() => {
        async function fetchProgramOptions() {
            const res = await fetch("http://127.0.0.1:8000/api/programs/options/")
            const data = await res.json();
            setProgramOptions(data);
        }

        fetchProgramOptions();
    }, []);

    return (
        <div className={styles.plannerWrapper}>
            <div className={styles.panelContainer}>
                <SidePanel programOptions={programOptions}/>
            </div>
            <div className={styles.plannerBoardContainer}>

            </div>
        </div>
    );
}