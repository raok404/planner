import CourseCard from "../CourseCard/CourseCard";

export default function ProgramInfo({ programInfo, getCourseInfo }) {
    const getCourseList = () => {
        if (!programInfo) {
            return [];
        }
        return programInfo.courses_text.split(";").map(
            (courseCode) => {
                const courseInfo = getCourseInfo(courseCode)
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