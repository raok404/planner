export class Node {
    /**
     * Node in the boolean expression tree.
     * type: "AND", "OR", "COURSE", or "OTHER"
     * value: course or requirement (empty for AND/OR/OTHER)
     * children: array of child nodes
     */
    constructor(nodeType, val = "") {
        this.type = nodeType;
        this.value = val;
        this.children = [];
    }

    addChild(newNode) {
        this.children.push(newNode);
    }

    evaluate(coursesTaken) {
        if (this.type === "COURSE") {
            return coursesTaken.includes(this.value);
        } else if (this.type === "AND") {
            for (const child of this.children) {
                if (child.type === "OTHER") return true;
                if (!child.evaluate(coursesTaken)) return false;
            }
            return true;
        } else if (this.type === "OR") {
            for (const child of this.children) {
                if (child.type === "OTHER") return false;
                if (child.evaluate(coursesTaken)) return true;
            }
            return false;
        } else {
            return false;
        }
    }

    evaluateDetail(coursesTaken) {
        let result = {"eligible": true, "satisfied": [], "missing": [], "other": false}
        if (this.type === "COURSE") {
            if (coursesTaken.includes(this.value) || coursesTaken.includes(this.value+"C")) {
                result.satisfied.push(this.value)
            }
            else {
                result.eligible = false
                result.missing.push(this.value)
            }
        } else if (this.type === "AND") {
            for (const child of this.children) {
                if (child.type === "OTHER") {
                    result.other = true;
                    continue;
                }
                const childResult = child.evaluateDetail(coursesTaken);
                if (!childResult.eligible) {
                    result.eligible = false;
                }
                if (childResult.other) {
                    result.other = true;
                }
                result.satisfied.push(...childResult.satisfied)
                result.missing.push(...childResult.missing)
            }
        } else if (this.type === "OR") {
            let unsatisfied = []
            let atLeastOneTrue = false;
            for (const child of this.children) {
                if (child.type === "OTHER") {
                    result.other = true;
                    continue;
                }
                const childResult = child.evaluateDetail(coursesTaken);
                if (childResult.eligible) {
                    atLeastOneTrue = true;
                    result.satisfied.push(...childResult.satisfied)
                }
                if (childResult.other) {
                    result.other = true;
                }
                unsatisfied.push(...childResult.missing);
            }
            if (!atLeastOneTrue) {
                result.eligible = false;
                result.missing.push(...unsatisfied)
            }
        }
        return result;
    }

    collapseOther() {
        if (this.children.length === 0) {
            return this;
        }

        const collapsed = new Node(this.type);
        let otherChild = false;

        for (const child of this.children) {
            if (child.type === "OTHER") {
                if (otherChild) continue;
                collapsed.addChild(child);
                otherChild = true;
            } else if (child.type === "COURSE") {
                collapsed.addChild(child);
            } else {
                const collapsedChild = child.collapseOther();

                if (collapsedChild.type === "OTHER") {
                    if (otherChild) continue;
                    collapsed.addChild(collapsedChild);
                    otherChild = true;
                    continue;
                }

                collapsed.addChild(collapsedChild);
            }
        }

        if (collapsed.children.length === 1) {
            return collapsed.children[0];
        }

        return collapsed;
    }

    print(tabCount = 0) {
        const indent = "\t".repeat(tabCount);

        if (this.children.length > 0) {
            console.log(indent + this.type + " (");
            for (const child of this.children) {
                child.print(tabCount + 1);
            }
            console.log(indent + ")");
        } else {
            console.log(indent + `${this.value}/${this.type}`);
        }
    }

    getDictRepr() {
        if (this.children.length > 0) {
            return {
                type: this.type,
                children: this.children.map(child => child.getDictRepr())
            };
        } else {
            return {
                type: this.type,
                value: this.value
            };
        }
    }

    getJSON() {
        return JSON.stringify(this.getDictRepr());
    }

    static getRootFromJSON(tree) {
        if (typeof tree === "string") {
            tree = JSON.parse(tree);
        }

        if (tree.type === "OTHER" || tree.type === "COURSE") {
            return new Node(tree.type, tree.value);
        }

        const root = new Node(tree.type);

        for (const child of tree.children) {
            root.addChild(Node.getRootFromJSON(child));
        }

        return root;
    }
}