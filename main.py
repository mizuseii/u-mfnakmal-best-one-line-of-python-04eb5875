"""Best One Line of Python: anonymous recursion via the Y combinator.

Factorial with no name, no loop, no def. The trick is self-application:
each `x(x)` hands the lambda a copy of itself, so the recursive step `r`
is just the next call in line — the function recurses without ever being
named. One line, 128 characters, one real idea, and it really runs:
10! = 3628800.
"""

import os

ONE_LINER = "print((lambda f:(lambda x:f(lambda *a:x(x)(*a)))(lambda x:f(lambda *a:x(x)(*a))))(lambda r:lambda n:1 if n<2 else n*r(n-1))(10))"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ONE_LINER)


if __name__ == "__main__":
    main()
