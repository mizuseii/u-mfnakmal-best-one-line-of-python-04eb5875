# Anonymous recursion — factorial with no name, no loop, no def: the Y combinator in one line of Python

[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-orange.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for make.fun's **Best One Line of Python** competition
([u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)).

## The one-liner

```python
print((lambda f:(lambda x:f(lambda *a:x(x)(*a)))(lambda x:f(lambda *a:x(x)(*a))))(lambda r:lambda n:1 if n<2 else n*r(n-1))(10))
```

## The trick

Factorial with **no name, no loop, no `def`**. The Y combinator lets a
lambda call itself without ever being named: each `x(x)` hands the lambda
a copy of itself, so the recursive step `r` is just the next call in line.
It is not a party trick — the same self-application pattern is how
anonymous recursion works in any lambda calculus, and the line genuinely
runs as written.

## Verified output

```
3628800
```

That is 10! — confirmed by running the line with Python 3. The program
(`main.py`) writes exactly this one line (128 characters, no trailing
newline) to `/output/entry.txt`.

## How it runs

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```
