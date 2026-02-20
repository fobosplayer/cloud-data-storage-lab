from abc import ABC, abstractmethod

import requests

from model import JobData


class BaseApi(ABC):
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()
    
    @abstractmethod
    def get(self, page: int = None, page_size: int = None) -> list["JobData"]:
        if page <= 0:
            raise ValueError("Page number must be positive")
        if page_size <= 0:
            raise ValueError("Page size must be positive")
