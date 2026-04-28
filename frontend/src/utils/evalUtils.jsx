export function combinePrereqCoreq(prereqEval, coreqEval) {
    let evalStatus = {"eligible": (prereqEval.eligible && coreqEval.eligible), "satisfied": [], "missing": [], "other": (prereqEval.other || coreqEval.other)};

    evalStatus.satisfied = [...prereqEval.satisfied, ...coreqEval.satisfied];
    evalStatus.missing = [...prereqEval.missing, ...coreqEval.missing];

    return evalStatus;
}