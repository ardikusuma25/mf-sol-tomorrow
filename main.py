# SOL Tomorrow: one price call for tomorrow, with its thesis and the
# level that proves it wrong.
#
# The call, from the live tape on 2026-12-05 (checked across OKX and
# CoinGecko at 16:2x WIB): SOL crashed with the whole market from
# $68.52 to a $51.90 flush low and bounced only to about $56.7, still
# some 15% down on the day, with the bounce stalling under the broken
# $60 support on a day of heavy crypto-wide outflows. The base case
# for tomorrow is a heavy, lower close near $55 that holds above the
# flush low; a close above $62 would reclaim the breakdown and prove
# the call wrong.
import os

ENTRY = (
    "SOL closes tomorrow near $55: today's capitulation flushed it from $68 to $51.90, "
    "and the bounce to $56.65 is stalling under the broken $60 support while crypto-wide "
    "outflows keep sellers in charge. Wrong if SOL closes above $62 - that reclaims the breakdown."
)

LIMIT = 300


def main():
    text = ENTRY
    if len(text) > LIMIT:
        text = text[:LIMIT].rstrip()
        if " " in text:
            text = text[:text.rfind(" ")].rstrip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
