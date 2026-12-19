# du-top-paths

Rank disk usage by KiB from Linux du output.

Pipe tab-separated `du -sk -- */` into this command. Pass the number of paths to keep. Only the largest entries are retained. Newlines in names are unsupported.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 du-top-paths.py 2 < example.txt
```

```text
2.00 MiB  cache/
1.00 MiB  data/
```

Replace example.txt with your own input or pipe text to the script.

## Test

Run `python3 test_cli.py` to check the command line examples.
