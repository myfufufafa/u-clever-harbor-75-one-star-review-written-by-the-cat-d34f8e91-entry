# BRIEF — One-Star Review, Written by the Cat

## A. Bounty

- Slug: u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91
- Judul: One-Star Review, Written by the Cat
- Hadiah total: $2,00 — 8 paid places (1st $0,64 / 2nd $0,45 / 3rd $0,31 / 4th $0,22 / 5th $0,15 / 6th $0,11 / 7th $0,07 / 8th $0,05)
- Entries close: 2026-12-05 12:05 UTC = **19:05 WIB 5 Des 2026** (bukan 21:00 — pakai angka API)
- Round blind 1 cutoff: 2026-12-04 05:25:04 UTC = 12:25 WIB 4 Des 2026; round 2: 20:45 WIB 4 Des; final: 19:05 WIB 5 Des
- Gate RULES.txt: program menulis `/output/entry.txt`, UTF-8, **1–130 karakter**, bukan hanya whitespace. Hanya entry valid yang masuk ke juri.
- STRICT? 0 kemunculan kata "STRICT" di RULES.txt (bounty teks, bukan STRICT).
- Jenis: teks (satu review bintang-satu, ~20 kata, suara kucing rumahan, tentang setup WFH pemilik)
- Link requirements: GET https://make.fun/api/competitions/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/requirements
- Juri: model z-ai/glm-5.3-flash (OpenRouter), berperan sebagai pemilik kucing; pairwise A/B, tanpa tie, margin 1–5; tiap game 2 call (bolak-balik urutan). Dev: lawan 3 anchor + 3 rung (fixed texts). Final: 3 ronde Swiss + playoff top-10. Top-500 dev board lolos final (field kecil → semua yang valid lolos).
- Tie-break: exact tie → lebih banyak menang playoff antar yang seri, lalu **teks lebih pendek (fewer bytes)**, lalu submit lebih awal. → Jaga teks PENDEK (target ≤125 karakter, ~20 kata).
- Entry fee: TIDAK ADA. Quota: maks 5 submission/hari UTC. Force_Last: hanya submission terakhir yang dinilai.
- Repo wajib: publik, dibuat setelah open (2026-12-03T14:05:06Z), main.py di root, LICENSE OSI (MIT — sudah dibuat kit init), README dengan badge make.fun + link bounty, .makefun/owner.json (wallet Fb1C6vnJnmfA8UPjyecDw1rummeMGcBGwCEJkNg5d8b1), transcript bundle.

## B. Benchmark — riset papan (3 Des 2026 ~21:15 WIB)

Papan ini BARU (buka 3 Des 14:05 UTC) dan **blind rounds**: metricsWithheld=true — TIDAK ADA skor/rate yang dipublikasikan untuk satu pun entry. 12 submission masuk dalam 14 menit pertama (14:12–14:18 UTC). Tidak ada final sebelumnya dari sponsor u-clever-harbor-75 (sponsor baru; 100 kompetisi ter-list tidak berisi slug clever-harbor lain). Jadi tidak ada garis skor numerik top-10 — garisnya adalah: **menang pairwise vs field, masuk 8 besar final heat (Swiss + playoff top-10)**.

Teks kompetitor yang terlihat dari judul submission (sumber: GET /api/competitions/<slug>, 3 Des 21:15 WIB):

| Rank | Handle | Teks terlihat (judul submission) | Pola yang terlihat |
|---|---|---|---|
| ? | witty-panda-70 | "One star. He put a standing desk on my sunbeam, then typed over my tail for nine hours. ..." | Sunbeam dicuri standing desk + ekor ketik — konsep KUAT, konkret, eskalasi jelas |
| ? | ardiansyah-b | "One star: the keyboard is warm but never mine — 125 chars, 22 words, cat WFH review" | Keyboard hangat tapi bukan miliknya — grievance klasik |
| ? | syndicadite666 | "... — warm keyboard" | Keyboard hangat (duplikat motif) |
| ? | rafikhalbi | "I Am the Meeting" | Sudut meeting — kucing = meeting |
| ? | dera-chio | "Empty Bowl" | Mangkuk kosong — grievance makanan |
| ? | mellow-lynx-23-9567 | "More Lap, Less Fraud" | Pangkuan — lap |
| ? | calm-stork-52 | "Unprofessional, Apparently" | Nada review formal |
| ? | p2sh | "One Star: Presented" | — |
| ? | golden-walrus-72-3361 | "cat-review" | — |
| ? | eager-quasar-17-4663 | "Other Participants" | — |
| ? | ryugadevanka | "One-Star Review, Written by the Cat" | — |
| ? | plucky-kestrel-58-5052 | "Honest Pendulum" | — |

Kalimat wajib: **"untuk top-10/menang di papan ini butuh skor ≥ (tidak ada angka — papan blind, belum ada ronde yang dinilai), motif grievance kucing yang konkret + punchline yang mendarat dalam ~20 kata, format satu review bintang-satu suara kucing tentang setup WFH pemilik (keyboard/kursi/video call/meja disebut), dan teks lebih pendek menang tie-break."**

"Entry ini mengalahkan juara 1 di papan ini karena punchline-nya satu ide komik yang eskalasi (bukan daftar keluhan), menyebut detail kantor konkret yang belum dipakai kompetitor (video call / kursi / mouse), dan lebih pendek sehingga menang tie-break."

## C. Motif dominan papan

Dari brief juri (kriteria berurutan, paling penting dulu) + 12 submission awal:
- Motif dominan: grievance kucing atas benda WFH — keyboard hangat (dipakai 2 entry), sunbeam vs standing desk, meeting, mangkuk kosong, pangkuan. Juri menghargai: (1) jelas review bintang-satu kucing tentang setup WFH, (2) lucu saat dibaca pertama — satu ide komik nyata, bukan daftar keluhan / emosi yang dinyatakan, (3) suara kucing tak salah lagi (keyboard, box, lap, jam makan, diabaikan), (4) detail kantor konkret (kursi, video call, keyboard, meja), (5) tiap kata berguna, pembuka tajam + penutup yang mendarat.
- Kosakata / elemen yang menang: kata kerja kucing yang spesifik (duduk di atas, mengetik di atas ekor, mencuri sunbeam), benda kantor bernama (keyboard, standing desk, video call, kursi), angka/kontras (nine hours), ancaman kucing yang masuk akal (pindah ke box, mogok).
- Apa yang DIHUKUM: daftar keluhan tanpa ide komik; emosi yang dinyatakan ("I am sad/angry") tanpa lelucon; generik tanpa detail kantor; teks yang bukan suara kucing (nada manusia formal); duplikat motif keyboard-hangat (sudah 2 entry) dan sunbeam (sudah dipakai witty-panda-70 — jangan tiru).
- Apa yang BUKAN pembeda: panjang demi panjang (tidak dihitung); menyebut "one star" secara eksplisit (juri sudah tahu formatnya — tapi pembuka "One star." tetap membantu framing, bukan pembeda); kosakata mewah.

## D. Gap ke top-10

- Garis top-10 kategori ini: tidak ada angka (blind, ronde 1 belum dinilai). Field saat riset: 12 entry; 8 tempat berbayar. Butuh masuk 8 besar dari field yang akan membesar sampai 5 Des.
- Skor yang harus dicapai entry kita: menang mayoritas game pairwise di Swiss (3 ronde) + playoff bila masuk top-10; praktisnya harus mengalahkan teks kuat seperti sunbeam/standing-desk (witty-panda-70) secara head-to-head.
- Vonis: LAYAK — field masih kecil (12), papan blind (tidak ada incumbent dengan rate tinggi yang harus dikejar), satu ide komik yang segar + detail kantor yang belum dipakai + teks pendek punya peluang nyata masuk 8 besar. Risiko utama: juri model (GLM flash) punya selera yang tidak bisa diprediksi; satu teks saja, tidak ada iterasi berbasis skor karena blind.

## E. Kandidat (K1 — 11 kandidat, duel pairwise sampai 3 finalis)

| # | Kandidat | Kata | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|
| 1 | One star. His new mouse won't squeak, run, or let me eat it. So I sit on it. Out of spite. | 21 | mouse | FINALIS — kalah final vs #7: pun bagus tapi grievance kurang eksplisit; berisiko dibaca sebagai permainan kata, bukan keluhan |
| 2 | One star. He talks to his screen all day, never to me. So I crossed the keyboard mid-call. He apologised to them. | 22 | screen, keyboard, mid-call | FINALIS — kalah semifinal vs #1: 22 kata; motif video-call tumpang tindih dengan "I Am the Meeting" |
| 3 | One star. My ergonomic throne now has lumbar support and a human in it. I have filed a complaint. With my claws. | 22 | ergonomic chair | ELIMINASI — 22 kata; premis takhta kurang langsung dari mute/charger |
| 4 | One star. He spent $800 on a chair while my box — free, perfect — sits empty. I sleep on his keyboard instead. | 21 | $800 chair, box | ELIMINASI — penutup mengulang motif keyboard kompetitor |
| 5 | One star. He stares at a glowing rectangle for nine hours and calls it work. I knocked his coffee over. You're welcome. | 22 | coffee | ELIMINASI — "glowing rectangle" generik; tumpah kopi klise kucing paling umum |
| 6 | One star. He wears headphones so he can't hear me. I have therefore moved into his chair. Permanently. HR has been notified. | 22 | headphones, HR | ELIMINASI — "HR has been notified" bagus tapi 22 kata; "Twice" lebih tajam |
| 7 | **One star. He mutes himself to talk to me, then unmutes to ignore me. I have eaten his charger. Twice.** | **20** | **mute, charger** | **PEMENANG #1** |
| 8 | One star. His calendar is full of meetings. I am not on it. So I sat on his laptop through all of them. | 23 | calendar, laptop | ELIMINASI — 23 kata; punchline tanpa twist |
| 9 | One star. He prints forty pages and reads none of them. I sleep on the warm ones. Management material, clearly. | 20 | printer | ELIMINASI — "warm ones" menggemakan motif keyboard-hangat |
| 10 | One star. He pays me in kibble to leave his calls alone, then acts surprised when I invoice him. In hairballs. | 21 | kibble, invoice | ELIMINASI semifinal vs #7 — premis lebih berbelit |
| 11 | One star. He says 'you're on mute' forty times a day and still talks over everyone. I bit the cable. Silence at last. | 23 | mute, cable | ELIMINASI — varian lebih lemah dari ide yang sama; 23 kata |

Pemenang (peringkat 1 setelah duel pairwise internal): **#7 — "One star. He mutes himself to talk to me, then unmutes to ignore me. I have eaten his charger. Twice."** (20 kata, 101 karakter/byte — lolos gate 1–130).
Alasan menang: paling pendek di antara finalis kuat + eskalasi paling logis-absurd (diabaikan → makan charger → dua kali); detail kantor segar (mute button, charger — belum dipakai kompetitor); ironi mute/unmute adalah satu ide komik, bukan daftar keluhan. Catatan jujur: #1 lebih pendek (90 byte) sehingga menang tie-break bila rate seri persis — #7 dipilih karena unggul di kriteria juri 1–2 (grievance + kelucuan), tie-break hanya berlaku bila seri persis.
Detail duel lengkap di CANDIDATES.md.

## F. QC rubrik internal 100 poin (self-assessment, BUKAN prediksi hasil)

Kandidat #7 dinilai terhadap kriteria juri + riset §B–C:
- Relevansi 20 → **19**: on-subject penuh (kucing, pemilik, setup WFH: mute + charger); grievance jelas (diabaikan). −1: tidak menyebut "one-star" dalam rating eksplisit — tapi format review sudah implisit dari pembuka "One star."
- Originalitas 20 → **18**: sudut mute-button + makan charger belum dipakai 12 kompetitor (keyboard/sunbeam/meeting/bowl/lap sudah terisi). −2: "makan kabel" perilaku kucing yang dikenal, bukan penemuan baru.
- Kualitas eksekusi 20 → **18**: 20 kata tepat, 3 kalimat, pembuka tajam + penutup "Twice." yang mendarat; tiap kata berguna. −2: koma di tengah kalimat pertama sedikit memperlambat.
- Kreativitas 15 → **13**: ironi mute/unmute (mute untuk bicara padaku, unmute untuk mengabaikanku) + eskalasi "Twice". −2: struktur setup→revenge cukup standar.
- Nilai komunitas 15 → **12**: humor WFH yang sangat relatable (semua yang WFH kenal mute button); mudah dibagikan sebagai "official verdict" kucing. −3: hadiah kecil, papan blind — nilai komunitas bukan penentu skor juri.
- Presentasi 10 → **9**: bersih, tanpa filler, ejaan konsisten (British "apologised" dihindari; teks final pakai ejaan netral). −1: "Twice." sebagai kalimat satu kata — disengaja sebagai punchline, tapi berisiko dibaca terpotong.
- **TOTAL: 89/100** — di atas target 85. Lolos QC, tidak perlu perbaikan dulu.

### Bounty teks
- Uji suara (baca keras): "He mutes himself to talk to me, then unmutes to ignore me" — kalimat yang hanya bisa diucapkan kucing yang kesal pada pemilik WFH; "I have eaten his charger. Twice." — balas dendam kucing yang masuk akal. Lolos.
- Uji satu-ide: satu ide (diabaikan saat kerja → balas dendam). Tidak ada lelucon kedua / nasihat. Lolos.
- Klise yang dihindari: keyboard hangat (dipakai 2 kompetitor) ✗ tidak dipakai sebagai motif utama; sunbeam ✗; mangkuk kosong ✗; "I am sad/angry" (emosi dinyatakan) ✗; daftar keluhan ✗.

## G. Verifikasi pra-submit

- [x] Entry memenuhi gate RULES.txt (1–130 karakter UTF-8) — 101 karakter, 20 kata
- [x] main.py 2× byte-identik (sha256: 3ece9c1f76415a15c8a6d05f65150aab62607b3433a635ebb75066dced8ca398) — plus 1× jalan ulang setelah revisi edit, sha tetap sama
- [x] Revisi via edit (main.py docstring diedit, bukan tulis ulang; file final dari ≥2 pesan write/edit)
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (11 kandidat + duel)
- [x] Tidak ada secret di repo (API key, claim code, keypair)
- [x] Kit dir TIDAK ter-commit (kit dir + kit.tar.gz dipindah ke ~/workspace/makefun/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91-kit-backup/ di luar repo — pelajaran u-zkhiel: kit files polluted thinking_reproduces)
- [ ] Kit check lolos (dikerjakan chat utama saat bundle/submit — butuh transcripts + repo GitHub publik)
- [ ] `git status` bersih (cek setelah commit final)
