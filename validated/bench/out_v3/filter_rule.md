# Regula "doar gunoi" pentru filtre

## calibrare: A=0.34, obj_hits>=1, R_pre=0.2, R_con=0.32

| etapa | respingeri gresite recuperate | gunoi inca respins | respinse azi -> trimise la LLM |
|---|---|---|---|
| pre | 40/42 (95%, IC95 84%-99%) | 69/177 (39%, IC95 32%-46%) | 1052/1446 |
| content | 17/17 (100%, IC95 82%-100%) | 1/19 (5%, IC95 1%-25%) | 168/181 |

Respingeri gresite pe care regula tot le-ar respinge:
- [pre] Effects of Four Weeks of Alternate-Day Fasting with or Without Protein Supplementation-A R (rel 0.00, termeni subiect 25%, obiectiv 0)
- [pre] The Real Reasons Companies Are Forcing You Back To The Office (rel 0.03, termeni subiect 33%, obiectiv 0)

## verificare pe temele noi (neatinse la calibrare): A=0.34, obj_hits>=1, R_pre=0.2, R_con=0.32

| etapa | respingeri gresite recuperate | gunoi inca respins | respinse azi -> trimise la LLM |
|---|---|---|---|
| pre | 15/15 (100%, IC95 80%-100%) | 12/37 (32%, IC95 20%-49%) | 317/376 |
| content | 1/1 (100%, IC95 21%-100%) | 1/4 (25%, IC95 5%-70%) | 31/34 |

