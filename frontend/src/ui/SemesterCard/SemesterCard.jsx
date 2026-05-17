import styles from "./SemesterCard.module.css"
import CourseCard from "../CourseCard/CourseCard";
import Button from "../Button/Button";
import { Droppable, Draggable } from "@hello-pangea/dnd";

export default function SemesterCard({ droppableId, number, courses, getCourseInfo, getEval, onDeleteCourse, onDeleteSemester }) {
    return(
        <div>
            <Droppable droppableId={droppableId}>
            {(provided, snapshot)=> (
            <div className={styles.card}>
                <div 
                    className={styles.top}
                >
                    <p className={styles.semesterTitle}>Semester {number}</p>
                    <Button buttonStyle="small" onClick={()=> {onDeleteSemester(number)}} >x</Button>
                </div>
                <div className={styles.courseList}
                    ref={provided.innerRef}
                    {...provided.droppableProps}
                >
                    {courses.map((course, index)=> 
                        <Draggable key={`${course}-${number}-${index}`} draggableId={`${course}-${number}-${index}`} index={index}>
                            {(provided, snapshot) => (
                                <div
                                    ref={provided.innerRef}
                                    {...provided.draggableProps}
                                    {...provided.dragHandleProps}

                                    className={styles.courseItem}
                                >
                                    <CourseCard key={course} courseCode={course} courseInfo={getCourseInfo(course)} evalStatus={getEval(course)} onClose={()=> {onDeleteCourse(number, course)}} />
                                </div>
                            )}
                        </Draggable>
                    )}
                {provided.placeholder}
                </div>
            </div>
            )}
            </Droppable>
        </div>
    );
}