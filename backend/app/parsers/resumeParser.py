import re # regular expression module
from app.models.resume import Resume # to use resume model in parsing

def extract_name(text: str): # extracts name 

    lines = text.splitlines() # splits string into separate lines after line breaks
    # saves it as a list called lines

    for line in lines: # goes through lines list 
        line = line.strip() # removes spaces/tabs/breaks

        if line: # if line has content, it returns the line
            return line

    return "Unknown" # once it checks all lines nad doesn't find anything(input empty/spaces)
# returns unknown


def extract_email(text: str):
    # storing a regular expression to search for patterns in text, ex:
    #student123@gmail.com, shree.arun @example.com, basically, a email format
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    # searches through a string, if the email pattern matches the text
    # it stores in match
    match = re.search(email_pattern, text)

    # if match has a match object, returns matched text, retrieving actual text matching regex
    if match:
        return match.group()
    
    return "Unknown"


# to extract a section from resume(looks for section heading and fetches content from under)
def extract_section(text: str, section_name: str):

    # splits the text into lines 
    lines = text.splitlines()
    # turns SKILLS python, fastapi
    # into list["SKILLS", "python", "fastapi"]


    # empty list to store content for section
    section_content = []


    # creates variable to track if we reached section to extract
    inside_section = False

    # go thru every line, remove whitespace
    for line in lines:
        # go thru lines 
        line = line.strip()
         # if its non empty
        if not line:
            continue
        # is line == skills 
        # checks whether current line matches section heading 
         #line.lower = lowercase, section name lower converts section name to lowercase
         # to check for proper match
        if line.lower() == section_name.lower():
            inside_section = True # we are inside skills
            continue # skip heading to go to next line, SKILLS shouldnt be a skill

       # if we found section and if line is uppercase letters
        if inside_section and line.isupper():
            break # we find we reach a new section heading, stop getting content
        
        if inside_section:
            section_content.append(line) # adds skill to section content

    return section_content

# extracts projects using extract section logic, putting in PROJECTS as parameter
def extract_projects(text: str):

    return extract_section(text, "PROJECTS")



# extrats education using same method
def extract_education(text: str):

    return extract_section(
        text,
        "EDUCATION"
    )

# extracts experience using same method
def extract_experience(text: str):

    return extract_section(
        text,
        "EXPERIENCE"
    )

# returns a Resume object, we convert raw resume text into a Object for app 
# to work with
def parse_resume_text(text: str) -> Resume: #converts text to string 

    return Resume(
        name=extract_name(text), # passes in full resume text into extract name, assigned to new Resume object
        email=extract_email(text), # assigns extrac email result to email field
        skills=extract_skills(text),
        education=extract_education(text),
        experience=extract_experience(text),
        projects=extract_projects(text),
        certifications=[] # empty list so Object has value
    )

# parse resume text takes a block of unstucutred text and makes something like 
#Resume(name = Shree, email = shree@gmail.com etc)


# fetches skills from resume
def extract_skills(text: str):
  # defined list of skills hardcoded
    possible_skills = [
        "python",
        "java",
        "fastapi",
        "react",
        "sql",
        "docker",
        "git"
    ]

    found_skills = []
    # converts text into lowercase
    text = text.lower()

    # if skills in resume are from the possible list
    for skill in possible_skills:
        if skill in text:
            found_skills.append(skill) # add it to found skills list

    return found_skills # return that list