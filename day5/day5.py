from datetime import datetime

from pydantic import BaseModel, field_validator


class ShortLinkCreate(BaseModel):
    original_url: str
    custom_alias: str | None = None
    expires_in_days: int = 30

    @field_validator("original_url")
    @classmethod
    def validate(cls, v):
        if not (v.startswith("http://") or v.startswith("https://")):
            raise ValueError("Invalid URL")
        else:
            return v


link = ShortLinkCreate(original_url="https://afdsa")


class ClickInfo(BaseModel):
    ip_address: str
    timestamp: datetime

class ShortLinkStats(BaseModel):
    info: list[ClickInfo]

linkstats1 = ShortLinkStats(info=[ClickInfo(ip_address="http://192.168.127.12", timestamp=datetime.now())])
linkstats2 = ShortLinkStats(info=[ClickInfo(ip_address="http://192.168.127.12", timestamp=datetime.now()), ClickInfo(ip_address="192.168.127.12", timestamp=datetime.now()), ClickInfo(ip_address="h", timestamp=datetime.now())])

print(linkstats1.model_dump_json())
print(linkstats2.model_dump_json())