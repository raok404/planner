import styles from "./PlannerBoard.module.css"
import { useState } from "react";
import TextInput from "../TextInput/TextInput";
import CourseCard from "../CourseCard/CourseCard";
import SemesterCard from "../SemesterCard/SemesterCard";
import Button from "../Button/Button";

export default function PlannerBoard({ courses, courseOptions, plan, onAddSemester }) {
    const [selectedCourse, setSelectedCourse] = useState("")
    return(
        <div>
            <div className="topPanel">
                <TextInput placeholder={"Add a course"} options={courseOptions} onSubmitPk={(pk)=>setSelectedCourse(pk)} />
                <CourseCard courseCode={selectedCourse} courseInfo={courses.find(course => course.course_code==selectedCourse)} />
            </div>
            <div className="bottomPanel">
                {plan.map((semester=>
                    <SemesterCard key={semester.number} number={semester.number} courses={semester.courses} />
                ))}
                <Button onClick={onAddSemester} >Add Semester</Button>
            </div>
        </div>
    );
}