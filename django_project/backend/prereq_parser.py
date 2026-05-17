import re
import json

class Node:
    """Node in the boolean expression tree.
    self.type can be AND, OR, or PREREQ
    self.value will equal the prereq course or requirement (None if type is AND or OR)
    self.children is a list of children. should be empty if node type is PREREQ
    """
    def __init__(self, node_type, val=""):
        self.type = node_type # "AND", "OR", "COURSE", or "OTHER"
        self.value = val # if AND or OR or OTHER type node, has no value
        self.children = []
    
    def add_child(self, new_node):
        self.children.append(new_node)

    def evaluate(self, courses_taken):
        if self.type == "COURSE":
            return self.value in courses_taken
        elif self.type == "AND":
            for child in self.children:
                if child.type == "OTHER":
                    return True
                if not child.evaluate(courses_taken):
                    return False
            return True
        elif self.type == "OR":
            for child in self.children:
                if child.type == "OTHER":
                    return False
                if child.evaluate(courses_taken):
                    return True
            return False
        else:
            print("Not a valid node")
            return False
        
    def collapse_other(self):
        if not self.children:
            return self
        collapsed = Node(self.type)
        if self.children:
            other_child = False
            for child in self.children:
                if child.type == "OTHER":
                    if other_child:
                        continue
                    collapsed.add_child(child)
                    other_child = True
                elif child.type == "COURSE":
                    collapsed.add_child(child)
                else:
                    collapsed_child = child.collapse_other()
                    if collapsed_child.type == "OTHER":
                        if other_child:
                            continue
                        collapsed.add_child(collapsed_child)
                        other_child = True
                        continue
                    collapsed.add_child(collapsed_child)
            
            if len(collapsed.children) == 1:
                return collapsed.children[0]
            

        return collapsed


    def print(self, tab_count=0):
        if self.children:
            print("\t" * tab_count + self.type + " (")
            for child in self.children:
                child.print(tab_count = tab_count+1)
            print("\t" * tab_count + ")")
        else:
            print("\t" * tab_count + self.value + "/" + self.type)

    def get_dict_repr(self):
        if self.children:
            node_dict = {"type": self.type, "children": []}
            for child in self.children:
                node_dict["children"] += [child.get_dict_repr()]
            return node_dict
        else:
            return {"type": self.type, "value": self.value}
    
    def get_json(self):
        return json.dumps(self.get_dict_repr())
    
    @classmethod
    def get_root_from_json(cls, tree: dict):
        if (isinstance(tree, str)):
            tree = json.loads(tree)
        if tree.get("type") == "OTHER" or tree.get("type") == "COURSE":
            return cls(tree["type"], tree["value"])
        
        root = cls(tree["type"])
        for child in tree["children"]:
            root.add_child(cls.get_root_from_json(child))

        return root

class PrereqString:
    def __init__(self, prereq_str:str):
        self.uncleaned_str = prereq_str
        self.prereq_tokens = self.get_parser_input(prereq_str)
        self.prereq_str = self.get_parseable_string(prereq_str)
        self.resolve_index = 0

    def check_valid_parenthesis(self, string:str) -> bool : 
        if string.count(")") != string.count("("):
            return False
        return True
    
    def fix_parenthesis(self, string:str) -> str :
        if string.count(")") < string.count("("):
            diff = string.count("(") - string.count(")")
            return string + diff * ")"
        elif string.count("(") < string.count(")"):
            diff = string.count(")") - string.count("(")
            return diff * "(" + string
        return string

    def contains_course_code(self, string:str) -> bool :
            course_code_pattern = r'(([A-Z]{3}) ([\dX]{4}[A-Z]?))'
            course_code_pattern_no_space = r'[A-Z]{3}[\dX]{4}[A-Z]?'
            regex = re.compile(course_code_pattern)
            regex_no_space = re.compile(course_code_pattern_no_space)
            if regex.search(string) or regex_no_space.search(string):
                matches = re.findall(course_code_pattern, string=string)

                return True
            else:
                return False

    def is_course_code(self, string:str) -> bool :
        course_code_pattern = r'^[A-Z]{3}[\dX]{4}[A-Z]?$'
        regex = re.compile(course_code_pattern)
        if regex.search(string):
            return True
        else:
            return False
            
    def beginning_course_code(self, string:str) -> str :
        '''If the string begins with a course code, returns the course code. Otherwise, returns "".'''
        
        course_code_pattern = r'^[A-Z]{3}[\dX]{4}[A-Z]?'
        regex = re.compile(course_code_pattern)
        match = regex.search(string)
        if match:
            return match.group(0)
        else:
            return ""

    def begins_w_and(self, string:str) -> bool :
        and_pattern = r'^AND\s'
        regex = re.compile(and_pattern)
        if regex.search(string):
            return True
        return False

    def begins_w_or(self, string:str) -> bool :
        or_pattern = r'^OR\s'
        regex = re.compile(or_pattern)
        if regex.search(string):
            return True
        return False

    def prenormalize(self, string) -> str:
            if not string:
                return string
            
            if not self.contains_course_code(string):
                return "OTHER"

            # make course codes into one block, like COP3503C (no space between)
            string = string.upper()
            course_plus_l_pattern = r'([A-Z]{3}) ([\dX]{4})\+L'
            result = re.sub(course_plus_l_pattern, r'\1\2 AND \1\2L', string)
            course_code_pattern = r'([A-Z]{3}) ([\dX]{4}[A-Z]?)'
            result = re.sub(course_code_pattern, r'\1\2', result)
            result = result.replace("[", "(")
            result = result.replace("]", ")")
            result = result.replace("&", "AND")
            result = result.replace(" + ", " AND ")
            result = result.strip(".")
            result = result.strip()

            if not self.check_valid_parenthesis(result):
                result = self.fix_parenthesis(result)

            return result.upper()

    def extract_tokens(self, string:str) -> list:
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

            course = self.beginning_course_code(string[index:])
            if course and (index == 0 or (index > 0 and not string[index-1].isalpha())):
                index += len(course)
                tokens.append(course)
                continue

            if self.begins_w_and(string[index:]):
                index += 3
                tokens.append("AND")
                continue

            if self.begins_w_or(string[index:]):
                index += 2
                tokens.append("OR")
                continue

            if self.begins_w_and(string[index+1:]):
                index += 4
                continue
            if self.begins_w_or(string[index+1:]):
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

    def resolve_delim(self, token_list:list) -> list:
        if "DELIMITER" not in token_list:
            self.resolve_index += len(token_list)
            return token_list
        tokens = []
        while self.resolve_index < len(token_list):
            if token_list[self.resolve_index] == "(":
                tokens += "("
                self.resolve_index += 1
                resolved = self.resolve_delim(token_list)
                tokens += resolved
                tokens.append(")")
                self.resolve_index += 1
                continue
            if token_list[self.resolve_index] == ")":
                return (tokens)
            if token_list[self.resolve_index] == "DELIMITER":
                if self.resolve_index + 1 == len(token_list):
                    return tokens
                if token_list[self.resolve_index + 1] == "AND":
                    self.resolve_index += 1
                    continue
                elif token_list[self.resolve_index + 1] == "OR":
                    self.resolve_index += 1
                    continue
                j = self.resolve_index + 1
                or_found = False
                while (j < len(token_list) and token_list[j] != ")"):
                    if token_list[j] == "OR":
                        or_found = True
                        break
                    j += 1
                if or_found:
                    tokens.append("OR")
                else:
                    tokens.append("AND")
                self.resolve_index += 1
                continue
            tokens.append(token_list[self.resolve_index])
            self.resolve_index += 1
                

        return tokens

    def get_resolved_delim(self, token_list:list) -> list:
        self.resolve_index = 0
        return self.resolve_delim(token_list)

    def make_parseable(self, list:list):
        tokens = []

        # fix spacing like COP2002 OTHER AND CDN3002
        index = 0
        while index < len(list):
            if len(tokens) == 0:
                tokens.append(list[index])
                index += 1
                continue
            if list[index] == "OTHER":
                if tokens[-1] == "OTHER" or self.is_course_code(tokens[-1]) or tokens[-1] == ")":
                    tokens.append("AND")
                    tokens.append(list[index])
                    index += 1
                    continue
                else:
                    tokens.append(list[index])
                    index += 1
                    continue
            elif self.is_course_code(list[index]):
                if tokens[-1] == "OTHER" or self.is_course_code(tokens[-1]):
                    tokens.append("AND")
                    tokens.append(list[index])
                    index += 1
                    continue
                else:
                    tokens.append(list[index])
                    index += 1
                    continue
            elif list[index] == "(":
                if tokens[-1] == "OTHER" or self.is_course_code(tokens[-1]):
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


    def get_parser_input(self, string:str) -> list :
        return self.make_parseable(self.get_resolved_delim(self.extract_tokens(self.prenormalize(string))))

    def get_parseable_string(self, string: str) -> str :
        return " ".join(self.get_parser_input(string))

class Normalizer:
    def get_parseable_string(string: str) -> str:
        obj = PrereqString(string)
        return obj.prereq_str
    
    def get_parser_input(string: str) -> list :
        obj = PrereqString(string)
        return obj.prereq_tokens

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
            if value == "OTHER":
                return Node("OTHER")
            return Node("COURSE", value)
        
    def print_tree(self):
        self.parse_expr().print()

    def get_node(self):
        return self.parse_expr()