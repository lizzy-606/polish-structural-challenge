# Polish Scrabble Challenge (PSC)

A research benchmark for character-level operations, morphological generalization, lexical validity and combinatorial reasoning in Polish large language models.

**Status:** exploratory pilot; no empirical claims yet.

## Research question
Do strong mathematical reasoning capabilities coexist with reliable operations on the internal structure of Polish words? Which errors reflect representation, lexical knowledge, or constraint checking?

## Modules
- PSC-01: character identification and counting
- PSC-02: tile multiplicity and diacritics
- PSC-03: anagrams and lexical validity
- PSC-04: morphological generalization
- PSC-05: score optimization and board constraints

## Quick start
Python 3.10+; no external dependencies for the initial validator.

```sh
python -m unittest discover -s tests -v
```

See [research protocol](docs/protocol.md). The pilot is not a validated intelligence test or a full Scrabble engine. No human comparison is claimed.

Related research: [Polish Tokenizer Morphological Profile](https://github.com/lizzy-606/pl-tmp). Lexical resources and licensing remain to be selected.
