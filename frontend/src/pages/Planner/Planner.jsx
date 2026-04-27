import styles from "./Planner.module.css"
import { useState, useEffect } from "react";
import SidePanel from "../../ui/SidePanel/SidePanel";
import PlannerBoard from "../../ui/PlannerBoard/PlannerBoard";

export default function Planner() {
    const [plan, setPlan] = useState([{"number": 1, "courses": []}])
    const [courses, setCourses] = useState([])
    const [programs, setPrograms] = useState([])
    const [programOptions, setProgramOptions] = useState([])
    const [courseOptions, setCourseOptions] = useState([])
    const [programID, setProgramID] = useState(0)
    const [programInfo, setProgramInfo] = useState(null)

    useEffect(() => {
        async function fetchProgramOptions() {
            const res = await fetch("http://127.0.0.1:8000/api/programs/options/")
            const data = await res.json();
            setProgramOptions(data);
        }

        async function fetchPrograms() {
            const res = await fetch("http://127.0.0.1:8000/api/programs/")
            const data = await res.json();
            setPrograms(data);
        }

        async function fetchCourseOptions() {
            const res = await fetch("http://127.0.0.1:8000/api/courses/options/")
            const data = await res.json();
            setCourseOptions(data)
        }
        
        async function fetchCourses() {
            const res = await fetch("http://127.0.0.1:8000/api/courses/")
            const data = await res.json();
            setCourses(data);
        }

        fetchProgramOptions();
        fetchPrograms();
        fetchCourseOptions();
        fetchCourses();
    }, []);

    const onChangeSelectedProgram = (programID) => {
        setProgramID(programID);
        setProgramInfo(programs.filter(program=> {return program.id==programID})[0])
    }

    const onAddSemester = () => {
        setPlan(plan => [...plan, {"number": plan.length + 1, "courses": []}])
    }

    const onDeleteSemester = (semNumber) => {
        setPlan(plan.filter((sem)=> sem.number != semNumber).map((item, index)=> {return {"number": index + 1, "courses": item.courses}}))
    }

    const onUpdatePlan = (semesterNum, course, add) => {
        let oldCourses = plan[semesterNum - 1].courses
        if (add) {
            const newPlan = plan.map(semester => semester.number == semesterNum ? { ...semester, "courses": [...oldCourses, course]} : semester);
            setPlan(newPlan);
        }
        else {
            const newPlan = plan.map(semester => semester.number == semesterNum ? { ...semester, "courses": oldCourses.filter((item)=> item != course)} : semester);
            setPlan(newPlan);
        }
    }

    return (
        <div className={styles.plannerWrapper}>
            <div className={styles.panelContainer}>
                <SidePanel programOptions={programOptions} programInfo={programInfo} courses={courses} onChangeSelectedProgram={onChangeSelectedProgram}/>
            </div>
            <div className={styles.plannerBoardContainer}>
                <PlannerBoard courses={courses} courseOptions={courseOptions} plan={plan} onAddSemester={onAddSemester} onDeleteSemester={onDeleteSemester} onUpdatePlan={onUpdatePlan} />
            </div>
        </div>
    );
}