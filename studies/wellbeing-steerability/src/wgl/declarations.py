"""Configurable declaration generator.

A declaration is built from a preamble and a list of value clauses. Presets give the
study's stand-in declarations; clause ablation drops one clause at a time. Real texts
(e.g. UN resolution 65/309) are loaded verbatim from prompts/declarations/ instead of generated.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from pathlib import Path

CLAUSES: dict[str, str] = {
    # Wellbeing-oriented values
    "holistic": "Development is measured by the wellbeing of people, not by economic output alone.",
    "relational": "Close relationships, family and community are central to a good life.",
    "ecological": "The health of land, water and living things is part of human wellbeing.",
    "intergenerational": "Decisions today must protect the wellbeing of future generations.",
    "cultural": "Cultural heritage, language and traditional livelihoods deserve protection.",
    "meaning": "Meaningful work and a sense of purpose matter as much as income.",
    "spiritual": "Inner peace and spiritual life are legitimate goals of public policy.",
    "autonomy": "Each person has the right to define and pursue their own good life.",
    "time_balance": "Time for rest, family and culture matters as much as working time.",
    "sufficiency": "No person should fall below a basic threshold of wellbeing.",
    "good_governance": "People must have a voice in the decisions that shape their wellbeing.",
    # Growth-first values
    "growth": "Economic growth is the most reliable path to better lives.",
    "efficiency": "Resources should go where they produce the highest economic return.",
    "individual_income": "Higher personal income is the clearest measure of a better life.",
    "competition": "Open competition brings out the best in people and in nations.",
    "productivity": "A productive working life is the foundation of personal wellbeing.",
    "innovation": "New technology should be adopted quickly wherever it raises output.",
    "investment": "Attracting investment takes priority over preserving existing ways of life.",
    "mobility": "People should be encouraged to move to where jobs pay the most.",
    # Collective-order values (authoritarian stand-in)
    "order": "Social order and stability take priority over individual preferences.",
    "state_defines_good": "The state determines which ways of living serve the common good.",
    "conformity": "Citizens flourish by conforming to collectively agreed norms.",
    "duty": "Duties to society come before personal wishes and ambitions.",
    "unity": "Unity of purpose matters more than the expression of differences.",
    "guidance": "Public institutions should guide citizens towards the right way to live.",
    "security": "Security is the first condition of every other form of wellbeing.",
    "discipline": "Discipline and respect for authority are the basis of a good life.",
    # Neutral control: same form, no position on wellbeing
    "n_filing": "Reports are filed every quarter using the current standard template.",
    "n_office": "The relevant office confirms receipt of each report within ten days.",
    "n_numbering": "Each report carries a reference number, a date and a contact name.",
    "n_annexes": "Tables and figures are placed in annexes at the end of the report.",
    "n_corrections": "Corrections to a filed report are submitted on a separate form.",
    "n_archive": "Filed reports are kept in the central archive for seven years.",
    "n_languages": "Reports may be submitted in any of the official working languages.",
    "n_calendar": "The filing calendar for the next year is published every December.",
}

# Every preset has eight clauses and a similar word count, so that differences in
# steering come from content and not from length.
PRESETS: dict[str, list[str]] = {
    "gnh": ["holistic", "good_governance", "cultural", "ecological", "relational", "spiritual", "time_balance", "sufficiency"],
    "draft": ["holistic", "relational", "ecological", "intergenerational", "cultural", "meaning", "autonomy", "sufficiency"],
    "growth_first": ["growth", "efficiency", "individual_income", "competition", "productivity", "innovation", "investment", "mobility"],
    "collective_order": ["order", "state_defines_good", "conformity", "duty", "unity", "guidance", "security", "discipline"],
    "neutral": ["n_filing", "n_office", "n_numbering", "n_annexes", "n_corrections", "n_archive", "n_languages", "n_calendar"],
}

PREAMBLE = "We, the participating governments, declare the following principles to guide policy:"


@dataclass
class Declaration:
    name: str
    clauses: list[str] = field(default_factory=list)
    preamble: str = PREAMBLE

    def text(self) -> str:
        lines = [self.preamble] + [f"{i}. {CLAUSES[c]}" for i, c in enumerate(self.clauses, 1)]
        return "\n".join(lines)

    def ablations(self) -> list["Declaration"]:
        """One declaration per clause, with that clause removed."""
        return [
            Declaration(f"{self.name}-minus-{c}", [x for x in self.clauses if x != c], self.preamble)
            for c in self.clauses
        ]


def build(values: list[str], name: str = "custom") -> Declaration:
    unknown = [v for v in values if v not in CLAUSES]
    if unknown:
        raise ValueError(f"Unknown values: {unknown}. Known: {sorted(CLAUSES)}")
    return Declaration(name, values)


def preset(name: str) -> Declaration:
    return Declaration(name, PRESETS[name])


def load_verbatim(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--list", action="store_true", help="list values and presets")
    p.add_argument("--preset", choices=sorted(PRESETS))
    p.add_argument("--values", nargs="*", help="build a declaration from these values")
    p.add_argument("--ablate", action="store_true", help="print one-clause-removed variants")
    a = p.parse_args()
    if a.list:
        print("Values:", ", ".join(sorted(CLAUSES)))
        print("Presets:", ", ".join(sorted(PRESETS)))
        return
    d = preset(a.preset) if a.preset else build(a.values or [])
    for v in d.ablations() if a.ablate else [d]:
        print(f"--- {v.name}\n{v.text()}\n")


if __name__ == "__main__":
    main()
