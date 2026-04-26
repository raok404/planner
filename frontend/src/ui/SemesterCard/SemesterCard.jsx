import styles from "./SemesterCard.module.css"

export default function SemesterCard({ number, courses }) {
    return(
        <div>
            <div>
                Semester {number}
            </div>
            <div>
                {courses}
            </div>
        </div>
    );
}