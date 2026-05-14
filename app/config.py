from pydantic import BaseModel


class Settings(BaseModel):
    org: str = "KodeNest-Solutions"
    repos: list[str] = ["api-gateway", "frontend-v3", "data-pipeline"]
    users: dict[str, str] = {
        "junhyeok-park": "Junhyeok Park",
        "venkat-r": "Venkat Reddy",
        "ingrid-dev": "Ingrid Haugen",
        "bich-tran-dev": "Trần Thị Bích",
    }


settings = Settings()
