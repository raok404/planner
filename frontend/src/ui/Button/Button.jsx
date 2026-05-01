import styles from "./Button.module.css"

export default function Button({ children, onClick, buttonStyle="medium" }) {
    const style = styles[buttonStyle];
    return (
        <button className={style} onClick={onClick}>{children}</button>
    );
}