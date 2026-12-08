# Polish Scrabble rules — implementation reference

Sources consulted 2026-12-08:
- Polish Scrabble Federation (PFS), [game rules](https://pfs.org.pl/reguly.php).
- PFS, [tournament regulations](https://pfs.org.pl/regulaminy.php), amendments listed through 2024-02-01.
- OSPS is the lexical authority identified by PFS. Machine-readable access, version and licensing remain unresolved.

## Engine requirements
- 15 × 15 board; center H8; opening move covers center and forms a word of at least two letters.
- 100 tiles including two zero-value blanks; each player starts with seven tiles. A blank's assigned letter remains fixed.
- Place new tiles along one axis; the resulting word must be continuous and connected to existing play after opening.
- Check every newly formed word, including perpendicular words, against the reference lexicon.
- Score each new word separately: letter multipliers before word multipliers; premiums apply only to newly occupied squares, including when a new tile contributes to multiple words. Add 50 for placing seven tiles.
- Refill rack to seven or until bag exhausted, drawing without replacement.
- Support play, exchange and pass. Exchange draws replacement tiles before returning discarded tiles. Verify exchange eligibility before implementing.
- End on empty bag and empty rack, or consecutive passes as specified by PFS (four in a two-player tournament). Exchanges and forfeits are distinct from passes.
- Apply remaining-rack deductions and appropriate endgame transfer.
- Record board coordinates, tiles, blank assignments, rack, bag state, score and turn history.

## Benchmark-specific decisions (proposed)
Two players; deterministic seeded bag; engine validates moves without exposing the lexicon to unaided models. Record invalid attempts separately; define challenge/forfeit policy before experiments. Physical clock and tournament etiquette are outside initial scope. Official tile distribution and premium-square map must be verified and encoded before full-game testing.

## Regression examples
- Opening move missing H8 must fail.
- BAŻANT through existing N uses five rack tiles.
- SROKA parallel to BAŻANT can create BA when its final A lies immediately below B and all other adjacent cells permit the move.
- A newly placed premium tile contributing to both words affects both scores.
- An already occupied premium square cannot be reused.
- Reject any move producing an invalid cross-word, even if its main word is valid.

This is an implementation summary, not a reproduction of the official rules. No claim of PFS endorsement or complete rules compliance.
