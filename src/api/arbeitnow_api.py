from .base_api import BaseApi
from model import JobData


BASE_URL = "https://www.arbeitnow.com/api/job-board-api"


class ArbeitnowApi(BaseApi):
    def __init__(self):
        super().__init__(base_url=BASE_URL)
    
    def get(self, page: int, page_size: int) -> list[JobData]:
        super().get(page, page_size)
        
        response = self.session.get(self.base_url, params={"page": page})
        response.raise_for_status()
        
        data = response.json()
        jobs = data.get("data", [])
        
        return [
            JobData(
                    title=job["title"],
                    company=job["company_name"],
                    location=job["location"],
                    description=job.get("description", ""),
                    remote="Remote" if job["remote"] else "On-site",
                    tags=job["tags"],
                    salary=None
            )
            for job in jobs[:page_size]
        ]
