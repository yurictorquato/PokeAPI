from collections.abc import Mapping
from typing import Any

import httpx


class PokeApiClient:
    def __init__(self) -> None:
        self.client: httpx.AsyncClient = httpx.AsyncClient(
            base_url="https://pokeapi.co/api/v2"
        )

    async def get_pokemon(self, name: str) -> Mapping[str, Any]:
        response = await self.client.get(f"/pokemon/{name.lower()}")
        response.raise_for_status()

        return response.json()

    async def close(self) -> None:
