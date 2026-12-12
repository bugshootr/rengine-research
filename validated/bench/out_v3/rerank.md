# Reranking local vs embeddings (date de calibrare etichetate)

Surse etichetate pe tema (n, utilitate medie): home battery storage degradation: n=190, 41%; remote work productivity: n=104, 50%; intermittent fasting muscle mass: n=115, 44%
Metricile se calculeaza in fiecare tema si se mediaza. Precision@k e calculat pe sursele etichetate (nu pe toata populatia).

| metrica | embeddings actuale (model2vec) | MiniLM-L-12 (0,12 GB) | bge-reranker-base (1 GB) |
|---|---|---|---|
| AUC | 0.75 | 0.84 | 0.83 |
| Precision@10 | 57% | 83% | 67% |
| Precision@50 | 57% | 65% | 65% |
| Precision@100 | 49% | 52% | 54% |
| Recall daca pastrezi 90% | 99% | 100% | 100% |
| Recall daca pastrezi 75% | 89% | 96% | 94% |
| Recall daca pastrezi 50% | 60% | 70% | 70% |
| Recall daca pastrezi 25% | 32% | 38% | 38% |
| Surse scoase la recall 95% (economie LLM) | 20% | 23% | 23% |
| Surse scoase la recall 90% (economie LLM) | 25% | 31% | 30% |
| Pozitia medie a surselor valoroase (0%=sus) | 42% | 33% | 34% |
| Cea mai slaba pozitie a unei surse valoroase | 88% | 78% | 81% |
| Respinse gresit de motor, recuperate (prag la recall 95%) | 26/34 | 29/34 | 28/34 |
| Respinse corect, care raman respinse | 60/90 | 62/90 | 62/90 |

AUC pe teme: embeddings actuale (model2vec): home battery stora 0.62, intermittent fasti 0.76, remote work produc 0.86; MiniLM-L-12 (0,12 GB): home battery stora 0.80, intermittent fasti 0.82, remote work produc 0.89; bge-reranker-base (1 GB): home battery stora 0.82, intermittent fasti 0.81, remote work produc 0.87

Diferenta de AUC fata de embeddings (IC 95%, bootstrap pe teme): MiniLM-L-12 (0,12 GB): +0.09 (+0.05 … +0.13); bge-reranker-base (1 GB): +0.09 (+0.05 … +0.13)
- MiniLM-L-12 (0,12 GB): 1493 perechi in 45s (33.5 perechi/s, benchmarkul rula in paralel)
- bge-reranker-base (1 GB): 1493 perechi in 146s (10.2 perechi/s, benchmarkul rula in paralel)