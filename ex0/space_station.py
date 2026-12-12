import pydantic
import datetime
import typing

class SpaceStation(pydantic.BaseModel):
    station_id : str = pydantic.Field(min_length=3, max_length =10)
    name : str = pydantic.Field(min_length=1, max_length =50)
    crew_size : int = pydantic.Field(gt=0 , lt=21)
    power_level: float = pydantic.Field(ge=0.0, le=100.0)
    oxygen_level: float = pydantic.Field(ge=0.0, le=100.0)
    last_maintenance: datetime.datetime
    is_operational: bool = True
    notes: typing.Optional[str] = pydantic.Field(default=None, max_length=200)


def space_station() -> None:
    print("Space Station Data Validation")
    print("========================================")

    station = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance=datetime.datetime(2024, 1, 15, 10, 30),
    )
    print("Valid station created:")
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    if station.is_operational:
        status = "Operational"
    else:
        status = "nonOperational"
    print(f"Status: {status}")
    print("========================================")
    try:
        SpaceStation(
            station_id="BAD01",
            name="Overcrowded Station",
            crew_size=10000,
            power_level=10000,
            oxygen_level=1000,
            last_maintenance=datetime.datetime(2024, 1, 15, 10, 30),
        )
    except pydantic.ValidationError as error:
        print("Expected validation error:")
        print(error.errors()[1]["msg"])



    
if __name__ == "__main__":
    space_station()