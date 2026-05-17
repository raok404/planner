import styles from "./SavePopup.module.css"
import Button from "../Button/Button"

export default function SavePopup({ planId, onClose }) {
    const homeUrl = window.location.origin;
    async function copyLink() {
        try {
            await navigator.clipboard.writeText(`${homeUrl}/${planId}`);
        }
        catch (err) {
            console.error("Failed to copy link- ", err);
        }
    }

    return (
        <div>
            <div className={styles.top}>
                <Button buttonStyle="small" onClick={copyLink}>Copy link to save/share</Button>
                <Button buttonStyle="small" onClick={onClose}>x</Button>
            </div>
            <br></br>
            {homeUrl}/{planId}
        </div>
    )
}