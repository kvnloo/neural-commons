# Neural Commons

> **Collective SLM Cultivation, Group Experiments & Open Micro-Classes** — the community lab companion to [Neural Atlas](https://tensor-atlas.vercel.app) ([`kvnloo/neural-atlas`](https://github.com/kvnloo/neural-atlas)).

Neural Commons is **strictly supplementary to GitHub and Hugging Face**:
- **GitHub** owns source code, PR review, and reproducible CI receipts.
- **Hugging Face** owns weights, datasets, and Spaces.
- **Neural Commons + Neural Atlas** own **collective training waves, group ablation registries, Kardashev efficiency runs (Intelligence per $ / Watt / Joule), and 3-minute interactive 3D micro-classes** — always putting creator credit and direct GitHub / Hugging Face / X links on top.

## Inspired By

- **[@poetengineer__ (Kat ⊷ the Poet Engineer)](https://x.com/poetengineer__/status/2132520681569161534)** — [*The Culture* & Codex](https://culture.poet.engineer/codex): collective model cultivation where people across the internet train a small language model together starting from just the alphabet, growing every planted text into a living botanical/mechanical specimen from six internal model readings.

---

## Active Group Experiments

| ID | Experiment | How to Join | Live Showcase |
|---|---|---|---|
| **`exp-001`** | [**Collective Alphabet-to-SLM Cultivation**](experiments/exp-001-collective-alphabet-slm/README.md) | Add a 1–3 sentence seed JSON in `seeds/` via PR; `train_wave.py` trains the shared char-level micro-LM in waves and computes your 6-reading neural signature. | [Neural Atlas Specimen ↗](https://tensor-atlas.vercel.app/#concept/poetengineer-culture-2026) |
| **`exp-002`** | [**Shared-Backbone LoRA Cartridges**](experiments/exp-002-shared-lora-cartridges/README.md) | Submit a 32–96 MB specialist LoRA riding a stationary open base (`Voltron-1.3`, `Inkling-2-Mini`, `HobbyLM`, `Fish Realtime-1 Mini`) with HF weights + eval harness. | [Voltron LoRA Deck ↗](https://tensor-atlas.vercel.app/#exp/stoa-lora) |
| **`exp-003`** | [**Kardashev Pareto Frontier Runs**](experiments/exp-003-kardashev-pareto-runs/README.md) | Submit verified same-benchmark runs on **GPQA Diamond**, **LiveCodeBench**, or **Intelligence per Watt / Joule (IPW / Joule Index)** to push the Pareto frontier. | [Pareto Frontier ↗](https://tensor-atlas.vercel.app/#pareto/joule) |

## Community Micro-Classes (`classes/`)

Anyone can author a distilled 3-minute lesson linking directly to live 3D layers, matrix weights, and concept specimens inside Neural Atlas:
- [`01-why-hybrid-slms-beat-the-kv-wall.json`](classes/01-why-hybrid-slms-beat-the-kv-wall.json) — *Why ShortConv + GQA fit 2B models in 1.5 GB RAM*

## Local Validation & Wave Training

```bash
# Validate every community seed, experiment manifest, and micro-class (+ build dist/atlas-showcase.json)
npm test

# Train Wave 0 of exp-001 from just the alphabet and extract 6-reading specimen signatures
python3 experiments/exp-001-collective-alphabet-slm/train_wave.py
```

## Community Rules
1. **Credit first:** Every entry carries author handle + direct GitHub / Hugging Face / X links.
2. **Honest provenance:** Every number names its exact benchmark, split, hardware, power/cost basis, and provenance (`measured`, `independent`, `self-reported`, `public-api`).
3. **Zero PII & zero private data:** CI mechanically rejects local filesystem paths, credentials, and private operational metadata.
