# BHD Football — Oracle: Tarot, I Ching and convergence of the three oracles (registration 3)
*English translation by the author (Mário Luís Borges Feijoca) of the Portuguese original `REGRAS_tarot_iching_convergencia_reg3.md`, SHA-256 `56d3a564d3f966a3fccc37058214ef34cc97cf9cbfc97c411afb8a37f4a4c342`. The sealed original is the Portuguese file. Dates are written as YYYY-MM-DD.*

Rules fixed on 2026-11-24, before any Tarot or I Ching entry or calibration. By decision of Mário, they were written and fixed by Claude without his seeing them beforehand, so as not to contaminate them. They are not changed after the SHA-256 is recorded.

**This registration replaces and annuls the previous registrations:**
- **registration 1** — SHA-256 `b96f57b0eaf77ab97c6034df9e0f4a45a461dacbb953d508ac8e9001ace36d92` (2026-11-24, 03:34 UTC), annulled in order to put "Both teams to score" into a single document;
- **registration 2** — SHA-256 `e953f7b4c442dc15a3876a7d95ec110ed64ef53df159f0e61d8abb1b3f99e6aa` (2026-11-24, 03:37 UTC), annulled because of an error in the table: the hexagram 大有 appeared with the lines 010111 (those of 需), instead of 101111. The error came from the source file and did not change any verdict (both are auspicious).

Both were sealed with OpenTimestamps. Between the three registrations no Tarot or I Ching entry, no calibration and no comparison was made. In this registration, the 64 rows of the table were checked one by one against the composition of the trigrams (upper and lower) in King Wen order.

## 1. What does not change
- **Ifá:** opele and ibò, with the main rule (different verdicts → win for the ire side), the draw (equal verdicts → draw), the control, the 1600 games and the criterion. All as registered on 2026-10-28 and 2026-10-29. It remains the main test.
- **Both teams to score:** the same, as registered on 2026-10-30.

## 2. New draws, at the same moment as each game's Ifá consultation
Before kick-off, for each team in the game:
- **Tarot:** one card drawn at random from a deck of 78, with `random_int`, and an orientation also with `random_int`: upright or reversed (50% each). The card is recorded; only the orientation enters the rule.
  - **Team verdict:** upright = yes; reversed = no.
- **I Ching:** one hexagram by the three-coin method, with 6 lines and `random_int` (values 6, 7, 8 and 9, with the probabilities of the method). The moving lines are recorded; only the primary hexagram enters the rule. Each of the 64 hexagrams comes out with the same probability.
  - **Team verdict:** auspicious = yes; inauspicious = no, according to the table in section 7.

## 3. Game verdict (the same for the three oracles)
| Home | Away | Game verdict |
|---|---|---|
| yes | no | home win |
| no | yes | away win |
| yes | yes | draw |
| no | no | draw |

## 4. Rules to be tested (secondary)
- **S1 — Tarot, win:** different verdicts → win for the team with the upright card.
- **S2 — I Ching, win:** different verdicts → win for the team with the auspicious hexagram.
- **S4 — Tarot, both teams to score: No:** both cards reversed → both teams to score: No. Hit = at least one team on zero. Judge = the same as the Ifá rule registered on 2026-10-30: the 22bet odds through OddsPapi ("No" without margin), when they exist, and the internal judge (the same percentage in the remaining games entered).
- **S3 — Convergence of the three oracles:** in each game, each oracle (Ifá, Tarot and I Ching) gives home, away or draw.
  - If at least two coincide, the bet is that result. When all three coincide, the game is marked "unanimous", for description only.
  - If all three differ, there is no bet.
  - If the bet is a draw, the judge is the closing odd of the draw.
- **Descriptive only, outside the criterion:**
  - the Tarot draw and the I Ching draw (equal verdicts);
  - the "unanimous" part of S3;
  - the I Ching in "Both teams to score" (the two inauspicious hexagrams → No). It happens in about 5% of games, so it would never reach a useful sample.

## 5. Judge, sample and criterion
- **Judge:** the implied probability of the closing odd of the bet result (AvgC, or PSC if missing), normalised without margin, as for the Ifá. The p is exact (Poisson-binomial) and one-sided.
- **Control:** in each game with an S1, S2 or S3 bet, a result drawn with `random_int`, with the same structure (win for a randomly drawn side, or draw when the bet is a draw).
- **S4 sample:** the same counting rule as the Ifá "Both teams to score", counted from the same first game.
- **Sample of each rule:** the first 1600 eligible games in order of play, counted from the first game whose start is later than the recording of the SHA-256 of these rules and which has all three draws made before kick-off.
- **Signal criterion:** with four secondary rules at the same time (S1, S2, S3 and S4), each one only counts as a signal with p < 0.0125 (0.05 / 4) at the end of its sample. Before that it is tracking only.
- **Ifá against the others:** the direct comparison uses only the common games. The Ifá conclusion remains only that of its own criterion.

## 6. Retrospective calibration (does not count)
- A single Tarot draw and a single I Ching draw for each game of the v3 trial that already has a result at the time of installation, with the same rules (including S4).
- It is recorded in its own table before any comparison. It is never redone.
- It appears in the panel in a section "Calibration — does not count". It serves only to give an idea. The draws were made after the games, so they do not test the oracles.

## 7. I Ching table (64 hexagrams)
- **Source of the text:** the judgement (卦辭) of each hexagram, as it comes in the PyPI package `iching` 3.8.2 (`package_data.dat`, simplified Chinese).
- **Rule, mechanical and without interpretation:** **inauspicious** if the judgement contains at least one of these marks: 凶 (inauspicious), 悔 (regret), 吝 (humiliation), 厉 (danger), 不利 (not favourable), 无攸利 (nothing is favourable) or 勿用 (do not act). **Auspicious** in all other cases.
- **Result:** 14 inauspicious and 50 auspicious. The probability of different verdicts in a game is 34%.

| Lines (top→bottom, 1 = yang) | Hexagram | Judgement (卦辭) | Verdict | Mark |
|---|---|---|---|---|
| 000000 | 坤 | 坤。元，亨，利牝马之贞。君子有攸往，先迷后得主。利西南得朋，东北丧朋。安贞，吉。 | auspicious | — |
| 000001 | 复 | 复。亨。出入无疾，朋来无咎。反复其道，七日来复，利有攸往。 | auspicious | — |
| 000010 | 师 | 师。贞，丈人吉，无咎。 | auspicious | — |
| 000011 | 临 | 临。元，亨，利，贞。至于八月有凶。 | inauspicious | 凶 |
| 000100 | 谦 | 谦。亨，君子有终。 | auspicious | — |
| 000101 | 明夷 | 明夷。利艰贞。 | auspicious | — |
| 000110 | 升 | 升。元亨。用见大人，勿恤，南征吉。 | auspicious | — |
| 000111 | 泰 | 泰。小往大来，吉亨。 | auspicious | — |
| 001000 | 豫 | 豫。利建侯行师。 | auspicious | — |
| 001001 | 震 | 震。亨。震来虩虩，笑言哑哑。震惊百里，不丧匕鬯。 | auspicious | — |
| 001010 | 解 | 解。利西南。无所往，其来复吉。有攸往，夙吉。 | auspicious | — |
| 001011 | 归妹 | 归妹。征凶，无攸利。 | inauspicious | 凶 无攸利 |
| 001100 | 小过 | 小过。亨，利贞。可小事，不可大事。飞鸟遗之音。不宜上，宜下，大吉。 | auspicious | — |
| 001101 | 丰 | 丰。亨。王假之，勿忧，宜日中。 | auspicious | — |
| 001110 | 恒 | 恒。亨，无咎，利贞。利有攸往。 | auspicious | — |
| 001111 | 大壮 | 大壮。利贞。 | auspicious | — |
| 010000 | 比 | 比。吉。原筮，元永贞，无咎。不宁方来，后夫凶。 | inauspicious | 凶 |
| 010001 | 屯 | 屯。元，亨，利，贞。勿用，有攸往，利建侯。 | inauspicious | 勿用 |
| 010010 | 坎 | 坎。习坎，有孚，维心亨，行有尚。 | auspicious | — |
| 010011 | 节 | 节。亨，苦节不可贞。 | auspicious | — |
| 010100 | 蹇 | 蹇。利西南，不利东北。利见大人，贞吉。 | inauspicious | 不利 |
| 010101 | 既济 | 既济。亨，小利贞，初吉终乱。 | auspicious | — |
| 010110 | 井 | 井。改邑不改井，无丧无得。往来井井。汔至，亦未繘井，羸其瓶，凶。 | inauspicious | 凶 |
| 010111 | 需 | 需。有孚，光亨，贞吉。利涉大川。 | auspicious | — |
| 011000 | 萃 | 萃。亨，王假有庙。利见大人，亨，利贞。用大牲吉。利有攸往。 | auspicious | — |
| 011001 | 随 | 随。元亨，利贞，无咎。 | auspicious | — |
| 011010 | 困 | 困。亨，贞，大人吉，无咎。有言不信。 | auspicious | — |
| 011011 | 兑 | 兑。亨，利，贞。 | auspicious | — |
| 011100 | 咸 | 咸。亨，利贞。取女吉。 | auspicious | — |
| 011101 | 革 | 革。己日乃孚。元亨利贞。悔亡。 | inauspicious | 悔 |
| 011110 | 大过 | 大过。栋桡。利有攸往，亨。 | auspicious | — |
| 011111 | 夬 | 夬。扬于王庭，孚号，有厉。告自邑，不利即戎，利有攸往。 | inauspicious | 厉 不利 |
| 100000 | 剥 | 剥。不利有攸往。 | inauspicious | 不利 |
| 100001 | 颐 | 颐。贞吉。观颐，自求口实。 | auspicious | — |
| 100010 | 蒙 | 蒙。亨。匪我求童蒙，童蒙求我。初筮告，再三渎，渎则不告。利贞。 | auspicious | — |
| 100011 | 损 | 损。有孚，元吉，无咎，可贞。利有攸往。曷之用？二簋可用享。 | auspicious | — |
| 100100 | 艮 | 艮。艮其背，不获其身。行其庭，不见其人。无咎。 | auspicious | — |
| 100101 | 贲 | 贲。亨。小利有攸往。 | auspicious | — |
| 100110 | 蛊 | 蛊。元亨，利涉大川。先甲三日，后甲三日。 | auspicious | — |
| 100111 | 大畜 | 大畜。利贞，不家食，吉。利涉大川。 | auspicious | — |
| 101000 | 晋 | 晋。康侯用锡马蕃庶，昼日三接。 | auspicious | — |
| 101001 | 噬嗑 | 噬嗑。亨。利用狱。 | auspicious | — |
| 101010 | 未济 | 未济。亨，小狐汔济，濡其尾，无攸利。 | inauspicious | 无攸利 |
| 101011 | 睽 | 睽。小事吉。 | auspicious | — |
| 101100 | 旅 | 旅。小亨，旅贞吉。 | auspicious | — |
| 101101 | 离 | 离。利贞，亨。畜牝牛，吉。 | auspicious | — |
| 101110 | 鼎 | 鼎。元吉，亨。 | auspicious | — |
| 101111 | 大有 | 大有。元亨。 | auspicious | — |
| 110000 | 观 | 观。盥而不荐，有孚顒若。 | auspicious | — |
| 110001 | 益 | 益。利有攸往，利涉大川。 | auspicious | — |
| 110010 | 涣 | 涣。亨，王假有庙。利涉大川，利贞。 | auspicious | — |
| 110011 | 中孚 | 中孚。豚鱼，吉。利涉大川，利贞。 | auspicious | — |
| 110100 | 渐 | 渐。女归吉，利贞。 | auspicious | — |
| 110101 | 家人 | 家人。利女贞。 | auspicious | — |
| 110110 | 巽 | 巽。小亨。利有攸往，利见大人。 | auspicious | — |
| 110111 | 小畜 | 小畜。亨。密云不雨，自我西郊。 | auspicious | — |
| 111000 | 否 | 否。否之匪人。不利君子贞。大往小来。 | inauspicious | 不利 |
| 111001 | 无妄 | 无妄。元，亨，利，贞。其匪正有眚，不利有攸往。 | inauspicious | 不利 |
| 111010 | 讼 | 讼。有孚，窒惕，中吉，终凶。利见大人，不利涉大川。 | inauspicious | 凶 不利 |
| 111011 | 履 | 履。履虎尾，不咥人，亨。 | auspicious | — |
| 111100 | 遁 | 遁。亨。小利贞。 | auspicious | — |
| 111101 | 同人 | 同人。同人于野，亨。利涉大川，利君子贞。 | auspicious | — |
| 111110 | 姤 | 姤。女壮，勿用取女。 | inauspicious | 勿用 |
| 111111 | 乾 | 乾。元，亨，利，贞。 | auspicious | — |
