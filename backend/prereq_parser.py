import re

class Node:
    def __init__(self, node_type, val=None):
        self.type = node_type # "AND", "OR", "CONDITION"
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

class PrereqParser:
    course_code_pattern = r'\D{3} \d{3,4}'

    def parse():
        return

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