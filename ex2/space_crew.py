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
    member_id: str = pydantic.Field(min_length=3, max_length=10)
    name: str = pydantic.Field(min_length=2, max_length=50)
    rank: Rank
    age: int = pydantic.Field(ge=18, le=80)
    specialization: str = pydantic.Field(min_length=3, max_length=30)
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
        if self.duration_days > 365:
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
    print("=========================================")
    print("Valid mission created:")

    crew1 = CrewMember(
        member_id="4242",
        name="Sarah Connor",
        rank=Rank.COMMANDER,
        age=38,
        specialization="Mission Command",
        years_experience=15,
        is_active=True,
    )
    crew2 = CrewMember(
        member_id="2929",
        name="John Smith",
        rank=Rank.LIEUTENANT,
        age=32,
        specialization="Navigation",
        years_experience=10,
        is_active=True,
    )
    crew3 = CrewMember(
        member_id="2004",
        name="Alice Johnson",
        rank=Rank.OFFICER,
        age=29,
        specialization="Engineering",
        years_experience=7,
        is_active=True,
    )

    mission = SpaceMission(
        mission_id="M2024_MARS",
        mission_name="Mars Colony Establishment",
        destination="Mars",
        launch_date=datetime.datetime(2024, 6, 15),
        duration_days=900,
        crew=[crew1, crew2, crew3],
        budget_millions=2500.0,
    )

    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    print("Crew members:")
    for crew_member in (crew1, crew2, crew3):
        print(
            f"- {crew_member.name} ({crew_member.rank.value}) "
            f"- {crew_member.specialization}"
        )

    print("=========================================")

    officer = CrewMember(
        member_id="3001",
        name="Robert Chen",
        rank=Rank.OFFICER,
        age=30,
        specialization="Science",
        years_experience=8,
        is_active=True,
    )

    try:
        SpaceMission(
            mission_id="M2024_BAD",
            mission_name="Invalid Mission",
            destination="Moon",
            launch_date=datetime.datetime(2024, 7, 1),
            duration_days=180,
            crew=[officer],
            budget_millions=100.0,
        )
    except pydantic.ValidationError as error:
        print("Expected validation error:")
        print(str(error.errors()[0]["msg"]))


if __name__ == "__main__":
    space_crew()
