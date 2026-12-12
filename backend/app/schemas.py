from pydantic import BaseModel
from typing import List


class CareerRequest(BaseModel):
    skills: List[str]
