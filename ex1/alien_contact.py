import pydantic
import datetime
import typing
import enum

class Contacttype(str, enum.Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"
    
class AlienContact(pydantic.BaseModel):

    contact_id: str = pydantic.Field(min_length=5, max_length=15)
    timestamp: datetime.datetime
    location: str = pydantic.Field(min_length=3, max_length=100)
    contact_type: Contacttype
    signal_strength: float = pydantic.Field(ge=0.0, le=10.0)
    duration_minutes: int = pydantic.Field(ge=1, le=1440)
    witness_count: int = pydantic.Field(ge=1, le=100)
    message_received: typing.Optional[str] = pydantic.Field(default=None, max_length=500)
    is_verified: bool = False
    
    
