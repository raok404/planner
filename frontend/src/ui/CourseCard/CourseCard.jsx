import styles from "./CourseCard.module.css"

export default function CourseCard({ courseInfo, courseCode }) {
    return (
        courseInfo ? (
            <div className={styles.card}>
                <p>{courseInfo.course_code}: {courseInfo.course_title}</p>
                <p>Credits: {courseInfo.credits_str}</p>
                <p>Prerequisites: {courseInfo.prereqs_raw}</p>
                <p>Corequisites: {courseInfo.coreqs_raw}</p>
                <p>Attributes: {courseInfo.attributes}</p>
            </div>
        ) : 
        (<div className={styles.card}>{courseCode}</div>)
    );
}