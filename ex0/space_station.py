import pydantic


class SpaceStation(pydantic.BaseModel):
	station_id : str = pydantic.Field(min_length=3, max_length =10)
	name : str = pydantic.Field(min_length=1, max_length =50)
	crew_size : int = pydantic.Field(gt=0 , lt=21)


def space_station() -> None:
    deneme = SpaceStation(station_id="ededdeed" , name="qeqqwe")
    print(deneme.name)
    
    
if __name__ == "__main__":
	space_station()