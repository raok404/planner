import styles from "./SemesterCard.module.css"
import CourseCard from "../CourseCard/CourseCard";

export default function SemesterCard({ number, courses, allCourses }) {
    return(
        <div>
            <div>
                Semester {number}
            </div>
            <div>
                {courses.map(course=> <CourseCard key={course} courseCode={course} courseInfo={allCourses.find(item => item.course_code==course)}/>)}
            </div>
        </div>
    );
}