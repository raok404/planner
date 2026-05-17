import styles from "./About.module.css"

export default function About() {
    return (
        <div className={styles.aboutContent}>
            <p>Thanks for checking out Gator Planner! This was built for fun and is not affiliated with UF.</p>
            <p>Please consult with an advisor with any schedule questions.</p>
            <br></br>
            <p>If you have any suggestions for how to improve Gator Planner, feel free to send them here:</p>
            <a href="mailto:ufgatorplanner@gmail.com">ufgatorplanner@gmail.com</a>
        </div>
    )
}