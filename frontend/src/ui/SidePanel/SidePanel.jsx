import styles from "./SidePanel.module.css"
import TextInput from "../TextInput/TextInput";
import Dropdown from "../Dropdown/Dropdown";
import ProgramInfo from "../ProgramInfo/ProgramInfo";
import { useState } from "react";

export default function SidePanel({ programOptions, onChangeSelectedProgram, programInfo, getCourseInfo }) {
    const [selectedProgramType, setSelectedProgramType] = useState("major")
    const onChangeProgramOption = (option) => {
        setSelectedProgramType(option);
    }

    return (
        <div className={styles.container}>
            <div className={styles.topPanel}>
                <div className={styles.inputContainer}>
                    <TextInput placeholder={"Search majors"} options={programOptions.filter(item=> {return item.type==selectedProgramType})} onSubmitPk={onChangeSelectedProgram}/>
                </div>
                <div className={styles.dropdownContainer}>
                    <Dropdown options={["major", "minor", "certificate"]} onChangeSelected={onChangeProgramOption} />
                </div>
            </div>
            <div className={styles.programInfo}>
                <ProgramInfo programInfo={programInfo} getCourseInfo={getCourseInfo} />
            </div>
        </div>
    );
}