export default function ProgramInfo({ programInfo }) {
    const getCourseList = () => {
        console.log(programInfo)
        if (!programInfo) {
            return [];
        }
        return programInfo.courses_text.split(";").map(course => (<p key={course}>{course}</p>));
    }
    return (
        programInfo && 
        <div>
            <p>{programInfo.name}</p>
            {getCourseList()}
        </div>
    );
}