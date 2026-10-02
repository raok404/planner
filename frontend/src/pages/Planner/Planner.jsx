import styles from "./Planner.module.css"
import { useState, useEffect } from "react";
import { useParams } from "react-router";
import SidePanel from "../../ui/SidePanel/SidePanel";
import PlannerBoard from "../../ui/PlannerBoard/PlannerBoard";
import { Node } from "../../utils/node";
import { combinePrereqCoreq } from "../../utils/evalUtils";

export default function Planner() {
    const apiUrl = import.meta.env.VITE_API_URL;
    const { planId } = useParams();
    const [plan, setPlan] = useState(() => {
        const saved = localStorage.getItem("plan");
        return saved
        ? JSON.parse(saved)
        : [{"number": 1,"courses": []}];
    });
    const [planEvaluation, setPlanEvaluation] = useState({})
    const [courses, setCourses] = useState([])
    const [programs, setPrograms] = useState([])
    const [programOptions, setProgramOptions] = useState([])
    const [courseOptions, setCourseOptions] = useState([])
    const [loading, setLoading] = useState(true)
    const [programID, setProgramID] = useState(0)
    const [programInfo, setProgramInfo] = useState(null)

    useEffect(() => {
        async function fetchProgramOptions() {
            const res = await fetch(apiUrl + "api/programs/options/")
            const data = await res.json();
            setProgramOptions(data);
        }

        async function fetchPrograms() {
            const res = await fetch(apiUrl + "api/programs/")
            const data = await res.json();
            setPrograms(data);
        }

        async function fetchCourseOptions() {
            const res = await fetch(apiUrl + "api/courses/options/")
            const data = await res.json();
            setCourseOptions(data)
        }
        
        async function fetchCourses() {
            const res = await fetch(apiUrl + "api/courses/")
            const data = await res.json();
            setCourses(data);
        }

        async function fetchSavedPlan() {
            if (planId) {
                const res = await fetch(apiUrl + "api/plans/" + planId + "/");
                const data = await res.json();
                if ("plan" in data) {
                    setPlan(data.plan)
                }
            }
        }

        async function fetchAll() {
            try {
                fetchProgramOptions();
                fetchPrograms();
                fetchCourseOptions();
                fetchCourses();
                fetchSavedPlan();
            }
            catch (error) {
                console.error(error);
            }   
            finally {
                setLoading(false);
            }
        }
        
        fetchAll();
    }, []);

    useEffect(() => {
        function getEvalStatus() {
            if (!courses.length) {
                return {};
            }
            let evalStatuses = {};
            let prevTakenCourses = [];
            for (const sem of plan) {
                const currentCourses = [...sem.courses]
                for (const course of sem.courses) {
                    let prereqStatus = {};
                    let coreqStatus = {};
                    const courseInfo = getCourseInfo(course)

                    if (courseInfo.prereqs_json) {
                        const prereqTree = Node.getRootFromJSON(courseInfo.prereqs_json);
                        prereqStatus = prereqTree.evaluateDetail(prevTakenCourses)
                    }
                    else {
                        prereqStatus = {"eligible": true, "other": false, "missing": [], "satisfied": []}
                    }

                    if (courseInfo.coreqs_json) {
                        const prereqTree = Node.getRootFromJSON(courseInfo.coreqs_json);
                        coreqStatus = prereqTree.evaluateDetail([...currentCourses, ...prevTakenCourses])
                    }
                    else {
                        coreqStatus = {"eligible": true, "other": false, "missing": [], "satisfied": []}
                    }

                    evalStatuses[course] = combinePrereqCoreq(prereqStatus, coreqStatus);
                    const selfIndex = evalStatuses[course].missing.indexOf(course)
                    if (evalStatuses[course].missing.indexOf(course) > -1) {
                        evalStatuses[course].missing.splice(selfIndex, 1);
                    }
                    if (evalStatuses[course].missing.length == 0) {
                        evalStatuses[course].eligible = true;
                    }
                    
                }
                prevTakenCourses.push(...sem.courses)
            }
            return evalStatuses;
        }

        setPlanEvaluation(getEvalStatus());
        
        localStorage.setItem("plan", JSON.stringify(plan));

    }, [plan, courses])

    const getCourseInfo = (courseCode) => {
        return courses.find((item)=> item.course_code == courseCode);
    }

    const getEval = (courseCode) => {
        return planEvaluation[courseCode];
    }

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

    const handleDragEnd = (result) => {
        if (!result.destination) {
            return;
        }
        const source = result.source
        const destination = result.destination

        const sourceSemester = +source.droppableId;
        const destSemester = +destination.droppableId;

        const sourceIndex = source.index;
        const destIndex = destination.index;

        if (sourceSemester === destSemester && source.index === destination.index) {
            return;
        }

        setPlan(prev => {
            const newPlan = [ ...prev ];

            const sourceCourses = [...newPlan[sourceSemester].courses];
            const destCourses = (sourceSemester === destSemester)
                ? sourceCourses
                : [...newPlan[destSemester].courses];

            const [movedCourse] = sourceCourses.splice(source.index, 1);

            destCourses.splice(destination.index, 0, movedCourse);

            // update plan
            newPlan[sourceSemester] = {
            ...newPlan[sourceSemester],
            courses: sourceCourses,
            };

            newPlan[destSemester] = {
            ...newPlan[destSemester],
            courses: destCourses,
            };

            return newPlan;
        });
    }

    return (
        loading ? <div className={styles.loading}>Loading...</div> :
        <div className={styles.plannerWrapper}>
            <div className={styles.panelContainer}>
                <SidePanel programOptions={programOptions} programInfo={programInfo} getCourseInfo={getCourseInfo} onChangeSelectedProgram={onChangeSelectedProgram}/>
            </div>
            <div className={styles.plannerBoardContainer}>
                <PlannerBoard getCourseInfo={getCourseInfo} courseOptions={courseOptions} plan={plan} getEval={getEval} onAddSemester={onAddSemester} onDeleteSemester={onDeleteSemester} onUpdatePlan={onUpdatePlan} handleDragCourse={handleDragEnd} />
            </div>
        </div>
    );
}