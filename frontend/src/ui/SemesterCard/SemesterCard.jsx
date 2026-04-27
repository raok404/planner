import styles from "./SemesterCard.module.css"
import CourseCard from "../CourseCard/CourseCard";

export default function SemesterCard({ number, courses, allCourses, onDeleteCourse }) {
    return(
        <div>
            <div>
                Semester {number}
            </div>
            <div>
                {courses.map(course=> <CourseCard key={course} courseCode={course} courseInfo={allCourses.find(item => item.course_code==course)} onClose={()=> {onDeleteCourse(number, course)}} />)}
            </div>
        </div>
    );
}