from pydantic import BaseModel


class PokemonResponse(BaseModel):
    name: str
    types: list[str]
    abilities: list[str]
    moves: list[str]

    model_config = {
        "extra": "forbid",
        "from_attributes": True,
        # "arbitrary_types_allowed": True,
    }
