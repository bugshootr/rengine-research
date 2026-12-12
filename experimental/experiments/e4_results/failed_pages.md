141 stored HTML pages that the engine marked failed/no text or partial/short text
| extractor | pages with >=120 words | of those, block/cookie page | usable (>=120 words, not block page) | median words |
|---|---|---|---|---|
| ours | 0 | 0 | 0 | 14 |
| traf_recall | 0 | 0 | 0 | 14 |
| resiliparse | 1 | 0 | 1 | 0 |
| resiliparse_page | 5 | 0 | 5 | 17 |
| readability | 0 | 0 | 0 | 0 |

Recovered (ours < 120 words, alternative usable): {'resiliparse_page': 5, 'resiliparse': 1}
Pages ours misses that at least one alternative recovers: 5
