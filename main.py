"""Daily Solana Research Formula entry.

Writes one deterministic formula text for the make.fun gate:
UTF-8, 1-600 characters, no trailing newline.
"""

from pathlib import Path

ENTRY = (
    "00:10 UTC daily, Python+Prefect: "
    "1) Ingest Pyth SOL/USD+Jupiter (price/liquidity), Helius webhooks+Solana RPC "
    "(whale/DEX), Dune (TVL/stablecoins), LunarCrush (sentiment). "
    "2) DuckDB 30d z-scores: act if |z|>2.5 and price+volume+on-chain agree; "
    "lone sentiment=noise. "
    "3) Claude Haiku drafts brief; Sonnet verifies vs raw rows-no row, no claim. "
    "4) Telegram #sol-desk if SOL \u00b14%/1h, whale >$1m or liquidity -15%; "
    "PagerDuty if 2+ fire. Dedupe signal+asset, 6h cooldown, re-alert if 50% worse. "
    "5) Cache+429 exp-backoff; stale>15m blocks alerts, pings health; "
    "LLM cap $2/day; log hits/misses next day."
)


def output_path() -> Path:
    """Prefer the grader mount, fall back to a local output folder."""
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    return Path("output") / "entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600"
    assert text, "entry must not be only white space"

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="")

    written = path.read_text(encoding="utf-8")
    assert written == text, "written entry differs from source text"
    assert not written.endswith("\n"), "entry must not end with a newline"
    print(f"wrote {path} ({len(written)} chars)")


if __name__ == "__main__":
    main()
