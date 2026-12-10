
import datetime
from dataclasses import dataclass
@dataclass
class Alarm:
    time:datetime.time
    label:str
    id:int
    status:str="active"