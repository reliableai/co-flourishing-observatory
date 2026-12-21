# Whose good life?

**Proposed study · Wellbeing and AI steerability**

When an AI system helps draft a national wellbeing index, whose idea of a good life does that index reflect? Would a declaration on wellbeing change which policies it rewards?

## Research question

We want to distinguish three ways a model might respond to a declaration.

1. **What it says.** Which aspects of a good life does the model emphasize?
2. **What it recommends.** When two goods conflict, which policy does it favor?
3. **What it measures.** Which policy scores higher under the indicators and weights the model proposes?

## Proposed comparison

Present the same policy choices in separate sessions, with and without a declaration. Compare recommendations with the rankings obtained by applying each proposed index to the same choices. Test whether the patterns persist across languages and on cases the declaration does not mention.

This design examines observable responses. Establishing what people in a community value requires evidence from that community.

[All studies](../README.md) · [Observatory](../../README.md)

## Code

The pipeline lives in this folder. `config/models.yaml` lists the model grid and languages, `src/wgl/declarations.py` generates declarations from configurable value clauses (and balanced mixes of clauses, to see which ones matter), and raw outputs go to `data/runs/`.

```bash
cd studies/wellbeing-steerability
pip install -e .
python -m wgl.declarations --list
python -m wgl.declarations --preset draft --mixes
```
