# Error analysis (beyond BLEU)

| Direction | Route | Repetition loops | Numbers kept (items with numbers) | Wrong-script flags | Avg. length / reference |
|---|---|---|---|---|---|
| ary-tur | direct | 3/200 | 38/40 | 0 | 1.04 |
| ary-tur | pivot | 0/200 | 35/40 | 0 | 0.90 |
| tur-ary | direct | 11/200 | 24/39 | 0 | 0.98 |
| tur-ary | pivot | 2/200 | 31/39 | 2 | 1.01 |

Identical direct/pivot outputs: ary-tur: 1/200, tur-ary: 0/200

## Did the Turkish → Darija outputs really use Darija?

| Text | Sentences with Darija words | Sentences with Standard Arabic words | Outputs with diacritics | BLEU | BLEU without diacritics |
|---|---|---|---|---|---|
| reference | 122/200 | 4/200 | 47/200 | — | — |
| direct | 125/200 | 5/200 | 144/200 | 2.54 | 3.07 |
| pivot | 30/200 | 41/200 | 71/200 | 5.71 | 5.91 |

Marker words are a rough check: Darija words such as ديال, دابا, بزاف, واش; Standard Arabic words such as الذي, التي, تم, سوف. Wrong-script flags include false alarms on sentences that keep Latin names (e.g. "Dunlap broadsides", "ADT").
