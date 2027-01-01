<!-- lawwatch: written from data/checks by the check trail; edit the records, not this page -->

# Beobachtung: was gelesen wird und was daraus folgte

[English](README.en.md)

Wie global-law jedes Land beobachtet: [global-law monitoring/](https://github.com/lexifina/global-law/tree/main/monitoring). Diese Seite zeigt dasselbe nur für Deutschland: jedes Lesen einer amtlichen Quelle, wann, und was daraus folgte (Vorschriften hinzugefügt, geändert und entfernt). Maschinenlesbar in [data/checks/](../data/checks/) (JSON Lines, Schema `lexifina-check/1`), in `git log` als Commits mit `Kind: check` und Monat für Monat in [checks/](checks/).

**Letzte Prüfung:** 2027-01-01 15:01 UTC, Gesetze im Internet (Bundesministerium der Justiz): 1 Adressen gelesen; 0 hinzugefügt, 0 geändert, 0 entfernt; die Prüfung ist fehlgeschlagen; 0 nicht veröffentlicht, davon 0 ohne Grund.

## Quellen

| Quelle | Ordner | Wie oft | Letzte erfolgreiche Prüfung | Letztes Ergebnis | Stand |
| --- | --- | --- | --- | --- | --- |
| [Gesetze im Internet (Bundesministerium der Justiz)](https://www.gesetze-im-internet.de) | `bund/gesetze/`, `grundgesetz/` | täglich | — | die Prüfung ist fehlgeschlagen | beobachtet |

## Die letzten 30 Tage

| Beginn (UTC) | Quelle | Gelesen | Hinzugefügt | Geändert | Entfernt | Nicht veröffentlicht (ohne Grund) | Ergebnis | Commits |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| [2027-01-01 15:01](checks/2027-01.md#de-gii-20270101t150103z) | gii | 1 | 0 | 0 | 0 | 0 (0) | die Prüfung ist fehlgeschlagen | — |
| [2027-01-01 14:01](checks/2027-01.md#de-gii-20270101t140103z) | gii | 1 | 0 | 0 | 0 | 0 (0) | die Prüfung ist fehlgeschlagen | — |
| [2027-01-01 13:01](checks/2027-01.md#de-gii-20270101t130103z) | gii | 1 | 0 | 0 | 0 | 0 (0) | die Prüfung ist fehlgeschlagen | — |
| [2027-01-01 12:01](checks/2027-01.md#de-gii-20270101t120102z) | gii | 1 | 0 | 0 | 0 | 0 (0) | die Prüfung ist fehlgeschlagen | — |
| [2027-01-01 11:01](checks/2027-01.md#de-gii-20270101t110102z) | gii | 1 | 0 | 0 | 0 | 0 (0) | die Prüfung ist fehlgeschlagen | — |
| [2027-01-01 10:01](checks/2027-01.md#de-gii-20270101t100102z) | gii | 1 | 0 | 0 | 0 | 0 (0) | die Prüfung ist fehlgeschlagen | — |
| [2027-01-01 09:01](checks/2027-01.md#de-gii-20270101t090103z) | gii | 1 | 0 | 0 | 0 | 0 (0) | die Prüfung ist fehlgeschlagen | — |
| [2027-01-01 08:01](checks/2027-01.md#de-gii-20270101t080103z) | gii | 1 | 0 | 0 | 0 | 0 (0) | die Prüfung ist fehlgeschlagen | — |
| [2027-01-01 05:01](checks/2027-01.md#de-gii-20270101t050104z) | gii | 1 | 0 | 0 | 0 | 0 (0) | die Prüfung ist fehlgeschlagen | — |
| [2026-12-31 11:01](checks/2026-12.md#de-gii-20261231t110103z) | gii | 1 | 0 | 0 | 0 | 0 (0) | die Prüfung ist fehlgeschlagen | — |
| [2026-12-31 05:01](checks/2026-12.md#de-gii-20261231t050108z) | gii | 1 | 0 | 0 | 0 | 0 (0) | die Prüfung ist fehlgeschlagen | — |

## Selbst prüfen

```
python tools/checktrail.py                      # die letzte Prüfung jeder Quelle
python tools/checktrail.py --day 2026-11-23     # jede Prüfung eines Tages
python tools/checktrail.py --act <id>           # wann eine Vorschrift gesehen und veröffentlicht wurde
git log --grep='^Kind: check' --format='%ci %s'  # die Prüfungen in der Historie
```

Rechtskraft hat nur die amtliche Verkündung; die Texte hier sind Kopien zum Lesen und Suchen.
