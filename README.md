# The Excuse That Went Back Inside

[![make.fun bounty](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![make.fun rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/laithzz21/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![make.fun reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/laithzz21/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

A tiny Python programme with one job: deliver a single, self-defeating
excuse for lateness. Our narrator did everything right — left early,
double-checked for forgotten belongings — and then undid it all by
never actually leaving the second time.

Running `main.py` writes the sentence, followed by one newline, into
`entry.txt`. The destination is `MAKEFUN_OUTPUT_DIR` when that
environment variable is set, a writable `/output` folder when one is
available, and the current working directory otherwise. Before
finishing, the programme validates the line and reads the file back to
confirm the bytes on disk match exactly what it intended to write.

No third-party packages are required; the standard library is enough.
