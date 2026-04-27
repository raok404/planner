import { useState } from "react";
import styles from "./CourseCard.module.css"
import Button from "../Button/Button";

export default function CourseCard({ courseInfo, courseCode, onClose=false }) {
    const [expanded, setExpanded] = useState(false)

    return (
        courseInfo ? (
            <div className={styles.card} onClick={()=> {setExpanded(!expanded)}} >
                <div className={styles.top}>
                    <p>{courseInfo.course_code} {courseInfo.course_title}</p>
                    <div className={styles.topRight}>
                        <p>Credits: {courseInfo.credits_str}</p>
                        {onClose && <Button onClick={onClose} buttonStyle="small">x</Button>}
                    </div>
                </div>
                <div className={expanded ? styles.visible : styles.hidden}>
                    <p>Prerequisites: {courseInfo.prereqs_raw}</p>
                    <p>Corequisites: {courseInfo.coreqs_raw}</p>
                    <p>Attributes: {courseInfo.attributes}</p>
                </div>
            </div>
        ) : 
        (<div className={styles.card}>{courseCode}</div>)
    );
}