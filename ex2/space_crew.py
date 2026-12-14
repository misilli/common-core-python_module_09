import pydantic
import datetime
import enum


class Rank(enum.Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(pydantic.BaseModel):
    nember_id: str = pydantic.Field(min_length=3, max_length=10)
    name: str = pydantic.Field(min_length=2, max_length=50)
    rank: Rank
    age: int = pydantic.Field(ge=18, le=80)
    specialization: str
    years_experience: int = pydantic.Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(pydantic.BaseModel):
    mission_id: str = pydantic.Field(min_length=5, max_length=15)
    mission_name: str = pydantic.Field(min_length=3, max_length=100)
    destination: str = pydantic.Field(min_length=3, max_length=50)
    launch_date: datetime.datetime
    duration_days: int = pydantic.Field(ge=1, le=3650)
    crew: list[CrewMember] = pydantic.Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = pydantic.Field(ge=1.0, le=10000.0)

    @pydantic.model_validator(mode="after")
    def Validate(self) -> "SpaceMission":
        if self.mission_id[0] != "M":
            raise ValueError("Mission ID must start with 'M'")
        for crew_nember in self.crew:
            if crew_nember.rank in (Rank.COMMANDER, Rank.CAPTAIN):
                break
        else:
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )
        experinced = 0
        for crew_nember in self.crew:
            if crew_nember.years_experience >= 5:
                experinced += 1
        if experinced < len(self.crew) / 2:
            raise ValueError(
                "Long missions (> 365 days) "
                "need 50% experienced crew (5+ years)"
            )
        for crew_nember in self.crew:
            if not crew_nember.is_active:
                raise ValueError("All crew members must be active")
        return self


def space_crew() -> None:
    print("Space Mission Crew Validation")
    print("========================================")
    print("Valid mission created:")


if __name__ == "__main__":
    space_crew()
