<!-- lawwatch: written from data/checks by the check trail; edit the records, not this page -->

# Monitoring: what is read and what came of it

[Deutsch](README.md)

How global-law monitors every country: [global-law monitoring/](https://github.com/lexifina/global-law/tree/main/monitoring). This page is the same for Germany only: every time an official source is read, when, and what came of it (acts added, changed and removed). The machine-readable form is [data/checks/](../data/checks/) (JSON Lines, schema `lexifina-check/1`), in `git log` as `Kind: check` commits, and month by month in [checks/](checks/).

**Last check:** 2027-01-01 15:01 UTC, Gesetze im Internet (Federal Ministry of Justice): 1 addresses read; 0 added, 0 changed, 0 removed; the check failed; 0 not published, 0 of them with no reason.

## Sources

| Source | Folders | How often | Last successful check | Last result | State |
| --- | --- | --- | --- | --- | --- |
| [Gesetze im Internet (Federal Ministry of Justice)](https://www.gesetze-im-internet.de) | `bund/gesetze/`, `grundgesetz/` | daily | — | the check failed | watched |

## The last 30 days

| Started (UTC) | Source | Read | Added | Changed | Removed | Not published (no reason) | Result | Commits |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| [2027-01-01 15:01](checks/2027-01.md#de-gii-20270101t150103z) | gii | 1 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2027-01-01 14:01](checks/2027-01.md#de-gii-20270101t140103z) | gii | 1 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2027-01-01 13:01](checks/2027-01.md#de-gii-20270101t130103z) | gii | 1 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2027-01-01 12:01](checks/2027-01.md#de-gii-20270101t120102z) | gii | 1 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2027-01-01 11:01](checks/2027-01.md#de-gii-20270101t110102z) | gii | 1 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2027-01-01 10:01](checks/2027-01.md#de-gii-20270101t100102z) | gii | 1 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2027-01-01 09:01](checks/2027-01.md#de-gii-20270101t090103z) | gii | 1 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2027-01-01 08:01](checks/2027-01.md#de-gii-20270101t080103z) | gii | 1 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2027-01-01 05:01](checks/2027-01.md#de-gii-20270101t050104z) | gii | 1 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-12-31 11:01](checks/2026-12.md#de-gii-20261231t110103z) | gii | 1 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-12-31 05:01](checks/2026-12.md#de-gii-20261231t050108z) | gii | 1 | 0 | 0 | 0 | 0 (0) | the check failed | — |

## Check it yourself

```
python tools/checktrail.py                      # the latest check of every source
python tools/checktrail.py --day 2026-11-23     # every check of a day
python tools/checktrail.py --act <id>           # when an act was seen and published
git log --grep='^Kind: check' --format='%ci %s'  # the checks in the history
```

Only the official publication has legal force; the texts here are copies for reading and searching.
