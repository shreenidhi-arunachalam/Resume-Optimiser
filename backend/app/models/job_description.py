from pydantic import BaseModel
# data validation
from typing import List
# for using List data type

# template for what JobDescription should look like, can create
# as many objects as needed
class JobDescription(BaseModel):
    title: str
    company: str
    requiredSkills: List[str]
    preferredSkills: List[str]
    experienceRequirements: List[str]
    qualifications: List[str]

    