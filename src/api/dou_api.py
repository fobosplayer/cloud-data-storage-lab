from .base_api import BaseApi
from model import JobData


class DouApi(BaseApi):
    def get(self, page: int = 1, page_size: int = 100) -> list[JobData]:
        ...
