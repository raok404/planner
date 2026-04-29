import { useState } from "react";
import styles from "./CourseCard.module.css"
import Button from "../Button/Button";

export default function CourseCard({ courseInfo, courseCode, evalStatus=null, onClose=false }) {
    const [expanded, setExpanded] = useState(false)
    let cardStyle = `${styles.card}`
    let warningStyle = `${styles.hidden}`
    
    if (evalStatus && !evalStatus.eligible) {
        cardStyle = `${styles.card} ${styles.flagged}`
    }

    return (
        courseInfo ? (
            <div className={cardStyle} onClick={()=> {setExpanded(!expanded)}} >
                <div className={styles.top}>
                    <p>{courseInfo.course_code} {courseInfo.course_title}</p>
                    <div className={styles.topRight}>
                        <p>Credits: {courseInfo.credits_str}</p>
                        {onClose && <Button onClick={onClose} buttonStyle="small">x</Button>}
                    </div>
                </div>
                <div className={expanded ? styles.visible : styles.hidden}>
                    {courseInfo.prereqs_raw && <p>Prerequisites: {courseInfo.prereqs_raw}</p>}
                    {courseInfo.coreqs_raw && <p>Corequisites: {courseInfo.coreqs_raw}</p>}
                    {courseInfo.attributes && <p>Attributes: {courseInfo.attributes}</p>}
                </div>
                { evalStatus && !evalStatus.eligible && 
                <div className={styles.warning}>
                    <p>! Note: these prerequisites may be missing: {evalStatus.missing.map((item)=> `${item} `)}</p>
                </div>
                }
            </div>
        ) : 
        (<div className={styles.card}>{courseCode}</div>)
    );
}