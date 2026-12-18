# BHD Football — Ifá Oracle: declaration of the rules in force
*English translation by the author (Mário Luís Borges Feijoca) of the Portuguese original `REGRAS_oraculo_ifa_declaracao.md`, SHA-256 `16e0049461343f98b5c1be52791f29d3dcd91645a280aa7f71f05aa8bf8ad590`. The sealed original is the Portuguese file. Dates are written as YYYY-MM-DD.*

Declaration made on 2026-11-24 (around 04:20 UTC) and sealed with OpenTimestamps on that day.

**Scope of this declaration.** The rules below were fixed and applied from 2026-10-28 (Ifá), 2026-10-29 (draw) and 2026-10-30 ("Both teams to score"), but are only now sealed externally. The seal proves that, from 2026-11-24, the rules have not changed. It does not prove that they were already these before that date: for that period, the evidence is the time of each entry recorded in the database, which is also sealed in the CSV file exported on the same day.

**State at the time of the declaration:** 633 consultations; 301 eligible games out of 1600; main balance of 132 hits out of 301 (43.9%), when the odds predicted 38.7%.

## 1. Games
- **Source:** football-data.co.uk. `fixtures.csv` is used to enter games; the `mmz4281/<season>/<league>.csv` files give the results and the closing odds.
- **22 leagues:** E0, E1, E2, E3, EC, SC0, SC1, SC2, SC3, D1, D2, I1, I2, SP1, SP2, F1, F2, N1, B1, P1, T1 and G1.
- **Entry:** the robot runs every hour and enters each game of `fixtures.csv` that has not started yet (start later than now + 1 minute). Each game is entered only once.

## 2. Ifá consultation (per team)
- **Odù:** an opele with 8 marks, each one with `random_int(0,1)`. The first 4 give the right leg and the next 4 the left leg, among the 16 meji, in order of seniority: Ogbe, Oyeku, Iwori, Odi, Irosun, Owonrin, Obara, Okanran, Ogunda, Osa, Ika, Oturupon, Otura, Irete, Ose and Ofun.
- **Ibò:** a second opele chooses the hand (right if the right leg is older than or equal to the left; otherwise, left). The cowrie is placed in a hand at random, with `random_int`. If the chosen hand holds the cowrie, the verdict is **ire**; otherwise it is **osogbo**.

## 3. Main rule (registered on 2026-10-28)
- **Different verdicts:** bet on the win of the team with ire.
- **Equal verdicts:** no bet on a win.
- **Judge:** the implied probability of the closing odds (AvgC, or PSC if missing), normalised without margin, with the home/draw/away trio from the same source.
- **Eligible:** a game with a vote, a result (FTR) and a complete trio of closing odds.
- **Excluded:** games without closing odds, and games without a result 10 days after the start.
- **Sample:** the first 1600 eligible games in order of play. They include the 19 entries of the v1/v2 pilot trials of 2026-10-27, by decision of Mário.
- **Test:** one-sided at 5%, with exact p (Poisson-binomial). Before 1600 games it is tracking only.
- **Paired control:** in the same games with a vote, a side drawn with `random_int`.
- **Also reported:** the balance against the odds at the time of the consultation (Avg, PS or B365), the ROI at closing odds and the CLV (consultation odd / closing odd − 1, only within the same source family: Avg with AvgC, PS with PSC).
- **Recount (Mário's rule, 2026-10-30):** for an error with proof (the data was already recorded before the game and the error was ours, in the rule or in the code), earlier games are recounted, in favour or against. Without proof, it only counts from the change onward.

## 4. Draw (registered on 2026-10-29 at 19:07 UTC)
- **Rule:** equal verdicts (ire–ire or osogbo–osogbo) → draw.
- **Judge:** the closing odd of the draw, normalised.
- **Sample:** those games, starting after 2026-10-29 19:07:00 UTC and within the window of the first 1600 eligible games.

## 5. Both teams to score: No (registered on 2026-10-30 at 17:55 UTC)
- **Rule:** osogbo–osogbo → both teams to score: No. It is a hit if at least one team ends on zero. Results come from football-data.
- **Phase 1** (2026-10-30 to 2026-11-13, closed): pre-match odds from Sportmonks.
- **Phase 2** (since 2026-11-22 at 18:03 UTC): 22bet odds through OddsPapi (market 104), collected once a day up to 36 hours before the game. They are not closing odds.
- **Internal judge:** the same percentage in the remaining games entered.

## 6. Secondary rules of 2026-11-24
Tarot, I Ching and convergence: see registration 3, SHA-256 `56d3a564d3f966a3fccc37058214ef34cc97cf9cbfc97c411afb8a37f4a4c342`, sealed with OpenTimestamps.

## 7. Code
- **Snippet:** "BHD Futebol — Oráculo v10".
- **SHA-256 of the delivered file,** with the OddsPapi key line left blank (`COLOCA_AQUI_A_CHAVE`): `262a69138e26d821450aa31952abd8f3d08cee381d348a725180d25171b88c85`.

## 8. Confirmation at 1600 games
If the Ifá passes the criterion at 1600 games, a second confirmation trial is opened:
- with the same rules, sealed before it starts;
- only with new games;
- with a number of games fixed beforehand;
- with the ROI at real odds and the CLV reported.

Only with both trials is a conclusion drawn.
