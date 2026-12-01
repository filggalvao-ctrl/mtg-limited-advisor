# MTG Limited Advisor
# ADVISOR_RESEARCH.md

Last Updated: 2026-12-01

---

# Dataset Overview

Current Dataset:

- 61 Trophy Sealed Events
- 3173 deck list records
- Source: 17Lands Trophy Decks
- Format: Star Trek (TRK)

Philosophy:

These events are not random ladder decks.

The dataset contains decks that achieved:

- 7-0
- 7-1

The objective is not to learn what players play.

The objective is to learn what successful players play.

---

# Interpretation Framework

## Metrics

### Seen

Number of trophy pools where a card appeared.

Example:

Seen = 30

The card appeared in 30 different trophy pools.

---

### Played

Number of trophy decks where the card was included.

Example:

Played = 20

The card was used in 20 different trophy decks.

---

### Play Rate

Formula:

Play Rate =
Played / Seen

Example:

Seen = 20

Played = 15

Play Rate = 75%

---

# Card Categories

## High Inclusion Rate Cards

Definition:

Cards that successful players almost always play when available.

Typical threshold:

Play Rate ≥ 80%

These are potential:

- Auto Includes
- Format Staples
- Build Around Bombs

Further validation required as dataset grows.

---

## Usually Played Cards

Definition:

Cards that successful players frequently include.

Typical threshold:

Play Rate 60% - 79%

These often represent:

- Strong role players
- Efficient removal
- High quality creatures
- Reliable support cards

---

## Context Dependent Cards

Definition:

Cards that appear regularly but are only played in certain decks.

Typical threshold:

Play Rate 40% - 59%

These are currently the most interesting cards for future Advisor development.

Potential reasons:

- Archetype dependency
- Synergy requirements
- Color requirements
- Splash considerations
- Support packages

---

## Rarely Played Cards

Definition:

Cards available in many pools but seldom used.

Typical threshold:

Play Rate < 40%

Potential interpretations:

- Weak sealed cards
- Narrow archetype cards
- Cards requiring heavy support
- Cards overrated by raw statistics

---

# High Inclusion Rate Cards

## Strong Evidence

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
| Risa | 20 | 13 | 65.0 |
| Orion | 20 | 13 | 65.0 |
| Hologram Stalker | 11 | 7 | 63.6 |
| Bajor | 19 | 12 | 63.2 |
| Malfunctioning Holodeck | 32 | 20 | 62.5 |
| Savvy Profiteer | 32 | 20 | 62.5 |
| Common Goal | 29 | 18 | 62.1 |
| Xindi Surveyors | 28 | 17 | 60.7 |
| Xenobotanist | 30 | 18 | 60.0 |

---

# Context Dependent Cards

## High Priority Research Targets

These cards appear frequently enough to be statistically interesting but are not consistently played.

They are likely candidates for future Advisor rules.

| Card | Seen | Played | Rate |
|--------|--------:|--------:|--------:|
| Qo'noS | 17 | 10 | 58.8 |
| Moopsy | 29 | 17 | 58.6 |
| Captain Michael Burnham | 14 | 8 | 57.1 |
| Planetary Patrol | 27 | 15 | 55.6 |
| Sylvia Tilly, Joy of Discovery | 11 | 6 | 54.5 |
| U.S.S. Voyager, Lone Wanderer | 11 | 6 | 54.5 |
| Cloak and Phaser | 11 | 6 | 54.5 |
| Ferenginar | 21 | 11 | 52.4 |
| Cantankerous Captain | 32 | 16 | 50.0 |
| Fugitive Listener | 30 | 15 | 50.0 |
| Dominion Assault Force | 26 | 13 | 50.0 |
| Horta | 20 | 10 | 50.0 |
| Artificial Anomaly | 10 | 5 | 50.0 |
| Astute Terraformer | 30 | 14 | 46.7 |
| Commander Raffi Musiker | 15 | 7 | 46.7 |
| Dal R'El, Augment Orphan | 13 | 6 | 46.2 |
| Ghost of Illyria | 13 | 6 | 46.2 |
| Cha'DIch Investigator | 24 | 11 | 45.8 |
| Perils of the Past | 24 | 11 | 45.8 |
| Blastoneuron | 16 | 7 | 43.8 |
| Pattern Buffer Preservation | 28 | 12 | 42.9 |
| Tactical Officer | 29 | 12 | 41.4 |
| La'An Noonien-Singh, Security | 15 | 6 | 40.0 |

---

# Rarely Played Cards

## Early Candidates

These cards currently appear to underperform in trophy sealed decks.

Additional data required.

| Card | Seen | Played | Rate |
|--------|--------:|--------:|--------:|
| Academy Instructor | 13 | 5 | 38.5 |

---

# Research Questions

## First Contact

Current Observation:

Earlier manual analysis suggested First Contact may be close to an auto-include.

Action:

Increase sample size.

Monitor:

- Seen
- Played
- Play Rate

---

## Pattern Buffer Preservation

Current Observation:

Seen frequently.

Not regularly played.

Hypothesis:

Requires specific deck support.

Potential factors:

- Artifact density
- Counter density
- Tempo shell

---

## Tactical Officer

Current Observation:

Seen frequently.

Only included in approximately 40% of trophy decks.

Hypothesis:

Requires critical mass of artifacts.

---

## Astute Terraformer

Current Observation:

Seen in 30 pools.

Played in only 14 trophy decks.

Hypothesis:

May depend on:

- Land diversity
- Splash strategy
- Color fixing requirements

---

## Ghost of Illyria

Current Observation:

Only played in roughly half of successful decks where available.

Hypothesis:

Powerful card.

May require:

- White commitment
- Specific archetype support
- ETB density

---

# Future Advisor Rules

This section remains intentionally empty.

Rules should only move here after statistical validation.

Examples:

- Requires artifact support.
- Requires dilemma density.
- Requires ETB density.
- Usually splashed.
- Rarely splashed.
- Strong in specific color pairs.

Status:

No rules confirmed yet.

---

# Next Milestone

Target Dataset Size:

100+ Trophy Events

Objectives:

- Stabilize Play Rate estimates.
- Expand Seen counts.
- Identify genuine support dependencies.
- Compare Draftsim inclusion against Trophy inclusion.
- Discover the first validated Advisor rule.
