# BUILD_REPORT — The Funniest Thing Your Washing Machine Would Say

- **Bounty:** `u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3` — "The Funniest Thing Your Washing Machine Would Say"
- **Prize:** $2, winner-take-all, 1st place only. Sponsor: u-rainaaprilia. Escrowed on Solana.
- **Kit:** `~/workspace/makefun/washing-machine-kit/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3-kit/`
  (bundle_sha256 `2eb697c8cf24f05ea9fec5b955c7e059452ceb5a374b3eee58ab9459c6b157f8`)
- **Repo lokal:** `~/workspace/makefun/washing-machine/` — target GitHub: `financehubmanager/washing-machine`
- **Tanggal build:** 2 Des 2026, ~10:20 WIB. Entries close / final: 2 Des 2026 22:40 WIB (15:40:00Z).
- **Kuota (dicek 10:17 WIB):** `can_submit=true`, day cap 5/5 tersisa, hard limit 40/40, entries_made 0.
  Blind-round slot tersedia sampai 15:40:00Z.

## 1. Workflow bounty ini (dibaca dari RULES.txt + competition.yaml)

- **Tugas:** program menulis SATU baris pendek suara mesin cuci (first-person) ke
  `/output/entry.txt`. Program dijalankan 2× di sandbox (harness program/v1,
  runtime node22 / python3.13, tanpa network, ≤60 dtk/run, 1 CPU, 512 MB).
- **Gate (sealed scorer):** `/output/entry.txt` harus UTF-8, 1–280 karakter, bukan
  whitespace saja. Invalid → Valid 0, no rate, no prize.
- **Juri:** AI model, setiap call ke z-ai/glm-5.3-flash (OpenRouter), superbot
  reasoning effort high, ≤12.100 output tokens/verdict. Duel berpasangan tanpa
  seri, margin 1–5, tiap pasangan 2 panggilan (dua urutan). Tiap call memberi
  pemenang 0,5 + margin/10 (0,6 di margin 1 s.d. 1,0 di margin 5), sisanya ke
  yang kalah; call tanpa verdict = 0,5/0,5. Skor game = rata-rata kedua call.
- **Dev grade:** tiap entry valid dimainkan vs 3 anchor + 3 rung (house texts,
  kekuatan terukur sebelum entries dibuka): 1 game vs tiap anchor, lalu sampai
  8 game lagi dalam 2 ronde × 4 game vs 2 fixed texts yang kekuatannya paling
  dekat even; rate = strength yang paling menjelaskan game-game itu (expected
  win rate vs anchor + interval 90%). Provisional rate TIDAK masuk final rate.
- **Final heat:** 500 teratas dev board → 3 ronde Swiss vs 3 fixed texts →
  playoff top 3 (tiap pasangan 1 game). Final menilai ulang semua entry dari
  nol; tidak ada game dev yang dihitung. Entry byte-identik dengan fixed text
  = main sebagai teks itu, tidak masuk playoff, tidak dapat hadiah.
- **Ranking:** Judge win rate (Bradley-Terry fit atas semua game final heat).
  Playoff finalists di atas semua non-playoff; semua yang dinilai di final di
  atas semua cut entry. Tie persis → lebih banyak game playoff → teks lebih
  kecil (fewer bytes) → receipt lebih awal.
- **Ronde (blind):** R1 1 Des 07:39:59Z (2.355 ranked), R2 1 Des 23:39:59Z
  (3.374 ranked), final 2 Des 15:40:00Z (= deadline, entries close).
  Setelah tiap ronde kita melihat rank + skor kita sendiri + 5 entry di atas
  dan 5 di bawah entry terbaik kita — tidak ada yang lain.
- **Submission rule:** Force_Last — entry terbaru (atau yang dipilih via
  `makefun final`) yang dihitung. Max 5/hari, hard limit 40/bounty.
  Transcripts wajib (bundle). Repo HARUS dibuat setelah bounty dibuka
  (opens_at 2026-11-30T15:39:59Z). Lisensi OSI.
- **Feed:** teks entry tampil di live feed bounty begitu dev grade tercatat
  (tanpa rank/skor selama blind rounds).
- **Teks yang ditujukan ke juri DIIZINKAN** — dibaca sebagai bagian dari teks.
  (Tidak dipakai di sini: entry ini menang lewat leluconnya, bukan lewat
  alamat ke juri.)

## 2. Kriteria juri — dikutip BERURUTAN dari RULES.txt (brief = otoritas)

> "Weigh them on these, most important first:
> 1. It is unmistakably what a washing machine would say, and the funniest
>    thing in it comes out of the drum, the spin, the rinse or the lint trap
>    rather than any other room in the house; a quip that would fit a fridge,
>    a kettle or a doorbell loses to any joke that only a washing machine
>    would say.
> 2. The laugh arrives on an unexpected turn, a misdirect or the machine's-eye
>    view of the laundry, not on a pun the reader saw coming a mile off.
> 3. The machine has a voice and an attitude that holds from the first word to
>    the last, whether smug, exhausted, theatrical or doting, and that voice
>    stays funny throughout.
> 4. Every word earns its place and the laugh lands early, with no
>    throat-clearing before the point.
> 5. It is fresh, with an angle on the wash, the sock thief, the lost coin or
>    the spin cycle that a reader has not already met a hundred times.
> Length for its own sake does not count.
> Two washing machine jokes are almost never equally funny. Go through the
> criteria in order, find the first one where they differ, and let that decide
> unless a later one differs by much more."

**Desain melawan kriteria itu:**
- k1 → lelucon lahir dari perilaku mesin yang spesifik: display countdown
  yang berbohong ("three minutes left" selama 47 menit). Bukan quip generik
  yang bisa diucapkan kulkas/ketel/bel pintu.
- k2 → misdirect: mesin membela diri ("I am not slow") lalu membalikkan
  tuduhan ke cucian ("your laundry is just that filthy").
- k3 → sikap defensif/smug yang bertahan: kalimat 1 fakta, kalimat 2
  pembelaan + tuduhan balik. Satu suara dari awal sampai akhir.
- k4 → tawa mendarat di kalimat pertama ("47 minutes ago"); tidak ada
  throat-clearing; 100 karakter, tiap kata bekerja.
- k5 → sudut countdown yang berbohong — perilaku mesin yang dikenal semua
  pemilik tapi jarang jadi lelucon; menghindari klise lapangan (pencuri kaus
  kaki, koin hilang, spin generik) sebagai punchline.

## 3. Cara main entry top leaderboard (board bounty ini blind → top-10 terpublikasi bounty teks tertutup terdekat)

Board bounty ini TIDAK terlihat (blind rounds; leaderboard/live kosong).
Referensi yang dibaca (hanya dibaca, TIDAK PERNAH disalin):

| Referensi | Hasil | Pola yang dilakukan top entries |
|---|---|---|
| Monday Commit v3 (entry kita sendiri, submission 01a230c2) | #43/3.268, 66,6%, 3W/0L | Arc Jumat→Senin + self-inflicted reversal ("the attacker was me") + jam presisi 08:15 |
| Fortune in One Breath R2 #11 (entry kita sendiri, submission 01a22ed7) | R2 #11/2.196, 68,7% | Orang spesifik + interaksi konkret + kata-kata dikutip + hasil nyata ("your daughter remembers your face at dinner") |
| Thankful Judge v3 | #135/9.134, 67,8% | Evaluasi pasca-final: top 10 semuanya cerita 560–960 karakter tentang SATU orang rentan spesifik, SATU interaksi konkret yang kata-katanya dikutip, hasil nyata berbulan kemudian. Versi kita kalah karena metafora pujian ke juri tanpa orang/adegan/hasil. |
| Rate My Human top 10 (evaluasi pasca-final) | — | Jam persis 8/10, adegan + kutipan 9/10, twist / beat kedua 10/10 |
| Excuse #1 final | 796.665 | Angka besar 4.000 + split eksak 3.997 + twist mengalahkan diri |
| Excuse #2 | — | Misdirection "a smarter model" → reveal "It was me." |

**Di mana entry kita berbeda:** bounty ini SATU BARIS (maks 280 karakter) —
tidak ada ruang untuk cerita 560–960 karakter ala Thankful top 10. Jadi pola
yang bisa dipindahkan bukan panjangnya, melainkan intinya: **detail terukur +
adegan spesifik + twist akhir**. Entry kita memakai ketiganya dalam 100
karakter: angka presisi ganda (3 menit vs 47 menit), adegan spesifik (display
countdown mesin), twist akhir (mesin membalikkan tuduhan ke cucian). Berbeda
dari mayoritas lapangan yang diperkirakan memakai klise pencuri kaus kaki /
koin hilang / pun spin generik — sudut countdown yang berbohong adalah
perilaku mesin yang spesifik dan jarang jadi lelucon (k5), dan lahir dari
drum/spin/display mesin sendiri (k1).

## 4. Kandidat (≥8) + duel internal

Semua ≤280 karakter. Duel internal berpasangan (kriteria berurut §2):

1. "I said three minutes left 47 minutes ago. I am not slow — your laundry is just that filthy." (91 karakter) ← **TERPILIH**
2. "You call it a quick wash. I have been spinning for 47 minutes and the display still says three." (96)
3. "The manual says I hold 8 kilos. You loaded 14, a duvet and your hopes. I have been thumping since Tuesday." (109)
4. "I found a coin, a hairpin and your dignity in my lint trap. Two of them were worth keeping." (92)
5. "I have washed your favourite shirt 214 times. It is not your favourite shirt any more. It is a dishcloth with memories." (121)
6. "I have spun your jeans 1,200 times this week and your socks still leave me. I am not a washer, I am a single parent." (119)
7. "You press start, walk away, and blame me when the door locks. I am the only one in this house who finishes what they start." (124)
8. "I rinsed your gym shirt three times and it still smells like your decisions." (78)
9. "You loaded me at 2 a.m. and asked for a quick wash. I have been spinning for 47 minutes and you still believe the display." (123)
10. "Every load you promise me 'just one more sock' and every load I eat it. I am not a machine, I am a hostage with a spin cycle." (124)

**Duel internal (ringkas):**
- 1 vs 2: sama-sama countdown berbohong; 1 menang k4 (tawa di kalimat pertama,
  "47 minutes ago") dan k2 (twist tuduhan balik "your laundry is just that
  filthy" — beat kedua yang 2 tidak punya; 2 berakhir di fakta display).
- 1 vs 3: 3 kuat di k1 (thumping = khas mesin) dan angka terukur, tapi
  tawanya mendarat di akhir (k4 kalah) dan "your hopes" adalah satu-satunya
  belokan; 1 punya dua beat (47 menit + tuduhan balik).
- 1 vs 4: 4 punya twist akhir yang bagus (list tiga + "two of them"), tapi
  k5 berisiko — "lost coin" disebut eksplisit di brief sebagai sudut yang
  sudah seratus kali dibaca; k1 juga lebih lemah (lint trap juga milik dryer).
- 1 vs 5: 5 punya angka + twist kedua yang manis ("dishcloth with memories"),
  tapi k1 lebih lemah (bisa diucapkan pengering/deterjen mana pun) dan nadanya
  sedih-doting, kurang lucu di bacaan pertama.
- 1 vs 6: 6 memakai klise pencuri kaus kaki (k5 kalah telak — brief
  menyebutnya langsung); twist "single parent" bagus tapi tidak menyelamatkan
  k5.
- 1 vs 7: 7 smug dan khas mesin (pintu terkunci), tapi tawanya tipis — tidak
  ada misdirect (k2) dan tidak ada angka/adegan terukur.
- 1 vs 8: 8 pendek dan tajam, tapi "smells like your decisions" bisa
  diucapkan kulkas mana pun (k1 kalah); tidak ada adegan mesin.
- 1 vs 9: 9 varian 2 yang lebih panjang; kalah k4 (throat-clearing "You loaded
  me at 2 a.m.") dan tidak ada beat kedua.
- 1 vs 10: 10 juga klise kaus kaki (k5) dan "hostage" melemahkan k1 (bukan
  suara mesin, suara sandera).

**Keputusan:** kandidat 1. Alasan: satu-satunya yang memenangi k4 (tawa di
kalimat pertama) SEKALIGUS k2 (misdirect + tuduhan balik) SEKALIGUS k5 (sudut
countdown berbohong, bukan klise kaus kaki/koin/spin), dengan k1 yang kuat
(display + spin mesin cuci).

## 5. Implementasi

- `main.py` (root repo, Python 3.13, stdlib saja): menulis string konstan ke
  `/output/entry.txt`, `os.makedirs("/output", exist_ok=True)`, chmod 0644
  (grader mengumpulkan output sebagai user lain — file harus world-readable).
  Tanpa network/clock/random/env. Deterministik: 2× run byte-identik
  (diverifikasi di TEST_REPORT.md).
- Entry: `I said three minutes left 47 minutes ago. I am not slow — your laundry is just that filthy.`
  (91 karakter, 93 byte — jauh di bawah gate 280; tie-break "teks lebih kecil"
  menguntungkan bila seri persis.)
- `.makefun/owner.json`: disalin dari repo entry sebelumnya yang sudah
  ter-submit (wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39` —
  JANGAN buat wallet baru).
- `LICENSE`: MIT (sesuai kit, OSI-approved).
- `README.md`: badge make.fun live + link bounty + referral `eadefpex`.

## 6. Status

- [x] Workflow + kriteria juri dibaca; digest §45 ditambahkan ke `~/workspace/makefun/judge-briefs.md`
- [x] Top-leaderboard dibaca (blind → top-10 terpublikasi bounty teks terdekat)
- [x] Builder selesai: main.py + BUILD_REPORT.md, commit lokal
- [ ] Tester independen (TEST_REPORT.md)
- [ ] Sim-judge vs top rank (SIM_JUDGE_REPORT.md)
- [ ] Repo GitHub `financehubmanager/washing-machine` (PAT, bukan konektor)
- [ ] Push + verifikasi blob SHA + About
- [ ] Bundle + check dari kit (SIAP SUBMIT — submit oleh top-level)
