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

    def evaluate(self, courses_taken):
        if self.type == "PREREQ":
            return self.value in courses_taken
        elif self.type == "AND":
            for child in self.children:
                if child.value == "OTHER":
                    return True
                if not child.evaluate(courses_taken):
                    return False
            return True
        elif self.type == "OR":
            for child in self.children:
                if child.value == "OTHER":
                    return False
                if child.evaluate(courses_taken):
                    return True
            return False
        else:
            print("Not a valid node")
            return False

    def print(self, tab_count=0):
        if self.children:
            print("\t" * tab_count + self.type + " (")
            for child in self.children:
                child.print(tab_count = tab_count+1)
            print("\t" * tab_count + ")")
        else:
            print("\t" * tab_count + self.value)

class Normalizer:
    def normalize(string)->str:
        if not string:
            return string
        
        if not contains_course_code(string):
            return "OTHER"
        
        result = string.upper()
        result = result.strip()
        result = result.strip("\"")
        result = result.strip(".")
        result = result.replace(",", " AND ")
        result = result.replace(";", " AND ")
        result = result.replace("&", " AND ")
        result = result.replace("/", " AND ")
        result = result.replace("AND A ", "AND ")
        result = result.replace("  ", " ")
        result = result.replace("[", "(")
        result = result.replace("]", ")")

        # make course codes into one block, like COP3503C (no space between)
        course_code_pattern = r'([A-Z]{3}) (\d{4}[A-Z]?)'
        result = re.sub(course_code_pattern, r'\1\2', result)

        # add a space before / after parenthesis
        left_par_pattern = r'(\()'
        right_par_pattern = r'(\))'
        result = re.sub(left_par_pattern, r'( ', result)
        result = re.sub(right_par_pattern, r' )', result)

        # handling non-course conditions
        tokens = re.split(r' AND | OR |[A-Z]{3}\d{4}[A-Z]?|\(|\)', result)
        for token in tokens:
            if token.strip():
                token = token.strip(" ")
                result = result.replace(token, "OTHER")

        return result

    def clean_normalized_string(string)->list:
        '''Takes in normalized string and returns a cleaned list of tokens'''
        result:list = string.split()
        non_course_other = ("OR", "AND", "(", ")")
        for i in range(len(result) - 1, 0, -1):
            if result[i - 1] not in non_course_other and result[i] not in non_course_other:
                result.insert(i, "AND")
        return result

    def clean_normalize(string)->str:
        return " ".join(Normalizer.get_tokens(string))

    def get_tokens(string):
        return Normalizer.clean_normalized_string(Normalizer.normalize(string))
        
def contains_course_code(string:str) -> bool :
        course_code_pattern = r'((\D{3}) (\d{4}\S?))'
        regex = re.compile(course_code_pattern)
        if regex.search(string):
            matches = re.findall(course_code_pattern, string=string)

            return True
        else:
            return False

class LeftToRightParser:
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
        '''Parses a token list of (), AND, OR, and course codes. Evaluates from the left without operator precedence, and flattens consecutive ANDs and ORs.
            Returns the root node of the boolean tree.
        '''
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

        


# grammar
# Expression -> OrExp
# OrExp -> AndExp | AndExp OR OrExp
# AndExp -> Primary | AndExp AND Primary
# Primary -> Course | other prereq | ( Expression )

class RecursiveDescentParser:
    def __init__(self, token_list):
        self.tokens = token_list
        self.i = 0 # index

    def next(self):
        self.i += 1

    def in_bounds(self):
        return self.i < len(self.tokens)

    def curr_token(self):
        return self.tokens[self.i]

    def parse_expr(self):
        return self.parse_or()

    def parse_or(self):
        lhs = self.parse_and()
        
        while self.in_bounds() and self.curr_token() == "OR":
            self.next()

            rhs = self.parse_and()

            if lhs.type == ("OR"):
                if rhs.type != "OR":
                    lhs.add_child(rhs)
                else:
                    for child in rhs.children:
                        lhs.add_child(child)
            elif rhs.type == ("OR"):
                rhs.add_child(lhs)
                lhs = rhs
            else:
                or_node = Node("OR")
                or_node.add_child(lhs)
                or_node.add_child(rhs)
                lhs = or_node
        return lhs

    def parse_and(self):
        lhs = self.parse_primary()
        
        while self.in_bounds() and self.curr_token() == "AND":
            self.next()

            rhs = self.parse_primary()

            if lhs.type == ("AND"):
                if rhs.type != "AND":
                    lhs.add_child(rhs)
                else:
                    for child in rhs.children:
                        lhs.add_child(child)
            elif rhs.type == ("AND"):
                rhs.add_child(lhs)
                lhs = rhs
            else:
                and_node = Node("AND")
                and_node.add_child(lhs)
                and_node.add_child(rhs)
                lhs = and_node 
        return lhs

    def parse_primary(self):
        value = self.curr_token()
        if self.curr_token() == "(":
            self.next()
            inner = self.parse_expr()

            if self.curr_token() == ")":
                self.next()
            return inner

        else:
            self.next()
            return Node("PREREQ", value)
        
    def print_tree(self):
        self.parse_expr().print()

    def get_node(self):
        return self.parse_expr()