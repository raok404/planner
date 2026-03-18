from bs4 import BeautifulSoup
from urllib.request import urlopen
import re
import csv
from time import sleep
from datetime import date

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
        self.college:str = None
        self.name:str = name_str
        self.degree:str = None
        self.url:str = self.base_url + url_str
        self.courses:list = []
        self.electives:list = []
        self.type:str = type_str # "major" "minor" "certificate"
        self.soup:BeautifulSoup = None
    
    def print(self):
        print(f"{self.name} {self.type} in {self.college}, url: {self.url}")

    def set_program_info(self):
        """Initializes other """
        if not self.soup:
            return False
        about_text = self.soup.find("div", id="about-major").ul.get_text()

        self.college = re.search(r'College: (.*?)\n', about_text).group(1)
        self.degree = re.search(r'Degree: (.*?)\n', about_text).group(1)
    
    def append_to_csv(self, csv_file_path):
        with open(csv_file_path, mode="a", encoding="utf-8", newline="") as csvfile:
            try:
                writer = csv.writer(csvfile)
                writer.writerow([self.name, self.type, self.url])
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

                self.courses = courses
                    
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
        
        else:
            print(f"{self.name} does not have a valid program type.")

    def populate_info(self):
        """Scrapes college"""
        if not self.soup:
            self.set_soup()
        
        about_div = self.soup.find("div", id="about-major")
        if about_div:
            text = about_div.text
            college_regex = re.compile(r'College: (.*)')
            college = college_regex.search(text)
            if college:
                self.college = college.group(1)
        
        
    

        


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
            urls = ProgramsWebsite.scrape_program_url(url, potential_program_soup)
            for program_url in urls:
                program = Program(name, program_url, program_type)
                program.append_to_csv(csv_file)
                    

                
                
    
    def is_program_url(url, soup=None)->bool:
        """Checks if the url (a relative url from 'catalog.ufl.edu') links to a page containing a model semester plan.
        Can pass in a BeautifulSoup of that url to prevent rescraping"""
        if not soup:
            soup = Crawler.get_page("https://catalog.ufl.edu" + url)
        try:
            if soup.find("div", id="modelsemesterplantextcontainer"):
                return True
            elif soup.find("table", class_="sc_courselist"):
                return True
            else:
                return False 
        except Exception as e:
            print("Exception occurred when checking " + url)
            return False
        
    def scrape_program_url(url, soup=None)->list:
        """If the url is a program url, returns a list of that url.
        If not, searches for program urls on that page and returns a list of any program urls. List may be empty.
        Can pass in a BeautifulSoup to avoid rescraping"""
        program_urls = []
        if not soup:
            soup = Crawler.get_page("https://catalog.ufl.edu" + url)
        if ProgramsWebsite.is_program_url(url, soup):
            program_urls.append(url)
        else:
            try:
                major_div = soup.find("div", id="about-major")
                if major_div:
                    links = major_div.ul.find_all("a", href=True)
                    for i in range(len(links)):
                        if i == 0:
                            continue
                        link = links[i]["href"]
                        next_soup = Crawler.get_page("https://catalog.ufl.edu" + link)
                        if "/UGRD/" in link and ProgramsWebsite.is_program_url(link, next_soup):
                            program_urls.append(link)
            except Exception as e:
                print("Exception occurred when scraping for program urls on " + url)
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
                    prereq = prereq.replace(",", ";")

            with open(file_name, "a", newline="", encoding="utf-8") as csvfile:
                try:
                    writer = csv.writer(csvfile)
                    writer.writerow([code, name, credits, prereq])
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

    program_divs = ProgramsWebsite.get_program_divs()
    for program_div in program_divs:
        ProgramsWebsite.write_programs(program_div, "programs.csv")
        sleep(1)


# next step: work on parser for prereqs - tree class (V)
# now: scrape model semester plan@ (yuu)
# work on making a log for the scraper (so we know it works) (sorta)
# hanle corequisites! - maybe also get attributes (like the gen eds, etc)
# programs should be JSON, courses maybe jsons

# reach: graph stuff: visualizing prereq tree, suggesting next course



def create_all_course_csv():
    links = CatalogWebsite.get_dept_links()

    try:
        with open("course_log.txt", "a", encoding="utf-8") as file:
            file.write(f"Writing courses on {date.today()}\n")
    except Exception as e:
        print("An error occurred.")
        
    for link in links:
        print("Getting courses from " + link)
        CatalogWebsite.write_courses_csv(link, "courses.csv")
        sleep(2)


# stats = Program("Statistics BS", "/UGRD/colleges-schools/UGLAS/STA_BA_BS/STA_BS/", "major")
# stats.populate_courses()

# cs = Program("Computer Science", "/UGRD/colleges-schools/UGENG/CPS_BSCS/", "major")
# cs.populate_courses()

# animals = Program("Anial Sciences", "/UGRD/colleges-schools/UGAGL/ANS_BS/ANS_BS01/", "major")
# animals.populate_courses()
# print(animals.courses)

# apk = Program("APK", "/UGRD/colleges-schools/UGHHU/APK_BSAP/", "major")
# print(apk.courses)

# statmin = Program("Statistics", "/UGRD/colleges-schools/UGLAS/STA_UMN/", "minor")
# statmin.populate_info()
# statmin.print()
#statmin.populate_courses()
#print(statmin.courses)

# cert = Program("Geological sciences", "/UGRD/colleges-schools/UGLAS/LAS_UCT18/", "certificate")
# cert.populate_info()
# cert.print()
#cert.populate_courses()
#print(cert.courses)

