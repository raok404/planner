import styles from "./SidePanel.module.css"
import TextInput from "../TextInput/TextInput";
import Dropdown from "../Dropdown/Dropdown";
import { useState } from "react";

export default function SidePanel({ programOptions }) {
    const [searchOption, setSearchOption] = useState("major")
    const onChangeSearchOption = (option) => {
        setSearchOption(option);
    }

    return (
        <div>
            <div className={styles.topPanel}>
                <div className={styles.inputContainer}>
                    <TextInput placeholder={"Search majors"} options={programOptions.filter(item=> {return item.type==searchOption})}/>
                </div>
                <div className={styles.dropdownContainer}>
                    <Dropdown options={["major", "minor", "certificate"]} onChangeSelected={onChangeSearchOption} />
                </div>
            </div>
        </div>
    );
}