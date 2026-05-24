import json
import config as cfg
from typing import Literal
from dataclasses import dataclass

Faction = Literal["Neutral", "Northern Realms", "Nilfgaard", "Monsters", "Scoiatael", "Skellige", "Syndicate"]
CardType = Literal["Unit", "Special", "Artifact", "Stratagem"]
Color = Literal["Bronze", "Gold"]

@dataclass(frozen=True)
class Card:
    ingameArtId : str
    faction: Faction
    name: dict[str, str]
    cardType: CardType
    strength: int
    provision: int
    color: Color
    #armor: int
    #type : Type
    #categories : list[str]

    @classmethod
    def from_json(cls, data: dict) -> "Card":
        return cls(ingameArtId = data["ingameArtId"], faction = data["faction"], name = data["name"],
                   cardType = data["cardType"], strength = data["strength"], provision = data["provision"],
                   color = data["type"])

    def __str__(self):
        return str(self.name[cfg.LANGUAGE])

class CardDatabase:
    def __init__(self, path: str):
        self.path = path
        self.cards = self.load()

    def load(self) -> dict:
        with open(self.path, 'r') as database_json:
            raw = json.load(database_json)
            cards: dict[str, Card] = {cid: Card.from_json(raw[cid]) for cid in raw}
            return cards

    def __str__(self):
        return str(self.cards)

class Deck:
    def __init__(self, path: str):
        self.path = path