export default function Dropdown({ options, onChangeSelected, dropDownValue }) {

    const update = (value) => {
        onChangeSelected(value);
    }

    return (
        <div>
            <select onChange={(e)=> update(e.target.value)} value={dropDownValue}>
                {options.map((item)=> (
                    <option value={item} key={item}>{item}</option>
                ))}
            </select>
        </div>
    );
}