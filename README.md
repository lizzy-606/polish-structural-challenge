# Polish Structural Challenge (PSC)

A diagnostic research project investigating character-level reasoning, morphological generalization, lexical competence and combinatorial reasoning in large language models using tasks inspired by the mechanics of Polish-language SCRABBLE® and other crossword-style word games.

**Status: exploratory prototype (pre-release).** The current implementation checks tile feasibility only. A complete game engine, benchmark dataset and empirical results are planned.

Author: Elżbieta Dawidek ([ORCID](https://orcid.org/0009-0000-0433-6095)).

## Research question

How reliably can language models move between character, token, morphological, lexical and spatial representations while respecting changing game constraints? Which errors reflect representation, lexical knowledge or constraint checking? The project explores asymmetries between different forms of task competence without assuming a particular outcome.

## Modules

- PSC-01: character identification and counting
- PSC-02: tile multiplicity and diacritics
- PSC-03: anagrams and lexical validity
- PSC-04: morphological generalization
- PSC-05: board constraints, scoring and strategic planning

## Quick start

Python 3.10+; no external dependencies for the initial validator.

```sh
python -m unittest discover -s tests -v
```

## Research documentation

- [Research protocol](docs/protocol.md)
- [Rules implementation reference](docs/rules.md)
- [Exploratory session](docs/exploratory-session-2026-12-08.md)
- [Development roadmap](ROADMAP.md)

The planned deterministic referee will validate model moves independently. The pilot is not a validated intelligence test or a complete Scrabble engine. No human comparison or causal claim about tokenization is established.

## Related research

- [Polish Tokenizer Morphological Profile (PL-TMP)](https://github.com/lizzy-606/pl-tmp)
- [Author's publication profile](https://orcid.org/0009-0000-0433-6095)
- [Author's essays](https://elzbietadawidek.substack.com/archive)

## Citation and licensing

See [CITATION.cff](CITATION.cff) for citation metadata. Original repository software and accompanying documentation are licensed under [MIT](LICENSE). Third-party lexicons, trademarks and external materials are excluded from this grant; their respective terms apply. No third-party lexicon is distributed by the current prototype. SCRABBLE® is referenced solely to identify the game inspiring the research. The trademark belongs to its respective owners. This independent research project is not affiliated with, sponsored by, or endorsed by the trademark holders or the Polish Scrabble Federation.
