from dataclasses import dataclass
from decimal import Decimal


@dataclass
class JobData:
    url: str
    title: str
    description: str
    company: str
    salary: Decimal
    location: str
    remote: str  # On-site, remote, hybrid etc.
    tags: list[str]
