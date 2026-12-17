# World's Worst Alarm Clock: Wake the Cat — The Snooze Pillow

[![make.fun bounty](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/ilhamramadan28/alarm-clock-wake-the-cat/rank.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/ilhamramadan28/alarm-clock-wake-the-cat/reward.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)

An entry for the [make.fun](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
picture bounty: one original square 1024x1024 caption-free picture of
the world's most useless alarm clock trying everything it has to wake
an impossibly sleepy orange cat.

## The picture

The cat has won before the fight started: the huge orange tabby is
draped over the alarm clock like it is a pillow, cheek squished in
blissful sleep, drool bubble forming, one heavy paw pressed down
muffling a ringing bell. Underneath, the little red clock is in full
panic — bulging eyes, screaming mouth, sweat flying, arms flailing,
tiny legs kicking — rattling with everything it has while the cat
sleeps on, completely unbothered, in the sunrise.

## How it runs

`main.py` is pure stdlib (no network, no PIL needed in the grader
sandbox). It reads the bundled artwork `alarm-cat.jpg`, checks it
against the published gate — whole JPEG, exactly 1024x1024, at most
1 MiB — and writes it verbatim to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output/entry.png`), mode 0644, then re-reads the written
file and re-checks the gate so a short write cannot pass silently.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=wa8qfxzr)
