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
                <div className={styles.dropdownContainer}>
                    <p>Explore programs</p>
                    <Dropdown options={["major", "minor", "certificate"]} onChangeSelected={onChangeProgramOption} />
                </div>
                <div className={styles.inputContainer}>
                    <TextInput placeholder={"Search " + selectedProgramType + "s"} options={programOptions.filter(item=> {return item.type==selectedProgramType})} onSubmitPk={onChangeSelectedProgram}/>
                </div>
            </div>
            {programInfo && <div className={styles.programInfo}>
                <ProgramInfo programInfo={programInfo} getCourseInfo={getCourseInfo} />
            </div>}
        </div>
    );
}