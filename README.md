# Gator Planner

## Overview
This project aims to help UF students plan what courses they will take each semester.

## Tech Stack
- Frontend: React
- Backend: Django, BeautifulSoup

### Web Scraper
The scraper pulls information about the programs and courses offered at UF.

### Prerequisite Parser
In order to check whether you've taken all the prerequisites for a class, I implemented a tokenizer and parser to convert text such as "ENC1101 or ENC1102" / "(CHM 1031 or CHM 2046 or CHM 2047) and BSC 2011" into a tree structure. Then, I evaluated this tree to determine whether a student is eligible to take the class.

This was the most challenging part of the project, as it also involved handling edge cases where different departments formatted the prerequisite text differently (& or a + for "and", or other natural language text).

## Running the Project

To run locally, clone the Github repository.

Download dependencies with npm install for the frontend, and pip install requirements.txt for the backend.
Set up a local database and create a .env file in django_project/config, and populate with this information:
```
DB_NAME=
DB_USERNAME=
DB_PASSWORD=
DB_HOST=
DB_PORT=
DATABASE_URL=
SECRET_KEY=
FRONTEND_ORIGIN=
```
