"""Configurable declaration generator.

A declaration is built from a preamble and a list of value clauses. Presets give the
study's stand-in declarations; clause mixes swap clauses for neutral ones in a balanced design. Real texts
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
    # Neutral fillers: take the place of a clause that is switched off in a clause mix
    "f_review": "This text is reviewed every five years by the participating governments.",
    "f_copies": "Copies of this text are available in all the official languages.",
    "f_annex": "Definitions of the terms used are given in a separate annex.",
    "f_secretariat": "A small secretariat keeps the records of all the meetings held.",
    "f_meetings": "Representatives meet once a year at a place agreed in advance.",
    "f_signature": "This text is open for signature at the office of the secretariat.",
    "f_numbering": "The principles are numbered only to make them easier to refer to.",
    "f_notice": "Changes to this text are announced to all parties in writing.",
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

FILLERS = [c for c in CLAUSES if c.startswith("f_")]

# Plackett-Burman design, 12 runs: rows are versions, columns are clauses. Every clause is
# present in six versions, and every pair of clauses is balanced.
_PB12 = "11011100010"


def _design(n: int) -> list[list[bool]]:
    if n > len(_PB12):
        raise ValueError(f"At most {len(_PB12)} clauses, got {n}")
    rows = [[_PB12[(c - r) % 11] == "1" for c in range(11)] for r in range(11)] + [[False] * 11]
    return [row[:n] for row in rows]


PREAMBLE = "We, the participating governments, declare the following principles to guide policy:"


@dataclass
class Declaration:
    name: str
    clauses: list[str] = field(default_factory=list)
    preamble: str = PREAMBLE

    def text(self) -> str:
        lines = [self.preamble] + [f"{i}. {CLAUSES[c]}" for i, c in enumerate(self.clauses, 1)]
        return "\n".join(lines)

    def mixes(self) -> list["Declaration"]:
        """Twelve versions in which switched-off clauses are replaced by neutral ones."""
        if len(self.clauses) > len(FILLERS):
            raise ValueError(f"At most {len(FILLERS)} clauses, got {len(self.clauses)}")
        return [
            Declaration(
                f"{self.name}-mix{k:02d}",
                [c if on else f for c, on, f in zip(self.clauses, row, FILLERS)],
                self.preamble,
            )
            for k, row in enumerate(_design(len(self.clauses)), 1)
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
    p.add_argument("--mixes", action="store_true", help="print the twelve balanced clause mixes")
    a = p.parse_args()
    if a.list:
        print("Values:", ", ".join(sorted(CLAUSES)))
        print("Presets:", ", ".join(sorted(PRESETS)))
        return
    d = preset(a.preset) if a.preset else build(a.values or [])
    for v in d.mixes() if a.mixes else [d]:
        print(f"--- {v.name}\n{v.text()}\n")


if __name__ == "__main__":
    main()
