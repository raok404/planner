import { useState } from "react";

export default function Dropdown({ options, onChangeSelected }) {
    const [dropDownValue, setDropDownValue] = useState(options[0])

    const update = (value) => {
        setDropDownValue(value);
        onChangeSelected(value);
    }

    return (
        <div>
            <select onChange={(e)=> update(e.target.value)}>
                {options.map((item)=> (
                    <option value={item} key={item}>{item}</option>
                ))}
            </select>
        </div>
    );
}