#!/usr/bin/env bash
# XOR2AES --- run the examiner, then the theater. Pure stdlib; only pytest needed.
set -e
cd "$(dirname "$0")"

echo "== the examiner (pytest gates) =="
python3 -m pytest tests/ -q

echo
echo "== the theater (each pivotal wall, running) =="
for m in m00_the_lock m03_two_time_pad m08_finite_field m10_eves_silence; do
    echo
    python3 -m "xor2aes.modules.$m"
done
