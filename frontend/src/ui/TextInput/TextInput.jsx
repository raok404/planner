import { useState } from "react"
import styles from "./TextInput.module.css"

export default function TextInput({ options, placeholder, onSubmitPk }) {
    options = [{"name": "CS", "id": 1}, {"name": "Biology", "id": 2}, {"name": "APK", "id": 3}, {"name": "Agricultural Sciences", "id": 4}]

    const [value, setValue] = useState("")
    const [pk, setPk] = useState(0)

    const onChange = (e) => {
        setValue(e.target.value)
    }

    const onItemClick = (item) => {
        setValue(item.name);
        setPk(item.id);
        onSubmit(item.id);
    }

    const onSubmit = (pk) => {
        console.log(pk);
    }

    return (
    <div className="searchContainer">
        <div className="searchBar">
            <input type="text" placeholder={placeholder} value={value} onChange={onChange}>
            </input>
        </div>
        <div className="dropdown">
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