from pydantic import BaseModel
from typing import List

# this is a model -> any resume in system should have these attributes/data types
# so every Resume object can follow this structure
class Resume(BaseModel):
    name: str
    email: str
    skills: List[str] # list -> many skills
    education: List[str] # education -> many degrees
    experience: List[str]
    projects: List[str]
    certifications: List[str]

