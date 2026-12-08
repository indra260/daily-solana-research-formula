# Duel catatan build — Daily Solana Research Formula

Tesis: formula pemenang adalah cron harian berurutan yang hanya bertindak
bila harga, volume, dan on-chain sepakat, sehingga sentimen sendirian
diperlakukan sebagai noise dan alert tidak berulang.

Rubrik juri (urutan kepentingan): (1) langkah berurutan konkret,
(2) sumber/model/tool bernama + kontribusinya, (3) loop harian lengkap,
(4) alerting: ambang, routing, anti-repeat, (5) rate limit/biaya/data
hilang/retry/gagal aman dan keras. Gate: 1-600 karakter.

## Varian A — Cron konfirmasi tiga sinyal (PEMENANG)

00:10 UTC Python+Prefect; Pyth+Jupiter harga/likuiditas, Helius+RPC
whale/DEX, Dune TVL/stablecoin, LunarCrush sentimen; DuckDB z-score 30 hari,
bertindak hanya |z|>2,5 dan harga+volume+on-chain sepakat; Haiku menyusun
brief, Sonnet memeriksa angka ke baris mentah; Telegram vs PagerDuty dengan
ambang eksplisit, dedupe signal+asset, cooldown 6 jam, re-alert hanya bila
50% lebih buruk; cache+backoff 429, data basi >15 menit memblokir alert dan
mem-ping health, cap LLM $2/hari, log hit/miss esok hari.

Kelemahan fatal dicari dulu: padat singkatan, tetapi setiap kriteria rubrik
terjawab dengan nama dan angka; tidak ada langkah yang butuh tebakan builder.

## Varian B — Streaming event-driven

Websocket Helius memicu agen LLM menilai tiap transaksi besar secara real
time, alert langsung ke Telegram.

Kalah: bukan loop harian (kriteria 3 lemah), biaya LLM tak terkendali saat
pasar violent, ambang sinyal kabur sehingga noise whale kecil membanjiri
alert, anti-repeat harus ditambal belakangan.

## Varian C — Agen riset LLM-first

Agen browsing membaca berita, X, dan dashboard tiap pagi lalu menulis ringkasan
dan memutuskan alert sendiri.

Kalah: sumber dan ambang tidak bernama/terukur (kriteria 2 dan 4), angka
tidak diverifikasi ke data mentah, perilaku saat API gagal tidak dirancang;
terdengar impresif tetapi paling banyak rework untuk produksi.

## Skor duel (1-5 per kriteria, urutan rubrik)

| Varian | 1 Langkah | 2 Bernama | 3 Loop | 4 Alert | 5 Gagal aman |
|--------|-----------|-----------|--------|---------|--------------|
| A      | 5         | 5         | 5      | 5       | 5            |
| B      | 4         | 4         | 2      | 3       | 2            |
| C      | 3         | 2         | 3      | 2       | 1            |

Pemenang A karena satu-satunya yang menjawab kelima kriteria dalam 600
karakter tanpa mengorbankan ambang nyata; B dan C kalah di kriteria lebih
awal/lebih berat sebelum keunggulan gaya apa pun dihitung.
