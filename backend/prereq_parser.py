import re

class Node:
    """Node in the boolean expression tree.
    self.type can be AND, OR, or PREREQ
    self.value will equal the prereq course or requirement (None if type is AND or OR)
    self.children is a list of children. should be empty if node type is PREREQ
    """
    def __init__(self, node_type, val=None):
        self.type = node_type # "AND", "OR", "PREREQ"
        self.value = val # if AND or OR type node, has no value
        self.children = []
    
    def add_child(self, new_node):
        self.children.append(new_node)

    def evaluate(self):
        # will recursively call evaluate on children
        pass

    def print(self, tab_count=0):
        if self.children:
            print("\t" * tab_count + self.type + " (")
            for child in self.children:
                child.print(tab_count = tab_count+1)
            print("\t" * tab_count + ")")
        else:
            print("\t" * tab_count + self.value)

class Normalizer:
    def normalize(string:str):
        result = string.upper()
        result = result.strip()
        result = result.strip("\"")
        result = result.strip(".")
        result = result.replace(", AND", "AND")
        result = result.replace(",", "AND")
        result = result.replace("&", "AND")

        # make course codes into one block, like COP3503C (no space between)
        course_code_pattern = r'([A-Z]{3}) (\d{4}[A-Z]?)'
        result = re.sub(course_code_pattern, r'\1\2', result)

        # add a space before / after parenthesis
        left_par_pattern = r'\((\S)'
        right_par_pattern = r'(\S)\)'
        result = re.sub(left_par_pattern, r'( \1', result)
        result = re.sub(right_par_pattern, r'\1 )', result)

        return result
        
def contains_course_code(string:str) -> bool :
        course_code_pattern = r'((\D{3}) (\d{4}\S?))'
        regex = re.compile(course_code_pattern)
        if regex.search(string):
            matches = re.findall(course_code_pattern, string=string)
            print(matches)
            return True
        else:
            return False

class Parser:
    def __init__(self, token_list):
        self.tokens = token_list
        self.index = 0

    def parse_prereq(self):
        value = self.tokens[self.index]

        if value == "(":
            self.index += 1
            return self.parse()
        return Node(node_type="PREREQ", val=value)


    def parse_or(self, lhs=None):
        if not lhs:
            lhs = self.parse_prereq()
        self.index += 1

        if lhs.type=="OR":
            self.index += 1
            rhs = self.parse_prereq()

            lhs.add_child(rhs)
            return lhs
        
        else:
            or_node = Node(node_type="OR")
            self.index += 1

            rhs = self.parse_prereq()

            or_node.add_child(lhs)
            or_node.add_child(rhs)

            return or_node

    def parse_and(self, lhs=None):
        if not lhs:
            lhs = self.parse_prereq()
        self.index += 1

        if lhs.type=="AND":
            self.index += 1
            rhs = self.parse_prereq()

            lhs.add_child(rhs)
            return lhs
        
        else:
            and_node = Node(node_type="AND")
            self.index += 1

            rhs = self.parse_prereq()

            and_node.add_child(lhs)
            and_node.add_child(rhs)

            return and_node


    def parse(self):
        root = None

        if len(self.tokens) == 1:
            return Node("PREREQ", self.tokens[0])

        while (self.index < len(self.tokens)):
            curr_token = self.tokens[self.index]

            if curr_token == "(":
                root = self.parse_prereq()
            elif curr_token == ")" or self.index == len(self.tokens) - 1:
                return root
            else:
                next_token = self.tokens[self.index + 1]
                if next_token == ")":
                    self.index +=1
                    return root
                if next_token == "OR":
                    root = self.parse_or(root)
                elif next_token == "AND":
                    root = self.parse_and(root)

        return root

# test = Parser(["(", "ACB1000", "OR", "DEF2000", "OR", "ACP1233", ")", "AND", "(", "EFG3000", "OR", "GHS2020", ")"])
# test.parse().print()

# test = Parser(["(", "ACB1000", "AND", "DEF2000", "AND", "ACP1233", ")", "OR", "(", "EFG3000", "AND", "GHS2020", ")"])
# test.parse().print()

# test = Parser(["(", "ACB1000", "AND", "DEF2000", ")", "OR", "(", "EFG3000", "AND", "GHS2020", ")"])
# test.parse().print()

# test = Parser(["(", "ACB1000", "AND", "DEF2000", ")"])
# test.parse().print()

# test = Parser(["DEF2000", "OR", "(", "EFG3000", "AND", "GHS2020", ")"])
# test.parse().print()
        


# grammar
# BOOL_TREE -> EXPRESSION | PARENTHESIS EXPRESSION
# PARENTHESIS -> (EXPRESSION)
# EXPRESSION -> AND_EXPRESSION | OR_EXPRESSION | PREREQ
# AND_EXPRESSION -> PREREQ AND PREREQ | PREREQ AND PARENTHESIS | PARENTHESIS AND PARENTHEIS
# OR_EXPRESSION -> PREREQ OR PREREQ | PREREQ OR PARENTHESIS | PARENTHESIS OR PARENTHESIS
# PREREQ -> STRING