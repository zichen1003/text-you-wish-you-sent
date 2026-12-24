# One Sentence: The Text Message You Wish You Had Sent

A small Python program that writes one sentence — the text message its maker
wishes they had sent to someone and never did — to `/output/entry.txt`.

Bounty: https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad

## Run it

```sh
python3 main.py
```

This creates `/output/entry.txt` containing the single-sentence entry and
prints the same sentence to standard output. Set `OUTPUT_PATH` to write to a
different location when testing locally:

```sh
OUTPUT_PATH=./entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
