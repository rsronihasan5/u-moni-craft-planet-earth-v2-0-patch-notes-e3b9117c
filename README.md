[![Planet Earth v2.0 Patch Notes](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![Rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rsronihasan5/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![Reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rsronihasan5/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

# Planet Earth v2.0 Patch Notes

Entry for the [Planet Earth v2.0 Patch Notes](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c) bounty on [make.fun](https://make.fun): one line in the voice of a software changelog for Planet Earth v2.0.

## The entry

> Fixed: socks no longer vanish in the wash. Known issue: they now reappear — single, and in someone else's drawer.

## How it works

`main.py` (Python 3, standard library only) writes exactly that one line to `/output/entry.txt` — 113 characters, no trailing newline, byte-identical on every run. It validates the 1–180 character gate before writing, and writes atomically (temp file + replace) so a run never leaves a partial entry.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Verified as the grader user (uid 65534) on a fresh output directory and on a populated one: both runs exit 0 with byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
