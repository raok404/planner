from bs4 import BeautifulSoup
from urllib.request import urlopen
import re
import csv
from time import sleep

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
    base_url = "https://catalog.ufl.edu"

    def __init__(self, name_str, url_str, type_str):
        self.college = None
        self.name = name_str
        self.degree = None
        self.url = self.base_url + url_str
        self.courses = []
        self.electives = []
        self.type = type_str
    
    def print(self):
        print(f"{self.name} {self.type} in {self.college}, url: {self.url}")

    def set_program_info(self):
        soup = Crawler.get_page(self.url)
        about_text = soup.find("div", id="about-major").ul.get_text()

        self.college = re.search(r'College: (.*?)\n', about_text).group(1)
        self.degree = re.search(r'Degree: (.*?)\n', about_text).group(1)
        


class Crawler:
    def get_page(url):
        try:
            html = urlopen(url)
        except Exception:
            return None
        return BeautifulSoup(html, "html.parser")

class ProgramsWebsite:
    '''Utility class to scrape information about degree programs'''
    url = "https://catalog.ufl.edu/UGRD/programs/"
    
    def get_programs():
        soup = Crawler.get_page(ProgramsWebsite.url)
        program_divs = soup.find_all("div", class_="text-container")
        return program_divs

    def create_program(program_div):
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

class CatalogWebsite:
    '''Utility class that scrapes the course catalog'''
    def get_dept_links():
        links = []

        soup = Crawler.get_page("https://catalog.ufl.edu/UGRD/courses/")
        az_depts = soup.find("div", class_="az_sitemap").find_all("ul", class_=False)

        for dept in az_depts:
            dept_links = dept.find_all("a")

            base_url = "https://catalog.ufl.edu"
            for link in dept_links:
                if link.attrs.get("href", None):
                    links.append(base_url + link.attrs.get("href"))
        
        return links
    
    def write_courses_csv(dept_link):
        page = Crawler.get_page(dept_link)
        courses = page.find_all("div", class_ = "courseblock")

        for course in courses:
            title = course.find("strong").contents[0].get_text(separator=" ").strip()
            title = title.replace("\xa0", " ")
            second_space_index = title.find(" ", 4)
            code = title[0:second_space_index]
            name = title[second_space_index + 1:].strip('"')
            credits_text = course.find("span", class_="credits").get_text()
            credits = re.search(r'(.*?) Credit', credits_text).group(1)
            
            extras = course.find_all("p", class_="courseblockextra")
            prereq = ""
            for extra in extras:
                bold_text = extra.find("strong")
                if bold_text and "Prereq" in bold_text.get_text():
                    prereq = extra.get_text()[14:].strip('"').strip().strip('"')
                    prereq = prereq.replace("\xa0", " ")

            with open("courses.csv", "a", newline="", encoding="utf-8") as csvfile:
                try:
                    writer = csv.writer(csvfile)
                    writer.writerow([code, name, credits, prereq])
                except Exception as e:
                    print("Error was found while saving " + title)
                    continue


    

# program_list = []

# program_divs = ProgramsWebsite.get_programs()
# for program in program_divs:
#     program_list.append(ProgramsWebsite.create_program(program))

# program_list[0].create_program()
# program_list[0].print()

# program_list[7].create_program()
# program_list[7].print()

# next step: work on parser for prereqs - tree class
# scrape model semester plan


# creating csv of all courses
# links = CatalogWebsite.get_dept_links()

# for link in links:
#     print("Getting courses from " + link)
#     CatalogWebsite.write_courses_csv(link)
#     sleep(2)