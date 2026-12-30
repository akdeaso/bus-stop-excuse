# Paid by Timetable, Not Waves
[![make.fun](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/akdeaso/bus-stop-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/akdeaso/bus-stop-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

This is an entry for the make.fun bounty "Your Bus Drove Right Past Your Stop - One-Sentence Excuse" (https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64). The bus's excuse, in one sentence:

> My contract pays by timetable, not waves, so with dispatch calling me nine minutes down and fourteen kids aboard, I spent your stop buying back their 8:10 bell.

`main.py` (Python 3, standard library only) checks the sentence before writing it. It must be UTF-8 encodable, 1 to 280 characters, not only whitespace, and exactly one sentence on a single line. The program then writes it with a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), creating the directory if needed. If any check fails it exits with a nonzero status and a clear message.

```sh
python3 main.py
```

## License

MIT, see [LICENSE](LICENSE).
