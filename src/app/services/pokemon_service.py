from app.clients import PokeApiClient
from app.schemas import PokemonResponse


class PokemonService:
    def __init__(self) -> None:
        self.client: PokeApiClient = PokeApiClient()

    async def get_pokemon_info(self, name: str) -> PokemonResponse:
        data = await self.client.get_pokemon(name)

        types = [type["type"]["name"] for type in data["types"]]
        abilities = [ability["ability"]["name"] for ability in data["abilities"]]
        moves: list[str] = [move["move"]["name"] for move in data["moves"]]

        return PokemonResponse(
            name=data["name"],
            types=types,
            abilities=abilities,
            moves=moves[:10],
        )
