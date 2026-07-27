from pydantic import BaseModel
#  for data validation
from typing import List


# template for what resume looks like inside Python
# so every Resume object can follow this structure
class Resume(BaseModel):
    name: str
    email: str
    skills: List[str] # list -> many skills
    education: List[str] # education -> many degrees
    experience: List[str]
    projects: List[str]
    certifications: List[str]

