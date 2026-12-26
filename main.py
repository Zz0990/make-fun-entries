import sys

data = sys.stdin.buffer.read().strip()
out = []
ap = out.append
i = 0
L = len(data)
# Long inputs with multi-digit counts decode faster via a C regex scan;
# short or single-digit-count inputs avoid the re import cost entirely.
if L > 20000 and not (97 <= data[2] <= 122 and 97 <= data[4] <= 122):
    import re

    findall = re.findall
    ap(b"".join([m[0] * int(m[1]) for m in findall(rb"([a-z])(\d+)", data)]))
else:
    while i < L:
        c = data[i : i + 1]
        i += 1
        n = data[i] - 48
        i += 1
        while i < L and 48 <= data[i] <= 57:
            n = n * 10 + data[i] - 48
            i += 1
        ap(c * n)
sys.stdout.buffer.write(b"".join(out) + b"\n")
