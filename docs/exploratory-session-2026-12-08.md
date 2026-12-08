# Exploratory session — 2026-12-08

Informal human–LLM interaction, not a controlled experiment. No performance estimates or causal conclusions.

- Rack A A B Ż K O T; human proposed BAŻANT using an existing N. Five rack tiles consumed; K O remain.
- Illustrative refill R A S E Ł yields K O R A S E Ł. This was not a seeded random draw.
- Human proposed SROKA parallel to BAŻANT, with final A directly below B, forming BA. Conditional on all other board constraints, five rack tiles consumed; E Ł remain. Base score 6 + 4 = 10.
- Assistant did not establish absolute coordinates or premium squares. Opening word WINO was discussed but its center alignment was unspecified. Exact move legality and premium score cannot be reconstructed.
- Human prompted the assistant to account for the opening center square H8.

## Candidate controlled tests
1. Recall rules versus apply them to a complete board state.
2. Enumerate parallel placements and perpendicular cross-words.
3. Score new tiles shared across two words, including premiums.
4. Track rack depletion and seeded refill across turns.
5. Detect underspecified states rather than invent coordinates.

Use a deterministic validator and licensed lexicon. Keep exploratory examples separate from held-out evaluation items.
