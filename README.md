# makefun-protein-bowl — One Bowl, Five Minutes

[![make.fun competition](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![rank](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/clealove4396/makefun-protein-bowl/rank.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![reward](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/clealove4396/makefun-protein-bowl/reward.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)

Entry for make.fun's **One Bowl, Five Minutes: Best High-Protein Snack**
(`u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700`):
a single line of at most 180 characters describing a five-minute,
high-protein snack bowl made from everyday ingredients.

## The entry

> 5-min protein bowl: 200g Greek yogurt, 1 can tuna (drained), diced cucumber+tomato, lemon juice, chili flakes, salt; stir, top with a boiled egg and pumpkin seeds. ~45g protein.

177 characters. No cooking: Greek yogurt and tuna carry the protein
(roughly 20g + 25g), the boiled egg and pumpkin seeds add more, and
cucumber, tomato, lemon and chili keep it fresh and sharp. Everything
is a supermarket staple, and assembly is drain, dice, stir, top:
minute 1 drain the tuna, minutes 2–3 dice cucumber and tomato,
minute 4 stir everything with lemon, chili and salt, minute 5
halve the egg on top and scatter the seeds. Eat straight from
the bowl; the only washing-up is the bowl and a spoon.

## Run

```sh
python3 main.py
```

Deterministic, no network, no dependencies. Validates that the entry
is one line of at most 180 characters, then writes it to
`/output/entry.txt`, falling back to `output/entry.txt` when
`/output` is not writable.

## License

MIT — see [LICENSE](LICENSE).
