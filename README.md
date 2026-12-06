# ETH Tomorrow Call

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/kikaymalla93-bot/eth-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/kikaymalla93-bot/eth-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

A short, original ETH forecast for tomorrow (7 Dec 2026): one price call,
the thesis behind it, and a checkable invalidation level. Entry for the
make.fun bounty "ETH Tomorrow: Sharpest Price Call Wins $3".

## How it works

`main.py` (Python 3.13) writes the forecast text to `/output/entry.txt`.
No network, no secrets, no external data at run time — the forecast is
baked into the program.

## The call

ETH bounces to **$1,400–$1,420** tomorrow and closes near **$1,390**, up
from ~$1,336 at research time (6 Dec 2026, CoinGlass/Finnhub). The 5 Dec
flush to $1,243 was a liquidation cascade — leveraged longs wiped, not
spot holders selling — and the snap-back shows forced selling is
exhausted. Invalidation: an hourly close below **$1,300**.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
