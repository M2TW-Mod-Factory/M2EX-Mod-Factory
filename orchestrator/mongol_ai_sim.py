"""Pure-Python reference simulator for AI .nut behavior & Mongol dual-path event (docs/05)."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ConqueredFactionRecord:
    """Tracks a faction eliminated by the Mongols for tribute & resurrection."""

    faction_id: str
    capital_province_id: str
    province_ids: tuple[str, ...]
    resurrected: bool = False


@dataclass
class MongolState:
    """State machine for Mongol first-conquest dual-path & decline resurrection."""

    faction_id: str = "mongols"
    route: str | None = None  # None | "westernize" | "vassal"
    buildings_unlocked: bool = False
    buildings_locked: bool = False
    tribute_output_ratio: float = 0.5
    decline_region_threshold: int = 3
    conquered: dict[str, ConqueredFactionRecord] = field(default_factory=dict)
    stock: dict[str, float] = field(default_factory=dict)

    def on_conquer_faction(
        self,
        victim_id: str,
        capital_province_id: str,
        province_ids: tuple[str, ...],
        choice: str | None = None,
    ) -> str:
        """Record conquered faction; on first conquest, apply 'westernize' or 'vassal' choice."""
        self.conquered[victim_id] = ConqueredFactionRecord(
            faction_id=victim_id,
            capital_province_id=capital_province_id,
            province_ids=province_ids,
        )
        if self.route is None:
            if choice not in ("westernize", "vassal"):
                raise ValueError(f"First conquest requires route 'westernize' or 'vassal', got {choice!r}")
            self.route = choice
            if choice == "westernize":
                self.buildings_unlocked = True
                self.buildings_locked = False
            else:
                self.buildings_unlocked = False
                self.buildings_locked = True
        return self.route

    def can_construct_building(self) -> bool:
        """Return False when vassal route locks Mongol settlement building upgrades."""
        return not self.buildings_locked

    def step_vassal_tribute(self, province_outputs: dict[str, dict[str, float]]) -> dict[str, float]:
        """In vassal route, transfer discounted output from conquered provinces into Mongol stock."""
        if self.route != "vassal":
            return {}
        gained: dict[str, float] = {}
        for rec in self.conquered.values():
            if rec.resurrected:
                continue
            for pid in rec.province_ids:
                for good, amt in province_outputs.get(pid, {}).items():
                    if amt <= 0:
                        continue
                    tribute = amt * self.tribute_output_ratio
                    self.stock[good] = self.stock.get(good, 0.0) + tribute
                    gained[good] = gained.get(good, 0.0) + tribute
        return gained

    def check_decline_resurrection(self, mongol_region_count: int) -> list[ConqueredFactionRecord]:
        """If Mongol regions <= threshold in vassal route, resurrect conquered factions at their capitals."""
        if self.route != "vassal" or mongol_region_count > self.decline_region_threshold:
            return []
        revived: list[ConqueredFactionRecord] = []
        for rec in self.conquered.values():
            if not rec.resurrected:
                rec.resurrected = True
                revived.append(rec)
        return revived


@dataclass(frozen=True)
class FortNode:
    """Strategic chokepoint fort coordinate."""

    region: str
    x: int
    y: int
    priority: int = 5


@dataclass(frozen=True)
class AiArmySummary:
    """Lightweight army snapshot for AI .nut strategic planning."""

    army_id: str
    province_id: str
    unit_count: int
    in_settlement: bool
    has_refit_candidate: bool = False


def plan_ai_actions(
    armies: list[AiArmySummary],
    fort_nodes: list[FortNode],
    occupied_fort_regions: set[str],
    owned_regions: set[str],
) -> dict[str, list]:
    """Compute deterministic AI actions: refit rotations, army merges, and key fort targets."""
    refits = [a.army_id for a in armies if a.in_settlement and a.has_refit_candidate]

    by_prov: dict[str, list[AiArmySummary]] = {}
    for a in armies:
        if not a.in_settlement and a.unit_count < 20:
            by_prov.setdefault(a.province_id, []).append(a)
    merges: list[tuple[str, str]] = []
    for pid, group in sorted(by_prov.items()):
        if len(group) >= 2:
            group_sorted = sorted(group, key=lambda x: (-x.unit_count, x.army_id))
            target = group_sorted[0]
            for donor in group_sorted[1:]:
                merges.append((donor.army_id, target.army_id))

    fort_targets = sorted(
        [fn for fn in fort_nodes if fn.region in owned_regions and fn.region not in occupied_fort_regions],
        key=lambda fn: (-fn.priority, fn.region),
    )
    return {"refits": refits, "merges": merges, "fort_targets": fort_targets}
