# tarn-release

Berth scheduling window arithmetic.

## Known problem

Operations report that two windows which merely touch — one ending exactly when
the next begins — are being rejected as overlapping. The behaviour was correct
at some point and is wrong now, but nobody recorded when it changed.

The history is short enough to read but long enough that reading it is the slow
way to find out.
