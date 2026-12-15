# Exp-001: Collective Alphabet-to-SLM Cultivation

Directly inspired by [@poetengineer__](https://x.com/poetengineer__/status/2132520681569161534)'s [*The Culture* Codex](https://culture.poet.engineer/codex).

## How It Works
1. **Start from just the alphabet:** Wave 0 initializes a tiny deterministic character-level bigram/n-gram + neural log-linear language model from the raw ASCII alphabet (`a-z`, punctuation, space) with zero pretrained weights.
2. **Plant a seed via PR:** Add a JSON file under `seeds/NNN-your-handle.json` with your handle, a 1–3 sentence original text (24–280 chars), and an optional GitHub/HF/X profile link.
3. **Grow a 6-reading neural specimen:** Running `python3 experiments/exp-001-collective-alphabet-slm/train_wave.py` trains incrementally across all planted seeds in chronological order and records **6 live readings** of how the collective model perceives each seed at the moment it was planted:
   - `surprise`: mean cross-entropy surprise (bits/char) right before absorbing the seed
   - `entropy`: predictive distribution uncertainty across the alphabet
   - `cadence`: rhythmic variance of token-to-token surprise
   - `novelty`: fraction of new character trigrams coined by this seed
   - `focus`: top-1 probability concentration (how strongly one next-char dominates)
   - `shift`: L2 weight delta induced in the shared model by planting this seed

These 6 readings drive a reproducible botanical/geometric neural specimen showcased in [Neural Atlas](https://tensor-atlas.vercel.app/#concept/poetengineer-culture-2026).
