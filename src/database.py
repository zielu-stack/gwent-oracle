import json
import config as cfg
from typing import Literal
from dataclasses import dataclass

FactionColor: dict[str, str] = {
    "Neutral": "#8B8B8B",
    "Northern Realms": "#3A6FBA",
    "Nilfgaard": "#1A1A1A",
    "Monsters": "#7A1F1F",
    "Scoia'tael": "#4A6B2A",
    "Skellige": "#7A4A1F",
    "Syndicate": "#A37A2C",
}

Faction = Literal["Neutral", "Northern Realms", "Nilfgaard", "Monsters", "Scoiatael", "Skellige", "Syndicate"]
CardType = Literal["Unit", "Special", "Artifact", "Stratagem"]
CardColor = Literal["Bronze", "Gold"]


@dataclass(frozen=True)
class Card:
    ingameArtId: str
    faction: Faction
    name: dict[str, str]
    cardType: CardType
    strength: int
    provision: int
    color: CardColor

    # armor: int
    # type : Type
    # categories : list[str]

    @classmethod
    def from_json(cls, data: dict) -> "Card":
        return cls(ingameArtId=data["ingameArtId"], faction=data["faction"], name=data["name"],
                   cardType=data["cardType"], strength=data["strength"], provision=data["provision"],
                   color=data["type"])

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
    deck: dict[str, list[Card, int]]
    baseProvision: int = 150
    totalProvisionLeft: int = baseProvision
    faction: Faction
    leaderAbility: Card
    stratagem: Card
    isComplete = False

    def changeFaction(self, faction: Faction) -> None:
        self.faction = faction

    def changeLeaderAbility(self, new_leader_ability: Card) -> None:
        if self.leaderAbility is not None:
            self.totalProvisionLeft -= self.leaderAbility.provision
        self.leaderAbility = new_leader_ability
        self.totalProvisionLeft = 150 + self.leaderAbility.provision

    def changeStratagem(self, stratagem: Card) -> None:
        self.stratagem = stratagem

    def calculate_deck_stats(self) -> tuple[int, int]:
        card_counter = 0
        card_unit_counter = 0
        for id in self.deck:
            card_counter += self.deck[id][1]
            if self.deck[id][0].cardType == "Unit":
                card_unit_counter += self.deck[id][0]
        return card_counter, card_unit_counter

    def setIsComplete(self) -> None:
        card_counter, card_unit_counter = self.calculate_deck_stats()
        self.isComplete = (self.totalProvisionLeft >= 0 and self.stratagem is not None and
                           40 >= card_counter >= 25 and card_unit_counter >= 13)
