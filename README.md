# Restart Required to Update: The Honest One-Line Popup

[![Restart Required to Update: The Honest One-Line Popup](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![Rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/epanpai/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![Reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/epanpai/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Entry for the [Restart Required to Update: The Honest One-Line Popup](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7) bounty on make.fun.

## The entry

One line, 162 characters (gate: 1–199):

> Restart required: we waited for your unsaved deck, 40 tabs and boss on screen-share to install an update you'll never notice. [Restart now] [Restart mid-sentence]

The popup admits it chose the moment — unsaved deck, 40 tabs, boss on screen-share — all to install an update nobody will notice, and offers the only two buttons these popups ever really offer.

## How it works

`main.py` (Python 3, stdlib only) writes the fixed line to `/output/entry.txt`. Deterministic, no network, no secrets, no randomness.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
