import styles from "./PlannerBoard.module.css"
import TextInput from "../TextInput/TextInput";

export default function PlannerBoard({ courses, courseOptions }) {
    return(
        <div>
            <div className="topPanel">
                <TextInput placeholder={"Add a course"} options={courseOptions} onSubmitPk={(pk)=> console.log(pk)} />
            </div>
        </div>
    );
}