import styles from "./ProgramInfo.module.css"
import CourseCard from "../CourseCard/CourseCard";

export default function ProgramInfo({ programInfo, getCourseInfo }) {
    const getCourseList = () => {
        if (!programInfo) {
            return [];
        }
        return programInfo.recommended_courses.map(
            (courseCode) => {
                const courseInfo = getCourseInfo(courseCode)
                return <CourseCard key={courseCode} courseInfo={courseInfo} courseCode={courseCode} />
            }
        );
    }
    return (
        programInfo && 
        <div className={styles.programInfoContainer}>
            <p className={styles.programName}>{programInfo.name}</p>
            <div className={styles.courseList}>
                {getCourseList()}
            </div>
        </div>
    );
}