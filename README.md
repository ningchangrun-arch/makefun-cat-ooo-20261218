[![make.fun competition](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/c/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![make.fun rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/ningchangrun-arch/makefun-cat-ooo-20261218/rank.svg)](https://make.fun/c/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![make.fun reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/ningchangrun-arch/makefun-cat-ooo-20261218/reward.svg)](https://make.fun/c/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

# Cat's Out-of-Office

A one-line entry for the make.fun contest of the same name: the
auto-reply a cat would send if it ever bothered to set one up. The
humour comes from treating a cat's day as an unmovable work calendar —
a sunbeam booked like a meeting room, a mug scheduled for demolition
at 3:04, and the 4:47 a.m. face-sitting that no owner has ever
successfully rescheduled.

The human's side of the exchange gets demoted to a support ticket,
which is the real punchline: "feed me" is not an emergency, it is
ticket #0001, and it will be handled after the third nap. The only
escalation path offered is shaking the treat bag, because every cat
owner knows that is the one notification that actually gets through.

## Running it

```sh
python3 main.py
```

The program validates that the line is a single non-empty line within
the 200-character limit, writes it to `/output/entry.txt` (or to the
path in the `ENTRY_OUTPUT` environment variable), and prints the line
with its character count. It uses only the Python standard library
and needs no network access.

## License

MIT
