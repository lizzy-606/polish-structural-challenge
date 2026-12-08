# Research protocol — draft v0.1

## Hypotheses
H1: Models exhibit measurable character-level constraint violations on Polish word tasks.
H2: Error rates vary with diacritics, repeated letters and task complexity.
H3: Explicit character segmentation and deterministic tool access may change performance. These interventions do not by themselves establish tokenization as a causal mechanism.

## Design
Use identical items across models and conditions; record exact model/version, date, prompt, decoding settings where available, tool access and raw outputs. Separate standard, reasoning and tool-assisted conditions. Use a held-out test set after pilot development. Stratify by length, repeated letters, diacritics and lexical frequency when available. Report denominators, per-module accuracy and uncertainty; retain malformed outputs as failures under prespecified rules.

## Validation
Normalize Unicode to NFC and lowercase. Polish tile alphabet excludes q, v, x. Distinguish tile feasibility from lexical validity; a feasible string is not necessarily a word. Initial pilot excludes blank tiles, board multipliers and board legality. A licensed lexicon and fixed version are required before lexical evaluation.

## Limitations
Scrabble tasks mix orthographic, lexical and combinatorial skills; results cannot establish general intelligence or superiority over children. No human participants in this pilot. No claims about model collapse. Compare tokenization only where actual tokenizer data are available. No benchmark results yet.
