# Costul evaluării LLM: 500 / 1.000 / 2.000 de surse (ESTIMARE, de înlocuit cu măsurarea)

Metoda: export real `llm-export --task review` pe cercetarea #1 din `bench_v2.db` (208 surse,
372.032 caractere): **1.768 caractere ≈ 440 tokeni de intrare pe sursă**. Tokenii sunt aproximați
la 4 caractere/token (text englez), fără tokenizer. Ieșirea e estimată din formatul cerut:
scoruri + până la 6 afirmații cu citat ≈ 300–450 tokeni/sursă la evaluarea aprofundată și
≈ 10 tokeni/sursă la screening (doar `id: scor`). Se va înlocui cu valorile măsurate la evaluarea
LLM a temelor noi.

Două etape (arhitectura propusă):
1. **Screening conceptual LLM**: titlu + cel mai relevant pasaj (~400 caractere) ≈ 130 tokeni de
   intrare/sursă; răspuns scurt.
2. **Evaluare aprofundată**: doar sursele trecute de screening (presupunere: 40–60%), cu pasajele
   relevante (~1.770 caractere) și extragerea afirmațiilor cu citat.

| surse | screening: intrare / ieșire | evaluare (50% trec): intrare / ieșire | total tokeni | loturi copy-paste* |
|---|---|---|---|---|
| 500 | ~70k / ~5k | ~110k / ~95k | ~280k | ~4 screening + ~13–17 evaluare |
| 1.000 | ~140k / ~10k | ~220k / ~190k | ~560k | ~8 + ~25–35 |
| 2.000 | ~280k / ~20k | ~440k / ~380k | ~1,1M | ~16 + ~50–65 |

Fără screening (evaluare aprofundată pe toate): 500 → ~420k, 1.000 → ~850k, 2.000 → ~1,7M tokeni.

*Lot = o lipire în ChatGPT/Claude. Limita practică e IEȘIREA unui răspuns de chat (câteva mii de
tokeni): ~15–20 de surse pe răspuns la evaluarea aprofundată, ~300–400 la screening. Prin
Claude Code (eu ca evaluator), aceeași cantitate de tokeni se consumă din planul tău, fără
copy-paste.
