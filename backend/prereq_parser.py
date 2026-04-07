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
    def contains_course_code(string:str) -> bool :
            course_code_pattern = r'(([A-Z]{3}) (\d{4}[A-Z]?))'
            course_code_pattern_no_space = r'[A-Z]{3}\d{4}[A-Z]?'
            regex = re.compile(course_code_pattern)
            regex_no_space = re.compile(course_code_pattern_no_space)
            if regex.search(string) or regex_no_space.search(string):
                matches = re.findall(course_code_pattern, string=string)

                return True
            else:
                return False

    def is_course_code(string:str) -> bool :
        course_code_pattern = r'^[A-Z]{3}\d{4}[A-Z]?$'
        regex = re.compile(course_code_pattern)
        if regex.search(string):
            return True
        else:
            return False
            
    def beginning_course_code(string:str) -> str :
        '''If the string begins with a course code, returns the course code. Otherwise, returns "".'''
        
        course_code_pattern = r'^[A-Z]{3}\d{4}[A-Z]?'
        regex = re.compile(course_code_pattern)
        match = regex.search(string)
        if match:
            return match.group(0)
        else:
            return ""

    def begins_w_and(string:str) -> bool :
        and_pattern = r'^AND\s'
        regex = re.compile(and_pattern)
        if regex.search(string):
            return True
        return False

    def begins_w_or(string:str) -> bool :
        or_pattern = r'^OR\s'
        regex = re.compile(or_pattern)
        if regex.search(string):
            return True
        return False

    def prenormalize(string)->str:
            if not string:
                return string
            
            if not Normalizer.contains_course_code(string):
                return "OTHER"

            # make course codes into one block, like COP3503C (no space between)
            string = string.upper()
            course_code_pattern = r'([A-Z]{3}) (\d{4}[A-Z]?)'
            result = re.sub(course_code_pattern, r'\1\2', string)
            result = result.replace("[", "(")
            result = result.replace("]", ")")
            result = result.replace("&", "AND")
            result = result.strip(".")
            result = result.strip()

            return result.upper()

    def extract_tokens(string:str)->list:
        # everything should become COURSECODE, AND, OR, or DELIM
        tokens = []
        index = 0
        while index < len(string):
            if string[index] == "(" or string[index] == ")":
                tokens.append(string[index])
                index += 1
                continue
            if string[index] == " ":
                index += 1
                continue
            if string[index] == ";":
                index += 1
                tokens.append("DELIMITER")
                continue

            course = Normalizer.beginning_course_code(string[index:])
            if course:
                index += len(course)
                tokens.append(course)
                continue

            if Normalizer.begins_w_and(string[index:]):
                index += 3
                tokens.append("AND")
                continue

            if Normalizer.begins_w_or(string[index:]):
                index += 2
                tokens.append("OR")
                continue

            if Normalizer.begins_w_and(string[index+1:]):
                index += 4
                continue
            if Normalizer.begins_w_or(string[index+1:]):
                index += 3
                continue

            if len(tokens) == 0:
                tokens.append("OTHER")
                index += 1
                continue
            if tokens[-1] == "OTHER":
                index += 1
                continue
            else:
                tokens.append("OTHER")
                index += 1
                continue
        
        return tokens

    def resolve_delim(list:list, index=0):
        tokens = []
        while index < len(list):
            if list[index] == "(":
                tokens += "("
                resolved = Normalizer.resolve_delim(list, index=index + 1)
                index = resolved[1]
                tokens += resolved[0]
                tokens.append(")")
                index += 1
                continue
            if list[index] == ")":
                return (tokens, index)
            if list[index] == "DELIMITER":
                if index + 1 == len(list):
                    return tokens
                if list[index + 1] == "AND":
                    index += 1
                    continue
                elif list[index + 1] == "OR":
                    index += 1
                    continue
                j = index + 1
                or_found = False
                while (j < len(list) and list[j] != ")"):
                    if list[j] == "OR":
                        or_found = True
                        break
                    j += 1
                if or_found:
                    tokens.append("OR")
                else:
                    tokens.append("AND")
                index += 1
                continue

            tokens.append(list[index])
            index += 1
                

        return tokens

    def make_parseable(list:list):
        tokens = []

        # fix spacing like COP2002 OTHER AND CDN3002
        index = 0
        while index < len(list):
            if len(tokens) == 0:
                tokens.append(list[index])
                index += 1
                continue
            if list[index] == "OTHER":
                if tokens[-1] == "OTHER" or Normalizer.is_course_code(tokens[-1]):
                    tokens.append("AND")
                    tokens.append(list[index])
                    index += 1
                    continue
                else:
                    tokens.append(list[index])
                    index += 1
                    continue
            elif Normalizer.is_course_code(list[index]):
                if tokens[-1] == "OTHER" or Normalizer.is_course_code(tokens[-1]):
                    tokens.append("AND")
                    tokens.append(list[index])
                    index += 1
                    continue
                else:
                    tokens.append(list[index])
                    index += 1
                    continue
            elif list[index] == "(":
                if tokens[-1] == "OTHER" or Normalizer.is_course_code(tokens[-1]):
                    tokens.append("AND")
                    tokens.append(list[index])
                    index += 1
                    continue
                else:
                    tokens.append(list[index])
                    index += 1
                    continue
            else:
                tokens.append(list[index])
                index += 1
                continue
        
        return tokens


    def get_parser_input(string:str) -> list :
        return Normalizer.make_parseable(Normalizer.resolve_delim(Normalizer.extract_tokens(Normalizer.prenormalize(string))))

    def get_parseable_string(string: str) -> str :
        return " ".join(Normalizer.get_parser_input(string))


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