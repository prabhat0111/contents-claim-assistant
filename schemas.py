from typing import Literal
from pydantic import BaseModel


class Item(BaseModel):
    name: str
    quantity: int
    visible_damage: str
    suggested_action: Literal["clean", "repair", "replace", "inspect", "no_action"]
    reason: str
    visibility: Literal["full", "partial"]
    damage_cause: Literal["wear", "loss_related", "unclear", "none"]
    category: Literal["electronics", "textile", "furniture", "document", "other"]