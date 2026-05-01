import { useState, useEffect } from "react"
import styles from "./TextInput.module.css"

export default function TextInput({ options, placeholder, onSubmitPk }) {
    
    const [value, setValue] = useState("")

    const onChange = (e) => {
        setValue(e.target.value)
    }

    const onItemClick = (item) => {
        setValue(item.name);
        onSubmit(item.id);
    }

    const onSubmit = (pk) => {
        onSubmitPk(pk);
        setValue("")
    }

    let dropdownStyle = `${styles.dropdownContainer}`

    useEffect(()=> {
        if (value == "") {
            `${styles.dropdownContainer} ${styles.hidden}`
        }
    }, [value])

    return (
    <div className={styles.searchContainer}>
        <div className={styles.searchBar}>
            <textarea rows="1" placeholder={placeholder} value={value} onChange={onChange}>
            </textarea>
        </div>
        <div className={dropdownStyle}>
            {   value &&
                options.filter(item => {
                    const searchTerm = value.toLowerCase();
                    const optionName = item.name.toLowerCase();

                    return searchTerm && optionName.startsWith(searchTerm);
                })
                .map((item)=> (
                    <div onClick={() => onItemClick(item)} className={styles.dropdownItem} key={item.id}>{item.name}</div>
                ))
            }
        </div>
    </div>
    );
}