from bs4 import BeautifulSoup
from urllib.request import urlopen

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

class Program:
    def __init__(self, name_str, url_str, type_str):
        self.college = None
        self.name = name_str
        self.url = url_str
        self.courses = []
        self.electives = []
        self.type = type_str
    
    def print(self):
        print(f"{self.name} {self.type} in {self.college}, url: {self.url}")

class Crawler:
    def get_page(url):
        try:
            html = urlopen(url)
        except Exception:
            return None
        return BeautifulSoup(html, "html.parser")

class ProgramsWebsite:
    url = "https://catalog.ufl.edu/UGRD/programs/"
    
    def get_programs():
        soup = Crawler.get_page(ProgramsWebsite.url)
        program_divs = soup.find_all("div", class_="text-container")
        return program_divs

    def save_program(program_div):
        name = program_div.find("span", class_="title").get_text(strip=True)
        if " |" in name:
            name = name.split(" |")[0]
        type = program_div.find("span", class_="type").get_text(strip=True)
        if " |" in type:
            type = type.split(" |")[0]
        url = program_div.find("a", class_="learn-more").attrs.get("href", None)

        if (name and type and url):
            p = Program(name, url, type)
            return p

programs = ProgramsWebsite.get_programs()
for program in programs:
    ProgramsWebsite.save_program(program)