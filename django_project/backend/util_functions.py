from .prereq_parser import Node, Normalizer, RecursiveDescentParser

def get_prereq_tree_json(prereqs: str):
    tokens = Normalizer.get_parser_input(prereqs)
    tree:Node = RecursiveDescentParser(tokens).get_node()
    simplified_tree = tree.collapse_other()
    return simplified_tree.get_json()