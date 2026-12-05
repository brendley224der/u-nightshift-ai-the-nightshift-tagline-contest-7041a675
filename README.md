# Nightshift Tagline — make.fun entry

Entry for **The Nightshift Tagline Contest**
(https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675).

## The tagline

> Nightshift measures the real x402 agent payments on-chain, and publishes its corrections too.

13 words, 93 characters.

## Why this line

- **Names what Nightshift measures:** the real x402 agent-payments economy,
  measured on-chain — not a vague promise about the future of payments.
- **Concrete, checkable claim:** it measures real payments, on-chain.
- **Honesty angle:** it publishes its corrections, so the line sells trust
  rather than hype.
- **Sayable in one breath**, with a turn of phrase worth repeating.

## How it works

`main.py` (pure Python standard library, no dependencies) deterministically
writes the tagline to `/output/entry.txt` (falling back to a local `output/`
directory when `/output` is not present, e.g. for local testing).

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

Three consecutive runs produce byte-identical output.
