import styles from "./PlannerBoard.module.css"
import { useState } from "react";
import TextInput from "../TextInput/TextInput";
import CourseCard from "../CourseCard/CourseCard";
import SemesterCard from "../SemesterCard/SemesterCard";
import Button from "../Button/Button";
import Dropdown from "../Dropdown/Dropdown";
import SavePopup from "../SavePopup/SavePopup";
import { DragDropContext } from '@hello-pangea/dnd';

export default function PlannerBoard({ getCourseInfo, courseOptions, plan, getEval, onAddSemester, onDeleteSemester, onUpdatePlan, handleDragCourse }) {
    const apiUrl = import.meta.env.VITE_API_URL;
    
    const [selectedCourse, setSelectedCourse] = useState("")
    const [selectedSemNumber, setSelectedSemNumber] = useState(1)
    const [popupVisible, setPopupVisible] = useState(false);
    const [savedId, setSavedId] = useState("");

    const getSemesterRange = () => {
        let range = []
        for (var i = 1; i <= plan.length; i++) {
            range.push(i);
        }
        return range;
    }

    const onClickAdd = () => {
        onUpdatePlan(selectedSemNumber, selectedCourse, true);
        setSelectedCourse("");
    }

    const onDeleteCourse = (semNumber, course) => {
        onUpdatePlan(semNumber, course, false);
    }

    const onDeleteSem = (num) => {
        if (selectedSemNumber == plan.length) {
            if (plan.length == 1) {
                setSelectedSemNumber(1);
            }            else {
            setSelectedSemNumber(selectedSemNumber - 1);
            }
        }
        onDeleteSemester(num);
    }

    const onSave = () => {
        async function putPlan(plan) {
            const res = await fetch(apiUrl + "api/plans/", {
                method: 'POST',
                body: JSON.stringify({
                    "plan": plan,
                })
            })
            const data = await res.json();
            return data;
        }

        async function updatePopup() {
            const res = await putPlan(plan);
            if ("id" in res) {
                setSavedId(res.id);
            setPopupVisible(true);
            }
        }
        
        updatePopup();

        return;
    }

    return(
        <div className={styles.container}>
            <div className={styles.topPanel}>
                <TextInput placeholder={"Add a course"} options={courseOptions} onSubmitPk={(pk)=>setSelectedCourse(pk)} />
                {selectedCourse && <CourseCard courseCode={selectedCourse} courseInfo={getCourseInfo(selectedCourse)} />}
                <div className={selectedCourse ? styles.visible : styles.hidden}>
                    {plan.length > 0 && <Button onClick={onClickAdd}>Add To Semester</Button>}
                    <Dropdown options={getSemesterRange()} onChangeSelected={(value) => setSelectedSemNumber(value)} dropDownValue={selectedSemNumber} ></Dropdown>
                </div>
            </div>
            <div className={styles.bottomPanel}>
                <DragDropContext
                    // onDragStart={this.onDragStart}
                    // onDrageUpdate={this.onDragUpdate}
                    onDragEnd={result => handleDragCourse(result)}
                >
                    <div className={styles.semesters}>
                        {plan.map(((semester, index)=>
                                    <SemesterCard
                                        key={semester.number}
                                        number={semester.number}
                                        courses={semester.courses}
                                        getCourseInfo={getCourseInfo}
                                        getEval={getEval}
                                        onDeleteCourse={onDeleteCourse}
                                        onDeleteSemester={onDeleteSem} 
                                        droppableId={index.toString()}
                                    />
                        ))}
                    </div>
                </DragDropContext>
                <div className={styles.bottomButtons}>
                    <Button onClick={onAddSemester}>Add a Semester</Button>
                    <Button onClick={onSave}>Save</Button>
                </div>
                <div className={popupVisible ? styles.savePopup : styles.hidden}>
                    <SavePopup planId={savedId} onClose={()=> {setPopupVisible(false)}}></SavePopup>
                </div>
            </div>
        </div>
    );
}