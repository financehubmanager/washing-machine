# TEST_REPORT — washing-machine (tester independen, 2 Des 2026 ~10:25 WIB)

**Verdict: LAYAK SUBMIT** — tidak ada cacat. Tidak ada fixer yang dibutuhkan.

## Yang diverifikasi (independen dari builder)

1. **Determinisme:** `main.py` dijalankan 2× → sha256 identik
   `72da2c76e83f08764738d1165fadf484ee521e92e837b01892863be72683d760` (byte-identik ✓).
2. **Gate (RULES.txt):** `/output/entry.txt` = 91 karakter UTF-8, 93 byte — dalam
   gate 1–280 karakter ✓; bukan whitespace saja ✓; tanpa trailing newline.
3. **Isi:** `I said three minutes left 47 minutes ago. I am not slow — your laundry is just that filthy.`
   — cocok persis dengan yang diklaim BUILD_REPORT.md ✓ (em dash U+2014 utuh).
4. **Statis:** satu-satunya import adalah `os` (untuk makedirs/chmod).
   Pemindaian kata `random/time/datetime/socket/urllib/requests/getenv`:
   satu-satunya hit adalah kata "randomness" di docstring baris 7
   ("no randomness, no environment reads") — BUKAN pemakaian; false positive,
   dikonfirmasi via grep. Tidak ada network/clock/random/env ✓.
5. **Mode output:** `/output/entry.txt` = 0644 (world-readable; grader
   mengumpulkan output sebagai user lain) ✓.
6. **Repo:** `main.py`, `BUILD_REPORT.md`, `README.md`, `LICENSE` (MIT,
   SPDX-License-Identifier: MIT), `.makefun/owner.json`
   (wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39`, disalin dari repo
   entry sebelumnya — bukan wallet baru) ✓.
7. **Klaim BUILD_REPORT yang dicek ulang:** panjang entry awalnya ditulis
   "100 karakter" — SALAH, sudah dikoreksi builder menjadi 91 karakter /
   93 byte sebelum pengujian ini (verifikasi independen mengonfirmasi 91/93).

## Cacat: tidak ada

Tidak ada FIX_REPORT yang dibutuhkan. Lanjut ke gerbang sim-judge.
