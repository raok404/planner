import style from "./Home.module.css"
import TextInput from "../../ui/TextInput/TextInput";

export default function Home() {
    return (
        <div className={style.contentWrapper}>
            <div className={style.spacer}></div>
            <div className={style.main}>
                <div className={style.mainText}>
                    Planning Made Simple
                </div>
                <TextInput placeholder={"Search majors"}/>
            </div>
        </div>
    );
}