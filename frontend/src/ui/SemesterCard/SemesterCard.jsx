import styles from "./SemesterCard.module.css"
import CourseCard from "../CourseCard/CourseCard";
import Button from "../Button/Button";

export default function SemesterCard({ number, courses, allCourses, onDeleteCourse, onDeleteSemester }) {
    return(
        <div className={styles.card}>
            <div className={styles.top}>
                Semester {number}
                <Button buttonStyle="small" onClick={()=> {onDeleteSemester(number)}} >x</Button>
            </div>
            <div>
                {courses.map(course=> <CourseCard key={course} courseCode={course} courseInfo={allCourses.find(item => item.course_code==course)} onClose={()=> {onDeleteCourse(number, course)}} />)}
            </div>
        </div>
    );
}