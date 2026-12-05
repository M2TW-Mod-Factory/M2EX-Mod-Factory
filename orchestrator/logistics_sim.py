"""Pure-Python reference simulator for Provincial CAP, neighbor overflow, Royal Stockpile & Refit (docs/05)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable


@dataclass
class ProvinceState:
    """Per-province inventory, CAP, ownership, and transport state."""

    province_id: str
    owner: str
    cap: float
    tax_share: float = 0.2
    transport_weight: float = 1.0
    besieged: bool = False
    neighbors: tuple[str, ...] = ()
    resources: tuple[str, ...] = ()
    buildings: dict[str, int] = field(default_factory=dict)
    stock: dict[str, float] = field(default_factory=dict)


@dataclass
class FactionLogistics:
    """Faction-level Royal Stockpile and treasury."""

    faction_id: str
    money: float = 0.0
    royal_stockpile: dict[str, float] = field(default_factory=dict)


@dataclass(frozen=True)
class Recipe:
    """Building production rule: inputs -> outputs (optionally gated by region resource)."""

    building: str
    level: int
    inputs: dict[str, float]
    outputs: dict[str, float]
    requires_region_resource: str | None = None


@dataclass(frozen=True)
class UnitInstance:
    """Minimal unit state for Refit simulation."""

    edu: str
    experience: int
    soldiers: int
    soldiers_max: int
    is_general: bool = False


def run_province_production(
    prov: ProvinceState,
    recipes: Iterable[Recipe],
    natural_growth: dict[str, float] | None = None,
) -> dict[str, float]:
    """Compute raw turn output for a single province before tax/CAP/overflow."""
    produced: dict[str, float] = {}
    for res in prov.resources:
        amt = (natural_growth or {}).get(res, 0.0)
        if amt > 0:
            produced[res] = produced.get(res, 0.0) + amt

    for rec in recipes:
        if prov.buildings.get(rec.building, 0) < rec.level:
            continue
        if rec.requires_region_resource and rec.requires_region_resource not in prov.resources:
            continue
        # Inputs can come from current province stock + already-produced this turn.
        if all((prov.stock.get(k, 0.0) + produced.get(k, 0.0)) >= v for k, v in rec.inputs.items()):
            for k, v in rec.inputs.items():
                take_from_prod = min(produced.get(k, 0.0), v)
                if take_from_prod > 0:
                    produced[k] -= take_from_prod
                rem = v - take_from_prod
                if rem > 0:
                    prov.stock[k] = prov.stock.get(k, 0.0) - rem
            for k, v in rec.outputs.items():
                produced[k] = produced.get(k, 0.0) + v
    return produced


def _distribute_overflow(
    prov: ProvinceState,
    good: str,
    excess: float,
    provinces: dict[str, ProvinceState],
    faction: FactionLogistics,
) -> float:
    """Distribute excess goods to eligible unbesieged friendly neighbors by transport_weight, then Royal Stockpile."""
    if excess <= 0:
        return 0.0
    eligible = [
        provinces[nid]
        for nid in prov.neighbors
        if nid in provinces
        and provinces[nid].owner == prov.owner
        and not provinces[nid].besieged
        and provinces[nid].transport_weight > 0
        and provinces[nid].stock.get(good, 0.0) < provinces[nid].cap
    ]
    total_w = sum(n.transport_weight for n in eligible)
    remaining = excess
    if total_w > 0:
        for n in eligible:
            share = excess * (n.transport_weight / total_w)
            headroom = max(0.0, n.cap - n.stock.get(good, 0.0))
            give = min(share, headroom, remaining)
            if give > 0:
                n.stock[good] = n.stock.get(good, 0.0) + give
                remaining -= give

    if remaining > 0 and not prov.besieged:
        faction.royal_stockpile[good] = faction.royal_stockpile.get(good, 0.0) + remaining
        remaining = 0.0
    return remaining


def step_faction_turn(
    faction: FactionLogistics,
    provinces: dict[str, ProvinceState],
    recipes: Iterable[Recipe],
    natural_growth: dict[str, float] | None = None,
) -> dict[str, float]:
    """Advance one turn for a faction: produce -> tax to Royal Stockpile -> CAP & neighbor overflow."""
    wasted: dict[str, float] = {}
    owned = [p for p in provinces.values() if p.owner == faction.faction_id]
    for prov in owned:
        produced = run_province_production(prov, recipes, natural_growth=natural_growth)
        for good, amt in produced.items():
            if amt <= 0:
                continue
            tax = amt * max(0.0, min(1.0, prov.tax_share)) if not prov.besieged else 0.0
            if tax > 0:
                faction.royal_stockpile[good] = faction.royal_stockpile.get(good, 0.0) + tax
            net = amt - tax
            cur = prov.stock.get(good, 0.0)
            if cur + net <= prov.cap:
                prov.stock[good] = cur + net
            else:
                prov.stock[good] = prov.cap
                excess = (cur + net) - prov.cap
                lost = _distribute_overflow(prov, good, excess, provinces, faction)
                if lost > 0:
                    wasted[good] = wasted.get(good, 0.0) + lost
    return wasted


AUTHORITY_RATIOS = {
    "king": 1.0,
    "heir": 0.5,
    "family_general": 0.1,
    "other_general": 0.0,
}


def allocate_royal_to_province(
    faction: FactionLogistics,
    prov: ProvinceState,
    good: str,
    role: str,
) -> float:
    """Transfer up to role's authority ratio of Royal Stockpile into `prov` without exceeding `prov.cap`."""
    ratio = AUTHORITY_RATIOS.get(role, 0.0)
    if ratio <= 0 or prov.owner != faction.faction_id:
        return 0.0
    headroom = max(0.0, prov.cap - prov.stock.get(good, 0.0))
    available = faction.royal_stockpile.get(good, 0.0) * ratio
    moved = min(headroom, available)
    if moved > 0:
        faction.royal_stockpile[good] -= moved
        prov.stock[good] = prov.stock.get(good, 0.0) + moved
    return moved


def apply_king_death_penalty(prov: ProvinceState, outcome: str) -> float:
    """Apply provincial stock loss on king death: 'natural' -> 0, 'victory' -> 50% CAP, 'defeat' -> 100% CAP."""
    ratio = {"natural": 0.0, "victory": 0.5, "defeat": 1.0}.get(outcome)
    if ratio is None:
        raise ValueError(f"Unknown outcome {outcome!r}")
    if ratio <= 0:
        return 0.0
    penalty = prov.cap * ratio
    total_removed = 0.0
    for good in list(prov.stock):
        take = min(prov.stock[good], penalty)
        if take > 0:
            prov.stock[good] -= take
            total_removed += take
    return total_removed


def trade_arms(
    seller: FactionLogistics,
    buyer: FactionLogistics,
    good: str,
    qty: float,
    unit_price: float,
) -> float:
    """Trade `qty` of `good` from seller's Royal Stockpile to buyer's Royal Stockpile for money."""
    if qty <= 0 or unit_price < 0:
        return 0.0
    avail = seller.royal_stockpile.get(good, 0.0)
    max_affordable = buyer.money / unit_price if unit_price > 0 else qty
    traded = min(qty, avail, max_affordable)
    if traded <= 0:
        return 0.0
    cost = traded * unit_price
    seller.royal_stockpile[good] = avail - traded
    buyer.royal_stockpile[good] = buyer.royal_stockpile.get(good, 0.0) + traded
    buyer.money -= cost
    seller.money += cost
    return traded


def attempt_unit_refit(
    unit: UnitInstance,
    target_edu: str,
    target_max_soldiers: int,
    prov: ProvinceState,
    in_settlement: bool,
    goods_cost: dict[str, float],
    requires_building: str | None = None,
) -> tuple[bool, str, UnitInstance]:
    """Atomic normal-unit Refit: city-only, drops 1 exp level, rolls back on any failure."""
    if unit.is_general:
        return False, "E205_GENERAL_FROZEN", unit
    if not in_settlement:
        return False, "E201_NOT_IN_SETTLEMENT", unit
    if requires_building and prov.buildings.get(requires_building, 0) < 1:
        return False, "E206_MISSING_BUILDING", unit
    for g, amt in goods_cost.items():
        if prov.stock.get(g, 0.0) < amt:
            return False, "E207_INSUFFICIENT_GOODS", unit

    for g, amt in goods_cost.items():
        prov.stock[g] -= amt
    ratio = unit.soldiers / max(1, unit.soldiers_max)
    new_soldiers = max(1, min(target_max_soldiers, round(target_max_soldiers * ratio)))
    new_unit = UnitInstance(
        edu=target_edu,
        experience=max(0, unit.experience - 1),
        soldiers=new_soldiers,
        soldiers_max=target_max_soldiers,
        is_general=False,
    )
    return True, "E000_OK", new_unit
