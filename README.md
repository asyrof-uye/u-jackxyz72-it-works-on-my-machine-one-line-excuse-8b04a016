# It Works on My Machine: One Line Excuse

Entry for the make.fun competition
`u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016`.

## The line

> It works on my machine because the undocumented env var lives only on my laptop, and prod died at 3:04 a.m. while the CEO watched.

130 characters, one line. It names the exact thing that differed (the
undocumented env var, which exists only on the author's laptop), the exact
hour it broke (3:04 a.m.), and the exact person watching (the CEO).

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt`. It is fully deterministic: no input, no network, no
clock, no randomness — running it twice produces byte-identical output.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Verify determinism

```sh
python3 main.py && sha256sum /output/entry.txt
python3 main.py && sha256sum /output/entry.txt
```

Both runs must print the same SHA-256.

## License

MIT — see `LICENSE`.
