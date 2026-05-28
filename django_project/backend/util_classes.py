from bs4 import BeautifulSoup
from urllib.request import urlopen
import re
import csv
from time import sleep
from datetime import date
from .prereq_parser import Normalizer

class Course:
    def __init__(self, name_str, code_str):
        self.name = name_str
        self.code = code_str
        self.prereqs_string = ""
        self.coreqs_string = ""
        self.attributes = ""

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
        self.college:str = None
        self.name:str = name_str
        self.degree:str = None
        self.url:str = self.base_url + url_str
        self.courses:set = set()
        self.serialized_courses:str = ""
        self.type:str = type_str # "major" "minor" "certificate"
        self.soup:BeautifulSoup = None

        self.populate_courses()
        self.populate_info()
        self.set_serialized_courses()
    
    def print(self):
        print(f"{self.name} {self.type} in {self.college}, url: {self.url}, degree: {self.degree}, courses: {self.courses}")
    
    def append_to_csv(self, csv_file_path):
        with open(csv_file_path, mode="a", encoding="utf-8", newline="") as csvfile:
            try:
                writer = csv.writer(csvfile)
                writer.writerow([self.name, self.type, self.degree, self.college, self.url, self.serialized_courses])
            except Exception as e:
                print("An error occurred while writing " + self.url)
    
    def set_soup(self):
        self.soup = Crawler.get_page(self.url)
    
    def populate_courses(self):
        if not self.soup:
            self.set_soup()

        if "major" in self.type:
            try:
                sem_plan_table = self.soup.find("table", attrs={"pdfnorepeatheader": "true"})
                rows = sem_plan_table.find_all("tr", class_=re.compile("even|odd"))

                courses = []
                for row in rows:
                    if row.find("td", class_="codecol"):
                        course_table_text = row.find("td", class_="codecol").text
                        course_table_text = course_table_text.replace("\n", "").replace("\xa0", " ")

                        course_code_pattern = r'([A-Z]{3} \d{4}[A-Z]?)'
                        course_codes = re.findall(course_code_pattern, course_table_text)

                        course_code_lab_edge_case_pattern = r'([A-Z]{3}) \d{4}& (\d{4}[A-Z]?)'
                        lab_pattern = re.compile(course_code_lab_edge_case_pattern)
                        if lab_pattern.search(course_table_text):
                            lab = re.sub(course_code_lab_edge_case_pattern, r'\1 \2', course_table_text)
                            course_codes.append(lab)

                        courses += course_codes

                self.courses.update(courses)
                    
            except Exception as e:
                print(e)
                print("\t this error occurred when trying to get courses for " + self.name)

        elif "minor" in self.type or "cert" in self.type:
            courses = []
            try:
                tables = self.soup.find_all("table", class_="sc_courselist")
                for table in tables:
                    rows = table.find_all("tr", class_=re.compile("even|odd"))
                    for row in rows:
                        if row.find("td", class_="codecol"):
                            course_table_text = row.find("td", class_="codecol").text
                            course_table_text = course_table_text.replace("\n", "").replace("\xa0", " ")

                            course_code_pattern = r'([A-Z]{3} \d{4}[A-Z]?)'
                            course_codes = re.findall(course_code_pattern, course_table_text)

                            course_code_lab_edge_case_pattern = r'([A-Z]{3}) \d{4}& (\d{4}[A-Z]?)'
                            lab_pattern = re.compile(course_code_lab_edge_case_pattern)
                            if lab_pattern.search(course_table_text):
                                lab = re.sub(course_code_lab_edge_case_pattern, r'\1 \2', course_table_text)
                                course_codes.append(lab)

                            courses += course_codes
                self.courses = courses
            except Exception as e:
                print(e)
                print("\t this error occurred when trying to get courses for " + self.name)

                with open("program_log.txt", "a") as file:
                    file.write(f"\tException {e} occurred when scraping courses from " + self.name + " " + self.url + "\n")
        
        else:
            print(f"{self.name} does not have a valid program type.")

    def populate_info(self):
        """Scrapes college, title, and degree type (if it's a major)"""
        try:
            if not self.soup:
                self.set_soup()
            
            about_div = self.soup.find("div", id="about-major")
            if about_div:
                text = about_div.find("li").text
                college_regex = re.compile(r'College: (.*)')
                college = college_regex.search(text)
                if college:
                    self.college = college.group(1)

                if "major" in self.type:
                    second_li = about_div.find("li").next_sibling.next_sibling
                    degree_regex = re.compile(r'Degree(?:s*): (.*)')
                    degree = degree_regex.search(second_li.get_text())
                    if degree:
                        self.degree = degree.group(1)

            # update name
            potential_name_heading = self.soup.find("h1", id="page-title")
            if potential_name_heading:
                potential_name = potential_name_heading.get_text()
                if self.name.lower().strip() != potential_name.lower().strip():
                    self.name = self.name + " - " + potential_name

        except Exception as e:
            print(f"Error: {e} occurred while scraping info from {self.name}")
            with open("program_log.txt", "a") as file:
                    file.write(f"\tException {e} occurred when scraping info from " + self.url + "\n")
    
    def set_serialized_courses(self):
        for course in self.courses:
            self.serialized_courses += (course[0:3] + course[4:] + ";")
        
    

        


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
    
    def get_program_divs():
        """Returns the program divs from the program site."""
        soup = Crawler.get_page(ProgramsWebsite.url)
        program_divs = soup.find_all("div", class_="text-container")
        return program_divs

    def write_programs(program_div, csv_file):
        """Finds the url, checks if it's linking to a program or not, then writes to csv"""
        name = program_div.find("span", class_="title").get_text(strip=True)
        name = name.strip('"')
        if " |" in name:
            name = name.split(" |")[0] + " (" + ", ".join(name.split(" | ")[1:]) + ")"
        program_type = program_div.find("span", class_="type").get_text(strip=True)
        if " |" in program_type:
            program_type = program_type.split(" |")[0] + " (" + ", ".join(program_type.split(" | ")[1:]) + ")"
        url = program_div.find("a", class_="learn-more").attrs.get("href", None)

        if (name and program_type and url):
            potential_program_soup = Crawler.get_page("https://catalog.ufl.edu" + url)
            urls = ProgramsWebsite.scrape_program_url(program_type, url, potential_program_soup)
            for program_url in urls:
                program = Program(name, program_url, program_type)
                program.append_to_csv(csv_file)
                    

                
                
    
    def is_program_url(program_type, url, soup=None)->bool:
        """Checks if the url (a relative url from 'catalog.ufl.edu') links to a page containing a model semester plan.
        Can pass in a BeautifulSoup of that url to prevent rescraping"""
        if not soup:
            soup = Crawler.get_page("https://catalog.ufl.edu" + url)
        try:
            if soup.find("div", id="modelsemesterplantextcontainer"):
                return True
            elif "major" not in program_type and soup.find("table", class_="sc_courselist"):
                return True
            else:
                return False 
        except Exception as e:
            print("Exception occurred when checking " + url)
            with open("program_log.txt", "a") as file:
                    file.write(f"\tException {e} occurred when checking if " + url + " is a program\n")
            return False
        
    def scrape_program_url(program_type, url, soup=None)->list:
        """If the url is a program url, returns a list of that url.
        If not, searches for program urls on that page and returns a list of any program urls. List may be empty.
        Can pass in a BeautifulSoup to avoid rescraping"""
        program_urls = []
        if not soup:
            soup = Crawler.get_page("https://catalog.ufl.edu" + url)
        if ProgramsWebsite.is_program_url(program_type, url, soup):
            program_urls.append(url)
        else:
            try:
                major_div = soup.find("div", id="about-major")
                if major_div:
                    links = major_div.ul.find_all("a", href=True)
                    for i in range(len(links)):
                        link = links[i]["href"]
                        next_soup = Crawler.get_page("https://catalog.ufl.edu" + link)
                        if "/UGRD/" in link and ProgramsWebsite.is_program_url(program_type, link, next_soup):
                            program_urls.append(link)
            except Exception as e:
                print(f"Exception {e} occurred when scraping for program urls on " + url)

                with open("program_log.txt", "a") as file:
                    file.write(f"\tException {e} occurred when scraping for program urls on " + url + "\n")
        return program_urls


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
    
    def scrape_single_course(course_code: str):
        base_link = "https://catalog.ufl.edu/search/?P="
        base_link += course_code[0:3] + "%20" + course_code[3:]
        soup = Crawler.get_page(base_link)
        if not soup:
            return None
        course = soup.find("div", class_="searchresult search-courseresult")
        if not course:
            return None
        title = course.find("h2").get_text()
        code_re = r'[A-Z]{3} \d{4}[A-Z]? (.*?) (\d{1}) Credits?'
        title = title.replace("\xa0", " ")
        match = re.search(code_re, title)
        name = ""
        credits = ""
        if match:
            name = match.group(1)
            credits = match.group(2)

        extras = course.find_all("p", class_="courseblockextra")
        prereq = ""
        coreq = ""
        attr = ""
        for extra in extras:
            bold_text = extra.find("strong")
            if bold_text and "Prereq" in bold_text.get_text():
                prereq = extra.get_text()[14:].strip('"').strip().strip('"')
                prereq = prereq.replace("\xa0", " ")
                prereq = prereq.replace(",", ";")
            if bold_text and "Coreq" in bold_text.get_text():
                coreq = extra.get_text()[13:].strip('"').strip().strip('"')
                coreq = coreq.replace("\xa0", " ")
                coreq = coreq.replace(",", ";")
            if bold_text and "Attrib" in bold_text.get_text():
                attr = extra.get_text()[12:].strip('"').strip().strip('"')
                attr = attr.replace("\xa0", " ")
                attr = attr.replace(",", ";")

        if (name and credits):
            with open("courses.csv", "a", newline="", encoding="utf-8") as csvfile:
                try:
                    if prereq:
                        parseable_prereq = Normalizer.get_parseable_string(prereq)
                    else:
                        parseable_prereq = ""
                    if coreq:
                        parseable_coreq = Normalizer.get_parseable_string(prereq)
                    else:
                        parseable_coreq = ""
                    writer = csv.writer(csvfile)
                    row = [course_code, name, credits, prereq, parseable_prereq, coreq, parseable_coreq, attr]
                    writer.writerow(row)
                except Exception as e:
                    print("Error was found while saving " + title)
                    print(e)
            return row
        # look it up, and add it to the database and courses.csv?  
    
    def write_courses_csv(dept_link, file_name):
        page = Crawler.get_page(dept_link)
        courses = page.find_all("div", class_ = "courseblock")

        count = 0
        errors = []

        for course in courses:
            title = course.find("strong").contents[0].get_text(separator=" ").strip()
            title = title.replace("\xa0", " ")
            second_space_index = title.find(" ", 4)
            code = title[0:second_space_index]
            code = code[0:3] + code[4:]
            name = title[second_space_index + 1:].strip('"')
            credits_text = course.find("span", class_="credits").get_text()
            credits = re.search(r'(.*?) Credit', credits_text).group(1)
            
            extras = course.find_all("p", class_="courseblockextra")
            prereq = ""
            coreq = ""
            attr = ""
            for extra in extras:
                bold_text = extra.find("strong")
                if bold_text and "Prereq" in bold_text.get_text():
                    prereq = extra.get_text()[14:].strip('"').strip().strip('"')
                    prereq = prereq.replace("\xa0", " ")
                    prereq = prereq.replace(",", ";")
                if bold_text and "Coreq" in bold_text.get_text():
                    coreq = extra.get_text()[13:].strip('"').strip().strip('"')
                    coreq = coreq.replace("\xa0", " ")
                    coreq = coreq.replace(",", ";")
                if bold_text and "Attrib" in bold_text.get_text():
                    attr = extra.get_text()[12:].strip('"').strip().strip('"')
                    attr = attr.replace("\xa0", " ")
                    attr = attr.replace(",", ";")

            with open(file_name, "a", newline="", encoding="utf-8") as csvfile:
                try:
                    writer = csv.writer(csvfile)
                    if prereq:
                        parseable_prereq = Normalizer.get_parseable_string(prereq)
                    else:
                        parseable_prereq = ""
                    if coreq:
                        parseable_coreq = Normalizer.get_parseable_string(prereq)
                    else:
                        parseable_coreq = ""
                    writer.writerow([code, name, credits, prereq, parseable_prereq, coreq, parseable_coreq, attr])
                    count += 1
                except Exception as e:
                    print("Error was found while saving " + title)
                    errors.append(title)
                    continue
        
        try:
            with open("course_log.txt", "a", encoding="utf-8") as file:
                file.write(f"Added {count} courses from {dept_link}\n")
                if errors:
                    file.write("\tErrors:\n")
                    for error in errors:
                        file.write(f"\t\t{error}\n")
                else:
                    file.write("\tNo errors.\n")
        except Exception as e:
            print("Error when saving course log.")
    
def create_all_programs_csv():
    count = 0
    with open("program_log.txt", "a") as file:
        file.write("-------------\n")
        file.write(f"Writing programs on {date.today()}\n")

    with open("programs.csv", "w") as file:
        # clear file
        pass

    program_divs = ProgramsWebsite.get_program_divs()
    for program_div in program_divs:
        ProgramsWebsite.write_programs(program_div, "programs.csv")
        count += 1
        sleep(1)
    
    with open("program_log.txt", "a") as file:
        file.write(f"Wrote {count} programs on {date.today()}\n")


# next step: work on parser for prereqs - tree class (V)
# now: scrape model semester plan (V)
# work on making a log for the scraper (so we know it works) (V)
# hanle corequisites! - maybe also get attributes (like the gen eds, etc) (V)

# how to clean prereq coreq strings?
# [] turn to (), ; as and, strip .,

# reach: graph stuff: visualizing prereq tree, suggesting next course

# test the prereq string thing on all the courses !
# then once all that works, work on backend - how to store the courses and programs in database?
# make the models, research postgres/other deployable db how to connect to django



def create_all_course_csv():
    links = CatalogWebsite.get_dept_links()

    try:
        with open("course_log.txt", "a", encoding="utf-8") as file:
            file.write("-------\n")
            file.write(f"Writing courses on {date.today()}\n")
        with open("courses.csv", "w") as file:
            # clear file
            pass
    except Exception as e:
        print("An error occurred.")
        
    for link in links:
        print("Getting courses from " + link)
        CatalogWebsite.write_courses_csv(link, "courses.csv")
        sleep(2)
