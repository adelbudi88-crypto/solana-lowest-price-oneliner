import os

# Solana Lowest Price in the Next 24 Hours — dossier-solana-lowest-price-2026-12-08.md §6 (primer).
# Live source data (CoinGecko, 8 Dec 2026 22:07 WIB): spot $59.04; 24h low $58.72;
# 24h high $61.37; 24h change -3.92%; 7-day change -19.71%. Dec 6 low $56.57
# (daily print; intraday $56.49). Recipe: 1 exact target price + named catalyst
# (-19.7% weekly slide) + 2 verified levels (Dec 6 low $56.57, $55 handle) +
# 1 price-level invalidation (void if $62 reclaims, above the $61.37 24h high).
# No network at run time: the call is hardcoded from the dossier.
LINE = "$54.81 — SOL's 24h low: the -19.7% weekly slide breaks the Dec 6 low $56.57, then stop-hunts the $55 handle. Void if $62 reclaims."

# Gate: 1-180 chars, exactly one target price, no hedge words.
assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
assert LINE.count("$54.81") == 1, "exactly one target price"
assert not any(w in LINE.lower() for w in ("could", "maybe", "might", "likely", "between", "range")), "no hedge words"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
