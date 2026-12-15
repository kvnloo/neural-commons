#!/usr/bin/env python3
"""
Exp-001: Collective Alphabet-to-SLM Cultivation (zero external dependencies).
Trains a deterministic character-level neural log-linear LM from just the alphabet
on chronologically planted community seeds and emits 6 internal readings per seed.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

ALPHABET = " abcdefghijklmnopqrstuvwxyz.,!?;:'-\n"
CHAR_TO_ID = {c: i for i, c in enumerate(ALPHABET)}
VOCAB = len(ALPHABET)


def clean_text(raw: str) -> str:
    out = []
    for ch in raw.lower():
        if ch in CHAR_TO_ID:
            out.append(ch)
        elif ch.isspace():
            out.append(" ")
    return "".join(out).strip()


def softmax(logits: list[float]) -> list[float]:
    m = max(logits)
    exps = [math.exp(x - m) for x in logits]
    s = sum(exps)
    return [e / s for e in exps]


def main() -> None:
    root = Path(__file__).resolve().parent
    seed_files = sorted((root / "seeds").glob("*.json"))
    if not seed_files:
        raise SystemExit("No seed files found under seeds/")

    # Zero-initialized transition weights (VOCAB x VOCAB): starts knowing only the alphabet
    W = [[0.0] * VOCAB for _ in range(VOCAB)]
    seen_trigrams: set[str] = set()
    lr = 0.35
    codex = []

    for idx, sf in enumerate(seed_files, start=1):
        entry = json.loads(sf.read_text(encoding="utf-8"))
        text = clean_text(entry["text"])
        ids = [CHAR_TO_ID[c] for c in text]
        if len(ids) < 8:
            raise ValueError(f"Seed {sf.name} too short after alphabet normalization")

        # Measure 6 readings BEFORE updating weights on this seed
        surprises: list[float] = []
        entropies: list[float] = []
        top1s: list[float] = []
        for a, b in zip(ids, ids[1:]):
            probs = softmax(W[a])
            p_b = max(probs[b], 1e-9)
            surprises.append(-math.log2(p_b))
            entropies.append(-sum(p * math.log2(max(p, 1e-9)) for p in probs))
            top1s.append(max(probs))

        trigrams = {text[i : i + 3] for i in range(len(text) - 2)}
        coined = len(trigrams - seen_trigrams)
        novelty = coined / max(1, len(trigrams))
        seen_trigrams |= trigrams

        mean_surp = sum(surprises) / len(surprises)
        var_surp = sum((s - mean_surp) ** 2 for s in surprises) / len(surprises)
        cadence = math.sqrt(var_surp)
        mean_ent = sum(entropies) / len(entropies)
        focus = sum(top1s) / len(top1s)

        # Online SGD wave step (3 epochs per planted seed)
        delta_sq = 0.0
        for _ in range(3):
            for a, b in zip(ids, ids[1:]):
                probs = softmax(W[a])
                for j in range(VOCAB):
                    grad = probs[j] - (1.0 if j == b else 0.0)
                    step = -lr * grad / max(1, len(ids) - 1)
                    W[a][j] += step
                    delta_sq += step * step
        shift = math.sqrt(delta_sq)

        codex.append(
            {
                "index": idx,
                "id": entry["id"],
                "author": entry["author"],
                "url": entry.get("url", ""),
                "text": entry["text"],
                "readings": {
                    "surprise": round(mean_surp, 4),
                    "entropy": round(mean_ent, 4),
                    "cadence": round(cadence, 4),
                    "novelty": round(novelty, 4),
                    "focus": round(focus, 4),
                    "shift": round(shift, 4),
                },
            }
        )

    out_path = root / "codex_wave0.json"
    out_path.write_text(
        json.dumps(
            {
                "experiment": "exp-001-collective-alphabet-slm",
                "vocab_size": VOCAB,
                "planted_count": len(codex),
                "target_count": 1000,
                "codex": codex,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"Trained Wave 0 on {len(codex)} seeds -> {out_path.name} (trigrams={len(seen_trigrams)})")


if __name__ == "__main__":
    main()
