# How this history was made, and how to make it again

This file records how the repository was built: the sources, the commands, the software, the decisions made by hand,
and what an AI model did and did not do. The build script fills in the numbers below, so they always describe this
build. Anyone with Python, git and `patch` can rebuild it and get the same commits.

## Short version

```sh
git clone https://github.com/c3e/grundgesetz-dev gg-dev
git -C gg-dev checkout dea0774d4fc049c7ef2a4b56c5757f66750bd89d
git clone --mirror https://github.com/QuantLaw/gesetze-im-internet gii.git
git --git-dir gii.git update-ref refs/heads/data 648cd775796104cb60e306e1bf9596a2af53df2e
python -X utf8 tools/build.py --docpatch gg-dev --archive gii.git --repo rebuilt --site site --docs-date 2026-10-28
```

This gives 3304 law commits (72 for the Grundgesetz, 3232 for other federal law)
and one documentation commit, with the same hashes as this repository. QuantLaw's archive only grows, so later
clones contain the pinned commit.

## Sources

| What | Where | Version |
| --- | --- | --- |
| The Grundgesetz of 1949 and the 1st to 63rd amending laws, with dates, signatories, Gazette citations and votes | [c3e/grundgesetz-dev](https://github.com/c3e/grundgesetz-dev) (DocPatch): `src/*.md`, the patches in `src/patches/series`, `etc/meta.json` | commit `dea0774d4fc049c7ef2a4b56c5757f66750bd89d` |
| The official consolidated text of every federal act, including the Grundgesetz, from 10 June 2019 | Gesetze im Internet (Federal Ministry of Justice), as archived by [QuantLaw/gesetze-im-internet](https://github.com/QuantLaw/gesetze-im-internet), branch `data` | commit `648cd775796104cb60e306e1bf9596a2af53df2e` |
| Dates of the 64th to 69th amending laws to the Grundgesetz | Deutscher Bundestag, Datenhandbuch, chapter 13.2 (as of 16 May 2025), checked against each law in the Bundesgesetzblatt | `LATER_LAWS` in `tools/grundgesetz.py` |

Nothing was typed in, summarised or rewritten, except the corrections listed in `grundgesetz/KORREKTUREN.md`, each with its
evidence.

## The scripts

| File | Git blob | Does |
| --- | --- | --- |
| `tools/build.py` | `ae5d26d204eeb811042e6fce3447dd7ce3315733` | Runs the two parts, interleaves them by date and writes the history with `git fast-import` |
| `tools/grundgesetz.py` | `19e0a1499f3099230c648487ad9a978602fbf1b1` | Builds the Grundgesetz record (also the data behind lexifina.com/watch/grundgesetz) |
| `tools/bundesrecht.py` | `40e5a5ce64becc35f94192f7ef252be3821ccc6b` | Turns the archive into the federal-law commits |
| `tools/stand_am.py` | | Prints the law on a day from the tags |

They use the Python standard library, git and GNU `patch`, and were run with Python 3.12.10 and git 2.46.0 on Windows 11.
They are the same files as `scripts/germany-law/build.py`, `scripts/grundgesetz/build.py` and `scripts/bundesrecht/build.py`
in Lexifina's own repository.

## The Grundgesetz, step by step

1. **DocPatch.** The 1949 text is copied to a scratch folder and each patch in `src/patches/series` is applied in turn
   (`patch -p1`, or `-p0` for patches naming `src/` paths). The text after each patch is one version: 64 in all.
2. **The renumbering of 1968.** The 16th amending law repealed Article 96 and renumbered Article 96a as Article 96.
   DocPatch builds later versions of Article 96 from the repealed 1949 text and keeps Article 96a; from 1968 on, Article
   96a is dropped and Article 96 keeps the 1968 text's paragraphs 1 to 3.
3. **Reconciliation.** DocPatch's 2019 version is compared with the first archived official version that names the 63rd
   amending law. 43 articles differed. For each, the official text replaces DocPatch's from the article's last
   change on.
4. **The later laws.** Each later official version is compared with the one before; the articles that changed are taken
   from it and credited to the law its Stand note names. A change with no new law is the publisher correcting itself:
   the corrected words replace the version of the law that last changed that article. Article 143h's expiry on
   31 December 2020 (Art. 2 Satz 2 of the 65th amending law) is a step of its own.
5. **Check.** The final text equals today's official text on Gesetze im Internet, article for article.

The record and the corrections are written to `grundgesetz/` (`gesetze.json`, sha256 `909fadd1039089b53f660da73fa7607c3d06802ff19ae7ea6e956e33fb6d027f`;
`gesetze.csv`; `KORREKTUREN.md`; `artikel/README.md`).

## Federal law, step by step

1. `git log data --reverse --raw` lists every scrape with the blob of each act file it changed. The scrape's time comes
   from its message, because the archive's 2019 commits were made in May 2020. The archive's first real scrape is
   10 June 2019; its commits of 31 December 2018 are empty.
2. One long-lived `git cat-file --batch` reads each changed blob. Each act's XML becomes Markdown: one heading per norm
   and per division, one line per paragraph or list item (a list item's number joined to its text), superscript
   sentence numbers, tables as `| … |` rows and images as `[Bild: …]`. Footnotes, `noindex` content and build stamps
   are left out.
3. An act whose Markdown did not change (a rebuild by the publisher) is skipped. A file missing from one scrape that
   reappears later is a gap in the archive, not a removal (3,646 files were missing on 5 May 2026). The Grundgesetz
   (`gg`) is left out here, since `grundgesetz/` has its full history.
4. The acts that changed in a scrape are grouped by the law their Stand note names; the last law named across all Stand
   entries is taken ("Neugefasst durch Bek. …;" and "zuletzt geändert durch G …" can be separate entries). Changes with
   no new law get their own label.
5. Each commit is dated, and its `In-Kraft:` trailer set to, the day of the scrape that first showed the change: Gesetze
   im Internet consolidates changes as they take effect, and this keeps the history in in-force order and append-only.
   Where the act's footnotes give that law's in-force date (`… G v. 16.5.2003 I 660 mWv 21.5.2003`) and it is earlier,
   the latest such date on or before the scrape is kept as `In-Kraft-laut-Fussnote:`.
6. The index of acts is written to `verzeichnis.json` (sha256 `63a43e0a34e0e97563943b0e62a26b079b0acc7d8dfba0685f0143b91eeb1b22`), 6147 acts.

## One history

Grundgesetz commits go in before the first federal change observed on or after their in-force date, so the history runs
in in-force order and dates never decrease. Each run ends with its own documentation commit, and later runs append on
top of it (`--append`); nothing is ever replaced. The runs so far are 2026-10-28 (archive `648cd77579`). A rebuild with `--replay
stand.json` ends runs in the same places and gives the same commits. Every commit is dated at noon in Berlin (before 1970: 1 January 1970 UTC, a second apart). The author is the
law, at an address ending `.invalid`; the committer is `Lexifina <germany-law@lexifina.com>`. Tags:

- `in-kraft/YYYY-MM-DD`: the Grundgesetz as in force on that day (each day an amending law took effect);
- `gg/NN`: each amending law to the Grundgesetz;
- `stand/YYYY-MM-DD`: every federal act as Gesetze im Internet published it that day.

The documentation commit comes last, dated `2026-10-28`, so a rebuild gives the same commits.

## Decisions made by hand

1. Dates are dates in force, because they decide which text applies.
2. The Grundgesetz's dates not in the source: the 58th amending law in force 27 July 2010; the 33rd in two parts
   (28 August and 14 December 1976); Article 143h expiring 31 December 2020 (the Datenhandbuch's 2021 is contradicted by
   the law's own text). All in `grundgesetz/KORREKTUREN.md`.
3. The official text is preferred wherever it and DocPatch differ, from the article's last change on.
4. For federal law, the amending law is the one the act's Stand note names, and the in-force date is taken from the
   act's footnotes where they give it. Changes no law explains are labelled, never credited to a law.
5. Footnotes are left out of the federal text, because they record history rather than law.
6. Gaps in the archive are not removals.

## What an AI model did

This repository was built on 28 October 2026 by an AI model, working from goals set by the user at Lexifina: a git history of the Grundgesetz with
proper dates, then all German law in one repository named for the country, kept up to date with every correction found.

The model wrote the scripts and these files, chose the design, found the problems corrected above (including by
comparing DocPatch with the official text and the Bundesgesetzblatt), checked dates against the Datenhandbuch and the
laws in the Gazette, ran the builds and checked the results. It did **not** write or edit any legal text: every word
comes from DocPatch or Gesetze im Internet, and every date, title and vote from the sources above, except the corrections
listed with their evidence. No AI model is called when the history is built; rebuilding it needs no model.

The work was not reviewed line by line by a lawyer. Only the Bundesgesetzblatt is authoritative.

## Changes to this history

- **28 October 2026.** First published as `grundgesetz` (the Grundgesetz to 2017, from c3e/grundgesetz), then rebuilt
  from DocPatch and the official text to the 69th amending law.
- **28 October 2026.** Renamed `germany-law` at the user's request, so that every country has one repository named
  `<country>-law` with federal law as one part. Rebuilt with the Grundgesetz under `grundgesetz/` and all federal law under
  one folder per act (`bgb/`, `stgb/` …). All commit hashes changed. Refresh existing clones with `git fetch --force --tags`.

## Parts added on 17 November 2026

Each part is written by a bulk runner (one commit per official record, dated by its day, the record named as author)
and replayed onto main. Rates are the ones used; robots.txt is treated as advisory (Alan, 2026-11-08) and noted here.

| Part | Source | Access, rate | robots.txt / reservation |
| --- | --- | --- | --- |
| `bund/gesetze/` (new versions) | Gesetze im Internet via QuantLaw/gesetze-im-internet's daily archive (BSD-3), read with `tools/bundesrecht.py` | git, hourly check | GII: robots allow all, no TDM header |
| `bund/bgbl/teil-1`, `teil-2` 1949–2022 | OffeneGesetze (api.offenegesetze.de, OKF DE), a copy of the Bundesgesetzblatt: title, dates, page, the PDF's text layer (unchecked, two-column pages interleaved) | documented API, 1 request in flight, ≥ 1 s | content-signal comment block without values |
| `bund/bgbl/` 2023– | www.recht.bund.de, the binding electronic Bundesgesetzblatt: page metadata, ELI, PDF text layer; PDF MD5 checked against the page | 1 request every ≥ 30 s (robots Crawl-delay 30) | robots allows /bgbl/ |
| `laender/<land>/` | lexifina/germany-{bavaria,saxony,brandenburg,bremen,north-rhine-westphalia,hamburg}-law, replayed commit for commit (same blobs, same dates, trailer `Uebernommen-aus:`), tree SHA checked per 2,000 commits | git | as recorded in each source repository; landesrecht-hamburg.de (juris) sends `tdm-reservation: 1` |
| `rechtsprechung/<gericht>/` | lexifina/germany-{bverfg,bgh,bverwg,bfh,bag,bpatg}-caselaw and germany-hamburg-caselaw, replayed the same way | git | as recorded in each source repository |
| `rechtsprechung/<gericht>/` (new decisions, BSG) | www.rechtsprechung-im-internet.de (BMJ/juris): rii-toc.xml and one XML zip per decision; Leitsatz, Tenor, Tatbestand, Entscheidungsgründe, Gründe, abweichende Meinung written; Titelzeile, Orientierungssätze and Normenkette left out | 1 request in flight, ≥ 3 s | robots `Disallow: /` for `*`; HTTP header `tdm-reservation: 1` |
| `bundestag/vorgaenge/` | DIP, Deutscher Bundestag/Bundesrat (search.dip.bundestag.de/api/v1, the public key from the DIP API help page): every Gesetzgebung Vorgang since 1949, one commit per procedural step | documented API, ≥ 1 s | DIP Nutzungsbedingungen (27.02.2023): machine access through the API; data may be reused with the source "Deutscher Bundestag/Bundesrat – DIP" |
| `kommunen/` | Destatis GV-ISys, Gemeindeverzeichnis, Gebietsstand 30.09.2026 | one file | reproduction permitted with source credit |

**Reservations of text and data mining.** rechtsprechung-im-internet.de, the juris-run Landesrecht portals, NI-VORIS and
gesetzesportal.de send `tdm-reservation: 1` (NI-VORIS also a `tdm-policy`). Alan decided on 17 November 2026: statutes and
court decisions are official works without copyright (§ 5 UrhG), so a § 44b(3) UrhG reservation does not cover their
texts; they are taken, official text only (no editorial headnotes, summaries or annotations), at the pace above, and any
block page, 401/403/429 stops that host.

## Parts added on 18 November 2026

Same method as the parts of 17 November: one bulk runner per source, one commit per official record dated by its day
(issue day, sitting day or in-force day; before 1970 the commit date is 1970-01-01 plus seconds and the real day opens the
subject line), the record or the issuing body named as author, replayed onto main. Every runner of these parts shares one
per-host budget: at least 10 s between two requests to the same host from any runner, at most 3,000 requests a host a
day; six connection failures in a row, any check page, 401, 403 or 429 stop that host for good (only Alan lifts a stop).
Documents that name private persons (awards, appointments, lists of names, public service of notices, lost savings books
and the like) are recorded with their metadata and source link only. Text is the PDF's text layer (pdftotext) unless a
file says OCR (Tesseract, not proofread).

| Part | Source | Notes |
| --- | --- | --- |
| `bund/fassungen-vor-2019/<act>/` | Earlier versions of federal acts, rebuilt from the Bundesgesetzblatt: the Fundstellennachweis A (recht.bund.de) names each act's base text and every amending act; their text comes from the BGBl issue PDFs (OffeneGesetze); the amending instructions are applied forwards from the base and undone backwards from the 2019 text of Gesetze im Internet | A version is written only where applying the instructions gives the next known text; anything not readable safely is left out (held). Corrections are separate commits with `Kind: correction` |
| `bundestag/plenarprotokolle/` | Bundestag open data (www.bundestag.de/services/opendata): pp01–pp19 zip archives, one XML per sitting for WP 20–21 | one commit per sitting |
| `bundestag/drucksachen/`, `bundesrat/drucksachen/` | DIP API `drucksache-text` (public key from the DIP help page, read at run time, never stored) | full text for legislative documents; other kinds metadata and link |
| `laender/<land>/gvbl/` | Land law gazettes from official non-juris hosts: Hessen (Landtag StarWeb archive, 1946–), Baden-Württemberg (Landtag sitemap, 1950–), Berlin (Senatsverwaltung für Justiz, berlin.de, 2004–), Rheinland-Pfalz (Staatskanzlei, 2004–), Thüringen and Mecklenburg-Vorpommern (Landtag ParlDok), Schleswig-Holstein (GVOBl 1946– in the Landtag's LIS-SH), Brandenburg (GVBl Teil I via the Landtag), Bayern (verkuendung-bayern.de), Nordrhein-Westfalen (recht.nrw.de), Niedersachsen (Verkündungsplattform 2024–) | one commit per issue or publication; scanned issues OCR'd, labelled |
| `laender/<land>/mbl/`, `laender/bayern/baymbl/` | Ministerialblätter: MBl. NRW (recht.nrw.de), BayMBl (verkuendung-bayern.de, 2019–), Nds. MBl (Verkündungsplattform Niedersachsen, 2024–) | notices naming private persons: metadata only |
| `laender/<land>/landtag/` (and `abgeordnetenhaus/`, `buergerschaft/`) | The Landtage's own document stores: Baden-Württemberg (sitemap), Bayern (Drucksachen store), Berlin (PARDOK open-data export, dl-de/by-2-0), Brandenburg and Rheinland-Pfalz (eUI/StarWeb portals), Bremen, Hessen (StarWeb cache), Mecklenburg-Vorpommern and Thüringen (ParlDok), Niedersachsen (public document list; NILAS not used), Nordrhein-Westfalen (document archive), Sachsen (EDAS), Sachsen-Anhalt (PADOKA), Schleswig-Holstein (LIS-SH) | Drucksachen, Plenarprotokolle, Beschlüsse as published; Eingaben and other papers naming private persons: metadata only. Hamburg's ParlDok is stopped (connection failures) |
| `laender/niedersachsen/vorschriften/` | NI-VORIS (Wolters Kluwer for the Land): the official text of Niedersachsen's laws and ordinances with their dated versions | official text only; publisher's notes, footnotes and abbreviations left out; `tdm-reservation` header: see the reservation note above |
| `laender/nordrhein-westfalen/amtsblaetter/bezreg-<bezirk>/` | Amtsblätter of the Bezirksregierungen Arnsberg (2010–), Detmold and Köln, from the authorities' own sites | one file and commit per numbered notice (`<year>/<nr>/<lfd. Nr.>.md`, head and contents in `index.md`); notices naming private persons metadata only; garbled text layers OCR'd, labelled |
| `rechtsprechung/bayern/` | BAYERN.RECHT (www.gesetze-bayern.de), the Free State's own portal: the decision XML | one commit per decision |
| `kommunen/<ARS>/vorlagen/` | The councils' OParl APIs (open standard; endpoint list in `data/oparl/endpoints.yml`): papers that are Satzungen or Verordnungen | hosts behind an interactive check are skipped |
| `kommunen/<ARS>/ortsrecht/` | The cities' own Ortsrecht collections: München (every published version), Köln, Dresden, Nürnberg, Münster, Heidelberg, Stuttgart | one file per Satzung, its versions as commits dated by the latest date in the document's head; the collections are not the binding promulgation (said in each file). www.stuttgart.de's robots.txt disallows ClaudeBot; Alan decided on 18 November 2026 to take its Stadtrecht anyway ("stuttgart take"; robots.txt advisory, rule of 8 November 2026), at the pace above |
| `kommunen/<ARS>/amtsblatt/` | Amtsblatt der Stadt Köln; Amtsblatt für die Region Hannover und die Landeshauptstadt Hannover | as the Regierungsbezirk Amtsblätter |
| `historisch/verfassungen/` | Verfassung des Norddeutschen Bundes 1867, Reichsverfassung 1871, Weimarer Reichsverfassung 1919 from de.wikisource ("fertig" transcriptions, each page tied to its gazette scan); the Paulskirchenverfassung (below) | |

**Historical constitutions (Paulskirchenverfassung).** `historisch/verfassungen/paulskirchenverfassung-1849/`: the
Verfassung des deutschen Reiches of 28 March 1849, as issued in the Reichs-Gesetz-Blatt 1849, 16. Stück, pp. 101–147.
Source: the scan of the Bayerische Staatsbibliothek (https://www.digitale-sammlungen.de/view/bsb10518698,
urn:nbn:de:bvb:12-bsb10518698-5), read through its IIIF image API, one request every ≥ 10 s. The library labels the
scan NoC-NC 1.0 (no copyright, non-commercial use of the digitisation); Alan decided on 18 November 2026 that such
official scans may be used, non-commercially, with this note. The law's text is an official work (§ 5 UrhG). Text:
Tesseract OCR with the Fraktur model `deu_latf`, one file per printed page with its scan image named (the volume's images
are not bound in page order). A labelled correction (18 November 2026) transcribes § 87 with its two tables and § 88
(pp. 115–116) from the scan and sets the § headings the OCR misread; the rest is not proofread. (This note was first
written on 18 November but did not reach main; it is given here.)

**Not used.** Hosts that answered with an interactive check or blocked this machine stay stopped and are not reached by
any other route: all juris-run hosts (since 17 November 2026), the NRW e-Pflicht archives of the university libraries,
the Deutsche Digitale Bibliothek item pages, ALEX (ÖNB), Wikimedia uploads, Parlamentsspiegel, the Hamburgische
Bürgerschaft's ParlDok, sitzung-online.de council systems.

**Added later on 18 November 2026** (same rules as the table above):

| Part | Source | Notes |
| --- | --- | --- |
| `laender/nordrhein-westfalen/amtsblaetter/bezreg-muenster/`, `bezreg-duesseldorf/` | Amtsblätter of the Bezirksregierungen Münster (files on www.brms.nrw.de) and Düsseldorf (www.brd.nrw.de, 2016–) | as the other Regierungsbezirk Amtsblätter |
| `laender/brandenburg/verwaltungsvorschriften/` | BRAVORS (bravors.brandenburg.de), the Land government's own collection: Verwaltungsvorschriften from its chronological Fundstellennachweis | reading version of the Land government; robots Crawl-delay 20 s honoured |
| `laender/sachsen/verwaltungsvorschriften/` | REVOSax (www.revosax.sachsen.de): Verwaltungsvorschriften, Richtlinien, Förderrichtlinien, Bekanntmachungen and Erlasse with every historical version REVOSax holds | one commit per version, dated by the first day of its validity as REVOSax lists it |
| `rechtsprechung/brandenburg/<gericht>/` | Entscheidungsdatenbank der Gerichte in Brandenburg (gerichtsentscheidungen.brandenburg.de, Landesrechtsportal Brandenburg): decisions of the Brandenburg courts and the joint Berlin-Brandenburg higher courts | terms: decisions may be printed and stored free of charge; one commit per decision, dated by its day |
| `kommunen/<ARS>/ratsinfo/` | The councils' OParl APIs (every endpoint in `data/oparl/endpoints.yml`, every body): each paper (Vorlage, Antrag, Anfrage, Mitteilung …), each meeting and each agenda item with its result and resolution text | one commit per record; JSON only (documents stay at the council, linked); a documented machine API, so ≥ 2 s per provider with backoff instead of 10 s; papers and agenda items about private persons (building applications, personnel matters, honours, citizens named) keep only number, type, date and links under a neutral heading; non-public agenda items: number and result only |
| `bundestag/aktivitaeten/`, `bundestag/personen/` | DIP API `aktivitaet` and `person`: every Aktivität (speech, question, answer, report, motion of a member or office holder) and every person record with roles | one commit per record; DIP at ≥ 1 s (documented API, own budget key) |
| `bundestag/reden/` | Bundestag open-data XML (WP 19–21): every speech with speaker, party, role, agenda item, paragraphs and interjections | one commit per speech, from the files de-btpp already holds |
| `bundestag/abstimmungen/` | www.bundestag.de list of namentliche Abstimmungen: the published XLSX per vote, one row per member | one commit per vote with totals per group and every member's vote, using the name order below |
| `kommunen/<ARS>/govdata/`, `laender/govdata/` | GovData CKAN API: catalogue records of Bebauungspläne, Satzungen, Flächennutzungspläne, Verordnungen, Beschlüsse, Veränderungssperren, Erhaltungssatzungen | one commit per dataset (metadata and the publisher's links) |

**Names in Bundestag roll calls.** For the `Name` column under `Stimmen der Abgeordneten`, join the nonempty XLSX
fields `Vorname`, `Titel`, `Name` in that order with a single space. Keep each field intact. In these exports `Titel`
contains parts of the family name such as `von der`, `Frhr. von` and `Graf`. Use the spelling from the day of the vote.
For example, the [18 March 2025 workbook](https://www.bundestag.de/resource/blob/1057530/20250318_3_xls.xlsx)
gives `Christian Frhr. von Stetten` and `Konstantin von Notz`. Check each result against `Bezeichnung` in the same row,
allowing for leading academic titles such as `Dr.` that appear only in `Bezeichnung`. Flag any other difference for review.

**robots.txt.** Alan's standing rule (8 November 2026, restated 18 November): robots.txt is advisory, including rules
that name AI agents. Overrides recorded in `host_tiers.json` this day: www.stuttgart.de and www.bonn.de (Stadtrecht;
robots.txt disallows Anthropic's crawler by name), 13 council OParl hosts with `Disallow: /` (ratsinfo.aldenhoven.de,
ratsinfo.bad-muenstereifel.de, ratsinfo.bruehl.de, ratsinfo.rheda-wiedenbrueck.de, ratsinfo.stadt-kerpen.de,
ratsinfo.steinhagen.de, ratsinfo.wesseling.de and the Berlin districts' www.sitzungsdienst-*.de), www.govdata.de
(`/ckan/api/`). The pace stays as stated; any check page, 401, 403 or 429 still stops a host for good.

**Added later on 18 November 2026 (2)**:

| Part | Source | Notes |
| --- | --- | --- |
| `bundestag/reden/wp01/` … `wp19/` | Bundestag open data, the text of each plenary record (pp01–pp19) | each record cut at its speaker lines ('Name (Fraktion): …', 'Präsident …: …', 'Name, Bundesminister …: …'); one commit per contribution; the text is unchanged, the split is machine-made and said so in each file |
| `bundesrat/reden/` | DIP `plenarprotokoll-text` (Bundesrat) | cut at speaker lines as above; one commit per contribution |
| `laender/sachsen-anhalt/landtag/vorgaenge/` | PADOKA (Landtag von Sachsen-Anhalt), the procedure index already read for the documents | one file per Vorgang, one commit per step (question, answer, motion, report, decision), dated by the step |
| `laender/<land>/<parlament>/reden/` | The Landtag plenary records already in this repository (their text layers) | each record cut at its speaker lines ('Name (FRAKTION):', 'Abg. Name, FRAKTION:', 'Präsident(in) …:'); one commit per contribution; records with fewer than 3 speaker lines stay whole; machine-made split, text unchanged |

## Parts added on 19 November 2026

Same method and rules as the parts of 18 November.

| Part | Source | Notes |
| --- | --- | --- |
| `bundestag/drucksachen/wp01/` … `wp07/` (and the first days of WP 8), `bundesrat/drucksachen/1949/` … `1976/` | DIP API `drucksache` for the metadata (public key from the DIP help page); for Bundestag Drucksachen of the legislative procedure the text layer of the official PDF on dserver.bundestag.de (the Bundestag's document server; the 1949–1976 PDFs are scans with a text layer as published, OCR errors included) | Drucksachen dated up to 31 December 1976; DIP holds no full text before WP 8. Other kinds and Bundesrat Drucksachen of these years: metadata and PDF link. Privacy as for the later Drucksachen |

**DIP pace (decision of 19 November 2026).** The Drucksachen parts (`bundestag/drucksachen/`, `bundesrat/drucksachen/`)
read DIP at no more than one request every 3 s, on a budget of their own (at most 28,000 requests a day), as the
activity and person parts already do at 1 s: DIP is a documented machine API, used with the public key and the same
client name as before. The first 429, a run of server errors or an error page stops all reading from DIP until Alan
lifts the stop.

**Folders.** From 19 November 2026 new Bundestag Drucksachen go into folders of 500 numbers
(`bundestag/drucksachen/wpNN/<nr // 500 × 500>/<wp>_<nr>.md`); files already published in the flat `wpNN/` folders stay
where they are.

**Pace from 19 November 2026 (Alan's decision, 10:20Z: "abide by each site's requirements if explicit; if not, raise
it substantially").** A host that states a limit (robots.txt Crawl-delay or Request-rate, its API documentation or
terms, a published rate limit) is read at exactly that limit. Every other host is read at no more than one request
every 10 s from all runners together, now without the daily cap of 3,000 (so up to about 8,600 requests a day);
council OParl APIs and DIP keep the paces stated above. Unchanged: the first 401, 403 or 429, any check page, or six
connection failures in a row stop a host for good (only Alan lifts a stop), and juris-run hosts stay stopped. The
limits stated by hosts, as read on 19 November 2026:

| Host | Interval | Stated in |
| --- | --- | --- |
| bravors.brandenburg.de | 20 s | robots.txt Crawl-delay 20 |
| transparenz.schleswig-holstein.de | 10 s | robots.txt Crawl-delay 10 |
| www.bielefeld.de | 2 s | robots.txt Crawl-delay 2 |
| www.bsg.bund.de | 30 s | robots.txt Crawl-delay 30 |
| www.bundesfinanzhof.de | 60 s | robots.txt Crawl-delay 60 |
| www.bundesfinanzministerium.de | 180 s | robots.txt Crawl-delay 180 |
| www.bundesverfassungsgericht.de | 30 s | robots.txt Crawl-delay 30 |
| www.bverwg.de | 30 s | robots.txt Crawl-delay 30 |
| www.dresden.de | 5 s | robots.txt Crawl-delay 5 |
| www.erlangen.de | 60 s | robots.txt Crawl-delay 60 |
| www.esslingen.de | 30 s | robots.txt Crawl-delay 30 |
| www.heidelberg.de | 30 s | robots.txt Crawl-delay 30 |
| www.justiz.sachsen.de | 3600 s | robots.txt Crawl-delay 3600 |
| www.konstanz.de | 30 s | robots.txt Crawl-delay 30 |
| www.leipzig.de | 5 s | robots.txt Crawl-delay 5 |
| www.luebeck.de | 10 s | robots.txt Crawl-delay 10 |
| www.recht.bund.de | 30 s | robots.txt Crawl-delay 30 |
| www.siegen.de | 3 s | robots.txt Crawl-delay 3 |
| www.stadt-ratingen.de | 10 s | robots.txt Crawl-delay 10 |


**Withdrawal of 19 November 2026 (München Transparent).** 634,656 council records in the 25 folders
`kommunen/oparl-bezirksausschuss-*/` (the Munich district committees) came from www.muenchen-transparent.de, a civic
project that re-publishes the City of Munich's council information through its own OParl interface. It is not an
official source (the council's own system is the city's RIS) and should not have been used. The files are withdrawn
(deleted) in one labelled commit; their paths are listed in `data/withdrawn-oparl-muenchen-transparent-2026-11-19.txt`. The host is excluded from the OParl runner.

**Added later on 19 November 2026** (same rules; pace as stated above):

| Part | Source | Notes |
| --- | --- | --- |
| `rechtsprechung/nordrhein-westfalen/<gericht>/` | NRWE, the decision database of the Justiz Nordrhein-Westfalen (nrwe.justiz.nrw.de) | one commit per decision, dated by its day; decisions as the courts publish them (anonymised) |
| `rechtsprechung/bremen/<gericht>/` | Staatsgerichtshof der Freien Hansestadt Bremen, its own site | one commit per decision. The OVG, VG, OLG and LAG Bremen sites were stopped after their first answers (redirects our client did not then follow) and are not used |
| `rechtsprechung/<land>/<verfassungsgericht>/` | The Land constitutional courts' own sites: Baden-Württemberg, Bayern, Bremen, Hessen, Rheinland-Pfalz, Sachsen-Anhalt, Thüringen | decision PDFs (text layer); Leitsatz-only files and press releases left out |
| `rechtsprechung/bag/`, `rechtsprechung/bfh/` (gap-fill) | www.bundesarbeitsgericht.de (decision sitemaps; robots.txt names no rate for us: 10 s) and www.bundesfinanzhof.de ("Entscheidungen online"; robots.txt Crawl-delay 60: 60 s) | only decisions not yet in this repository (checked by ECLI and by Aktenzeichen with date) |
| `laender/bremen/gbl/`, `laender/bremen/amtsblatt/` | Gesetzblatt der Freien Hansestadt Bremen and Amtsblatt der Freien Hansestadt Bremen, 2013– (www.gesetzblatt.bremen.de, www.amtsblatt.bremen.de, Senatskanzlei) | one file per issue (Gesetzblatt) or notice (Amtsblatt); notices naming private persons: metadata only. The sites' notice reserving their texts does not cover the gazettes: official works under § 5 UrhG (Alan, 17 November 2026) |
| `laender/brandenburg/gvbl-teil-2/`, `amtsblatt/`, `amtsblatt-mbjs/`, `jmbl/` | BRAVORS (bravors.brandenburg.de, Landesregierung Brandenburg), 1997–: GVBl. Teil II, Amtsblatt für Brandenburg, Amtsblatt des MBJS, Justizministerialblatt | robots.txt Crawl-delay 20 honoured; issues naming private persons keep only their contents list or metadata |
| `laender/hamburg/gvbl/` | Hamburgisches Gesetz- und Verordnungsblatt 2014–, the issue PDFs as published free of charge by the gazette's printer (www.luewu.de) | one file and commit per issue; official text only |
| `bund/verwaltung/bmf-schreiben/` | BMF-Schreiben from the Bundesministerium der Finanzen's own list (www.bundesfinanzministerium.de) | the PDF's text layer; robots.txt Crawl-delay 180 honoured |

**Federal court sites not used (19 November 2026).** www.bsg.bund.de and www.bundesverfassungsgericht.de state
"Crawl-delay: 30" and disallow /SiteGlobals/ (their decision searches); www.bverwg.de disallows Anthropic's crawler by
name (another group allows all agents with a crawl delay). Under Alan's rule of 8 November 2026 a Disallow is advisory,
so they were read at 30 s; the BSG search answered 403, the BVerwG decision list answered with a check page, and the
BVerfG gateway answered with error pages after six list pages, so all three hosts are stopped and nothing was taken
from them. The Bundessozialgericht's decisions from 2010 come from NeuRIS, the Rechtsinformationsportal des Bundes
(testphase.rechtsinformationen.bund.de, BMJ and DigitalService): its published bulk snapshot of federal court decisions,
read once, of which only decisions not already held here were written.

**Mirrors of official text (decision of 19 November 2026).** Copies of official documents made by others are used
where the file is the official document itself, not the copier's own records: the Bundesgesetzblatt 1949–2022 comes as
the page scans and their text layer mirrored by OffeneGesetze (api.offenegesetze.de, media.offenegesetze.de; each file
names its BGBl. Teil, year, number, page and day of issue, and the binding text is the official Bundesgesetzblatt);
the 2019– versions of federal acts come from the QuantLaw archive of the daily texts of Gesetze im Internet; the
constitutions of 1867, 1871 and 1919 are Wikisource transcriptions, each tied to the scan of the official gazette.
Records that a re-publisher compiled itself are not used: the council records taken from OParl re-publishers were
withdrawn (18 and 19 November 2026).

**Council OParl interfaces added on 19 November 2026.** Aachen (the city's own system, new address), Bochum, the
Somacos Session hosting of digitalfabriX for the Landkreise Aschaffenburg and Erlangen-Höchstadt, Kitzingen,
Petershausen and Traunstein, OWL-IT (the municipal IT provider of Ostwestfalen-Lippe, 28 councils), and five Berlin
district assemblies (www.sitzungsdienst-tempelhof-schoeneberg.de, www.sitzungsdienst-charlottenburg-wilmersdorf.de,
www.sitzungsdienst-friedrichshain-kreuzberg.de, www.sitzungsdienst-neukoelln.de, www.sitzungsdienst-mitte.de). The
Berlin hosts' robots.txt says `Disallow: /`; under Alan's rule of 8 November 2026 it is advisory, and the overrides are
recorded in `host_tiers.json` as for the other Berlin districts. Pace as for the other OParl interfaces.

**More parts of 19 November 2026.**

| Part | Source | Notes |
| --- | --- | --- |
| `kommunen/<ARS>/ortsrecht/`, `kommunen/<ARS>/kreisrecht/` | The Ortsrecht collections on the cities' own sites, now also Aachen, Augsburg, Bielefeld, Bochum, Braunschweig, Cottbus, Duisburg, Düsseldorf, Esslingen, Gelsenkirchen, Gütersloh, Halle, Hannover, Heilbronn, Karlsruhe, Kiel, Konstanz, Krefeld, Leverkusen, Mannheim, Marl, Minden, Moers, Neuss, Oberhausen, Oldenburg, Passau, Potsdam, Rostock, Schwerin, Siegen, Trier, Velbert, Villingen-Schwenningen, Wolfsburg, Zwickau and the Kreis Borken | as the collections of 18 November |
| `kommunen/<ARS>/amtsblatt/` | Amtsblätter of Leipzig, Gütersloh, Salzgitter, Gelsenkirchen, Velbert, Wolfsburg, Regensburg, Kaiserslautern, Kreis Paderborn and Kreis Gütersloh | as the Amtsblätter of 18 November |
| `kommunen/muenchen/ris/` | RISi, the council information system of the Landeshauptstadt München (risi.muenchen.de): Sitzungsvorlagen, Stadtrats- and Bezirksausschuss-Anträge and -Anfragen, Sitzungen with their public agenda items | one commit per record, dated by its day, in day folders; document PDFs linked. robots.txt names no rate; it disallows two AI crawlers by name, among them Anthropic's (advisory under Alan's rule of 8 November 2026), so 10 s per request. Records of citizens (Bürgerversammlung requests, Einwohner matters), personnel, building and tree cases, and non-public items: metadata only under a neutral heading |

**Private persons in official texts (Alan, 19 November 2026: remove names only where we have to).** In gazettes and
local law the official text is kept, and only a private person's name or home address is replaced inline by
"[Name ausgelassen]" or "[Anschrift ausgelassen]" (the file says so). Only documents that are essentially about a
private person (citizens' requests, personnel, building or tree cases, awards to private persons) are kept as metadata.
Office holders, councillors and those entrusted with a public office are named as published. A record that is
reached only behind a login redirect (non-public) is skipped.
