
class Course:
    def __init__(self, name_str, code_str):
        self.name = name_str
        self.code = code_str
        self.prereqs = []
        self.coreqs = []

    def get_name(self):
        return self.name
    def get_code(self):
        return self.code
    def get_prereqs(self):
        return self.prereqs
    def get_coreqs(self):
        return self.coreqs
    def add_prereq(self, course):
        self.prereqs.append(course)
    def add_coreq(self, course):
        self.coreqs.append(course)

class Major:
    def __init__(self, name_str, url_str, college_str):
        self.college = college_str
        self.name = name_str
        self.url = url_str
        self.courses = []
        self.electives = []
