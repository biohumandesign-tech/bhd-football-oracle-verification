# BHD Football Oracle: open verification kit

[![verify](https://github.com/biohumandesign-tech/bhd-football-oracle-verification/actions/workflows/verify.yml/badge.svg)](https://github.com/biohumandesign-tech/bhd-football-oracle-verification/actions/workflows/verify.yml)

Open materials and verification scripts for the **BHD Football Oracle**, a pre-registered experiment that tests whether an Ifá oracle can beat the closing odds of the betting market in football. The experiment is run by the Bio Human Design project, an independent, self-funded, non-commercial research project.

Anyone can check three things with this repository, without trusting the author:

1. **The files were not changed.** The registered files match their SHA-256 hashes, and each OpenTimestamps (`.ots`) proof refers to exactly that file.
2. **Each consultation was recorded before kick-off.** The recorded time of every entry is compared with the start time of the game.
3. **The reported figures follow from the data and the published rules.** The evaluation script recomputes hits, the expected hits implied by the closing odds, the exact one-sided p-value and the paired random control.

## What is here

| Path | Content |
|---|---|
| `docs/REGRAS_oraculo_ifa_declaracao_EN.md` | Declaration of the Ifá rules (English translation by the author; the sealed original is the Portuguese file, deposited on Zenodo) |
| `docs/REGRAS_tarot_iching_convergencia_reg3_EN.md` | Secondary rules: Tarot, I Ching and convergence (registration 3) |
| `data/bhd_fut_oraculo_2026-11-24.csv` | Export of the 633 consultations recorded up to 2026-11-24, sealed with OpenTimestamps |
| `SHA256SUMS.txt` | SHA-256 of the files above |
| `scripts/` | Verification and evaluation scripts (Python 3, standard library only) |

## Run it

```bash
python3 scripts/verify_hashes.py          # SHA-256 of every registered file
python3 scripts/verify_ots_digest.py      # digest inside each .ots equals the file it stamps
python3 scripts/validate_csv.py           # columns, duplicate keys, dates
python3 scripts/check_prediction_time.py  # every entry recorded before kick-off
python3 scripts/evaluate.py               # hits, expected hits, exact p, paired control
```

The CSV in this repository is the sealed export of **2026-11-24**. On it the evaluation gives 301 eligible games and 132 hits (43.9%), where the closing odds implied 38.7%, which matches the state written in the declaration of that day. It is an earlier snapshot: on 2026-12-17 the first series stood at **634 of the 1,600 eligible games** (live figures in the article linked below), and newer exports will be added here as they are sealed. Before the fixed target of **1,600 eligible games** all these figures are tracking only. No conclusion is drawn before then, and a second confirmation trial is planned if the criterion is met.

The scripts accept another CSV with the same columns: `python3 scripts/evaluate.py path/to/export.csv`.

## About the Bitcoin attestation

`verify_ots_digest.py` shows which file each timestamp refers to. The Bitcoin attestation itself is checked by dropping the file and its `.ots` on <https://opentimestamps.org>, or with the `ots verify` command-line client.

## What this repository does not contain

The consultations are random draws made under the published rules, and each draw is recorded in the CSV. The software that runs the experiment on the author's website is not part of this repository. Everything needed to check the reported results is.

## Live results and records

- Results as they stand: <https://biohumandesign.com/en/oracle-beat-the-betting-market/#results>
- Zenodo (all versions): <https://doi.org/10.5281/zenodo.25161263>, version 2: <https://doi.org/10.5281/zenodo.25168277>
- OSF pre-registration: <https://osf.io/rj3kf/>
- Author: Mário Luís Borges Feijoca, ORCID <https://orcid.org/0009-0007-8234-0488>
- Project: <https://biohumandesign.com>

## Collaboration

The author is available to collaborate and to open further tests of the method that members of the research community may propose. Contact through <https://biohumandesign.com>.

## AI assistance

Parts of this repository were produced with AI assistance, under directives given by the author and with human review.

## Licence

Scripts: MIT (`LICENSE`). Data and documents: CC BY 4.0 (`LICENSE-DATA.md`). To cite, see `CITATION.cff`.
