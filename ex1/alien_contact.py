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
    message_received: typing.Optional[str] = pydantic.Field(
        default=None,
        max_length=500,
    )
    is_verified: bool = False
    # model validator ekle


def alien_contact() -> None:
    print("Alien Contact Log Validation")
    print("========================================")
    report = AlienContact(
        contact_id="AC_2024_001",
        timestamp=datetime.datetime(2024, 1, 15, 22, 30),
        location="Area 51, Nevada",
        contact_type=Contacttype.RADIO,
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received="Greetings from Zeta Reticuli",
    )
    print("Valid contact report:")
    print(f"ID: {report.contact_id}")
    print(f"Type: {report.contact_type.value}")
    print(f"Location: {report.location}")
    print(f"Signal: {report.signal_strength}/10")
    print(f"Duration: {report.duration_minutes} minutes")
    print(f"Witnesses: {report.witness_count}")
    print(f"Message: '{report.message_received}'")
    print("========================================")
    try:
        AlienContact(
            contact_id="AC_BAD01",
            timestamp=datetime.datetime(2024, 1, 15, 22, 30),
            location="Unknown",
            contact_type=Contacttype.TELEPATHIC,
            signal_strength=4.0,
            duration_minutes=10,
            witness_count=2,
        )
    except pydantic.ValidationError as error:
        print("Expected validation error:")
        print(error.errors()[0]["msg"])


if __name__ == "__main__":
    alien_contact()
