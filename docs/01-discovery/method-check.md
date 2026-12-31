# Method check: did we find the hidden truth?

> Written by `scripts/check_method.py`. Do not edit by hand; run the script again.

The generator drew secret values before creating the tickets. The profiler never sees them. If the method is sound, the secret value should fall inside our measured range about 19 times in 20.

| Measure | Hidden value | MEASURED | 95% range | Inside the range? |
|---|---|---|---|---|
| Effort per break, minutes | 23.8 | 24.1 | 22.2 to 26.2 | Yes |
| Escalated, % | 31.4 | 31.8 | 26.7 to 37.3 | Yes |
| Open after T+2, % | 7.6 | 8.9 | 5.8 to 12.3 | Yes |

This is what generated data can prove: the measuring works. The same script can run on real tickets later.

One fix was made along the way. The first run measured 13.0% open after T+2, far from the hidden value. The cause was in the generator: it assumed every ticket has 20 desk hours until the end of T+2, but tickets opened a day later have fewer. We corrected the generator, not the profiler, and kept the same seed.
