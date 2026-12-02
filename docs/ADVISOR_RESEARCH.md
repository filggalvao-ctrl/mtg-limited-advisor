# MTG Limited Advisor
# ADVISOR_RESEARCH.md

Last Updated: 2026-12-02

---

# Dataset Overview

Current Dataset

- Trophy Events: 61
- Deck List Records: 3173
- Source: 17Lands Trophy Decks
- Format: Star Trek (TRK)

Purpose

Discover repeatable deckbuilding patterns from successful players.

The goal is not to identify strong cards.

The goal is to identify:

- cards almost always played
- cards frequently omitted
- cards requiring support
- cards requiring specific archetypes
- cards Draftsim may overvalue or undervalue

---

# Methodology

Definitions

Seen

Number of trophy pools where a card appeared.

Played

Number of trophy decks where the card was included.

Play Rate

Played / Seen

Example:

Seen = 20

Played = 15

Play Rate = 75%

---

# Card Classification Framework

## High Inclusion Rate

Play Rate ≥ 80%

Interpretation

Players almost always include the card when available.

Potential Categories

- Auto Include
- Build Around Bomb
- Format Staple

---

## Usually Played

Play Rate 60% - 79%

Interpretation

Strong card.

Commonly included.

May still require context.

---

## Context Dependent

Play Rate 40% - 59%

Interpretation

Card strength appears dependent on:

- archetype
- support
- mana base
- synergy package

These cards are primary Advisor research targets.

---

## Rarely Played

Play Rate < 40%

Interpretation

Often excluded.

Potential causes:

- weak sealed performance
- support requirements
- archetype restrictions

---

# Validated Observations

The following observations have been directly tested against the dataset.

No assumptions.

No theory.

Only confirmed evidence.

---

# Invalidated Observations

## First Contact

Previous Dataset

Seen: 10
Played: 10
Play Rate: 100%

Updated Dataset

Seen: 39
Played: 18
Play Rate: 46.2%

Outcome

Original Auto-Include hypothesis invalidated.

Lesson

Small samples can create misleading conclusions.

Status

Closed Investigation

# Emerging Mechanics

Mechanics observed across multiple independent investigations.

These are not yet Advisor Rules.

---

## Land Diversity

Evidence

Observed independently during investigation of:

- Astute Terraformer
- Class-F Shuttlecraft

Common Companion Cards

- Unexplored Territory
- Ferenginar
- Common Goal
- Xenobotanist
- Xindi Surveyors

Interpretation

Successful trophy decks frequently combine:

- named lands
- color fixing
- land diversity payoffs

Status

Emerging Pattern

Confidence

Medium

---

# High Inclusion Rate Cards

| Card | Seen | Played | Rate |
|--------|--------:|--------:|--------:|
| U.S.S. Discovery, at Black Alert | 11 | 11 | 100.0 |
| The Wrath of Khan | 10 | 10 | 100.0 |
| Excalbian Gamemaster | 10 | 10 | 100.0 |
| Sickbay | 14 | 13 | 92.9 |
| Munitions Enthusiast | 13 | 12 | 92.3 |
| Khaaaaaaaaaaaannn! | 12 | 11 | 91.7 |
| Unexplored Territory | 30 | 26 | 86.7 |
| Transporter Malfunction | 15 | 13 | 86.7 |
| The Duras Sisters | 12 | 10 | 83.3 |
| Plasma Cascade | 32 | 26 | 81.3 |

---

# Usually Played Cards

| Card | Seen | Played | Rate |
|--------|--------:|--------:|--------:|
| Planetary Bombardment | 34 | 25 | 73.5 |
| Resistance Is Futile | 11 | 8 | 72.7 |
| L'Rell, Fierce Visionary | 11 | 8 | 72.7 |
| He's Dead, Jim | 20 | 14 | 70.0 |
| Sarcophagus, Ship of the Dead | 10 | 7 | 70.0 |
| Gowron, Eager for Battle | 13 | 9 | 69.2 |
| Class-F Shuttlecraft | 29 | 20 | 69.0 |
| Hologram Janeway | 16 | 11 | 68.8 |
| Cold-Blooded Crew | 22 | 15 | 68.2 |
| Eject the Warp Core | 34 | 23 | 67.6 |
| Genesis Effect | 27 | 18 | 66.7 |
| Boarding Action | 26 | 17 | 65.4 |
| Temporal Conqueror | 23 | 15 | 65.2 |
| Orion | 20 | 13 | 65.0 |
| Risa | 20 | 13 | 65.0 |
| Hologram Stalker | 11 | 7 | 63.6 |
| Bajor | 19 | 12 | 63.2 |
| Malfunctioning Holodeck | 32 | 20 | 62.5 |
| Savvy Profiteer | 32 | 20 | 62.5 |
| Common Goal | 29 | 18 | 62.1 |
| Xindi Surveyors | 28 | 17 | 60.7 |
| Xenobotanist | 30 | 18 | 60.0 |

---

# Context Dependent Cards

These are currently the most important cards for Advisor research.

They are neither automatic inclusions nor automatic cuts.

| Card | Seen | Played | Rate |
|--------|--------:|--------:|--------:|
| Qo'noS | 17 | 10 | 58.8 |
| Moopsy | 29 | 17 | 58.6 |
| Captain Michael Burnham | 14 | 8 | 57.1 |
| Planetary Patrol | 27 | 15 | 55.6 |
| Ferenginar | 21 | 11 | 52.4 |
| Cantankerous Captain | 32 | 16 | 50.0 |
| Fugitive Listener | 30 | 15 | 50.0 |
| Dominion Assault Force | 26 | 13 | 50.0 |
| Horta | 20 | 10 | 50.0 |
| Astute Terraformer | 30 | 14 | 46.7 |
| Commander Raffi Musiker | 15 | 7 | 46.7 |
| Ghost of Illyria | 13 | 6 | 46.2 |
| Cha'DIch Investigator | 24 | 11 | 45.8 |
| Perils of the Past | 24 | 11 | 45.8 |
| Blastoneuron | 16 | 7 | 43.8 |
| Pattern Buffer Preservation | 28 | 12 | 42.9 |
| Tactical Officer | 29 | 12 | 41.4 |
| La'An Noonien-Singh, Security | 15 | 6 | 40.0 |

---

# Active Research

## Astute Terraformer

Seen: 30

Played: 14

Play Rate: 46.7%

Observed Mechanic

Land Diversity Payoff

Companion Analysis

Most common companions:

- Unexplored Territory (9)
- Ferenginar (8)
- Xindi Surveyors (8)
- Common Goal (7)
- Temporal Conqueror (6)

Observed Pattern

Frequently associated with:

- named lands
- color fixing
- land diversity support cards

Current Hypothesis

Astute Terraformer is primarily a Land Diversity payoff card.

Status

Hypothesis Active

Confidence

Medium

---

## Class-F Shuttlecraft

Seen: 29

Played: 20

Play Rate: 69.0%

Observed Roles

- Mana Fixing
- Mana Ramp
- Late Game Threat

Companion Analysis

Frequently appears with:

- Common Goal
- Xenobotanist
- Xindi Surveyors
- Ferenginar
- Unexplored Territory

Observed Pattern

Frequently present in successful multicolor and land-diversity decks.

Current Hypothesis

Class-F Shuttlecraft functions primarily as a land-diversity support and fixing card rather than an artifact synergy card.

Status

Hypothesis Active

Confidence

Medium

---

## Pattern Buffer Preservation

Seen: 28

Played: 12

Play Rate: 42.9%

Current Observation

No strong artifact package detected.

Initial artifact-support hypothesis weakened.

Status

Research Active

Confidence

Low

---

## Tactical Officer

Seen: 29

Played: 12

Play Rate: 41.4%

Observed Mechanic

Power Matters

Current Observation

No clear Officer tribal package identified.

Current evidence suggests the card performs best in decks capable of regularly attacking with significant board power.

Status

Hypothesis Active

Confidence

Low

---

## Ghost of Illyria

Seen: 13

Played: 6

Play Rate: 46.2%

Observed Mechanic

Blink / ETB Reuse

Companion Analysis

No clear companion package identified.

Current Observation

Successful players appear divided on inclusion.

Current data does not reveal a consistent support package.

Status

Research Active

Confidence

Low

---

# Confirmed Rules

None yet.

Rules should only enter this section after:

- statistical verification
- repeated observation
- validation query

---
# High Priority Investigations

## Pattern Buffer Preservation

Seen: 43

Played: 18

Play Rate: 41.9%

GIH WR: 55.9

Advisor Gap: -14.0

Observed Mechanic

Value / Recursion

Oracle Evidence

- Card selection
- Graveyard setup
- Creature recursion through Beam Me Up

Companion Analysis

Frequently associated with:

- Fugitive Listener
- Tenacious Drone
- Cha'DIch Investigator
- Genesis Effect
- In the Pale Moonlight

Current Observation

No strong artifact package detected.

Companion data instead suggests association with slower black value-oriented shells.

Current Hypothesis

The card generates card quality and recursion value but does not affect board state.

Trophy players appear to prioritise cards that impact combat, removal or mana development.

Status

Hypothesis Active

Confidence

Medium

## Tactical Officer
Gap: -14.4

## Command Decision
Gap: -15.4

## Cha'DIch Investigator
Gap: -17.9

## Oberth-Class Starship
Gap: -20.1

## Cybernetic Specialist

Seen: 40

Played: 13

Play Rate: 32.5%

GIH WR: 53.7

Advisor Gap: -21.2

Observed Mechanic

Surveil / Graveyard Recycling

Companion Analysis

No clear artifact package detected.

No clear Borg package detected.

Current Observation

Successful players frequently omit the card despite positive GIH WR.

Current Hypothesis

The card provides card-selection utility but contributes little to the board state, removal suite, mana development or win conditions.

This may cause trophy players to prioritise higher-impact cards.

Status

Hypothesis Active

Confidence

Medium

# Future Metrics

## Play Rate

Played / Seen

Current Metric

---

## Eligible Play Rate

Played / Eligible Decks

Planned Metric

Purpose

Distinguish:

- weak card

from

- strong card in weak colours

Status

Not Yet Implemented

# Next Milestone

Dataset Goal

100+ Trophy Events

Objectives

1. Expand Play Rate confidence.
2. Investigate Context Dependent Cards.
3. Compare Draftsim and Trophy Player behaviour.
4. Identify first statistically validated Advisor Rule.
