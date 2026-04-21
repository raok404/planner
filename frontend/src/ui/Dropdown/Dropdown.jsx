export default function Dropdown({ options, onChangeSelected }) {
    return (
        <div>
            <select onChange={(e)=> {onChangeSelected(e.target.value)}}>
                {options.map((item)=> (
                    <option value={item} key={item}>{item}</option>
                ))}
            </select>
        </div>
    );
}