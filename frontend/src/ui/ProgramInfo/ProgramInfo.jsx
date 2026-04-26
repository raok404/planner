import CourseCard from "../CourseCard/CourseCard";

export default function ProgramInfo({ programInfo, courses }) {
    const getCourseList = () => {
        console.log(programInfo)
        if (!programInfo) {
            return [];
        }
        return programInfo.courses_text.split(";").map(
            (courseCode) => {
                const courseInfo = courses.find(course => course.course_code==courseCode)
                return <CourseCard key={courseCode} courseInfo={courseInfo} courseCode={courseCode} />
            }
        );
    }
    return (
        programInfo && 
        <div>
            <p>{programInfo.name}</p>
            {getCourseList()}
        </div>
    );
}