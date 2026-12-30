#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT_DIR="$(cd "$DIR/.." && pwd)/results"
mkdir -p "$OUT_DIR"

WORK_BIN="$DIR/.build_c99"
mkdir -p "$WORK_BIN"
trap 'rm -rf "$WORK_BIN"' EXIT

CFLAGS_BASE="-std=c99 -Wall -Wextra -Werror -ffp-contract=off -mno-fma -fno-builtin"

SAN_FLAGS="-fsanitize=undefined"
if [ "$(ulimit -v)" = "unlimited" ]; then
    SAN_FLAGS="-fsanitize=undefined,address"
fi

gcc $CFLAGS_BASE -O0 "$DIR/ridge_cert.c" -o "$WORK_BIN/cert_O0"
gcc $CFLAGS_BASE -O2 "$DIR/ridge_cert.c" -o "$WORK_BIN/cert_O2"
gcc $CFLAGS_BASE -O2 $SAN_FLAGS "$DIR/ridge_cert.c" -o "$WORK_BIN/cert_ubsan"

# Zero-libm check
for bin in cert_O0 cert_O2; do
    if readelf -d "$WORK_BIN/$bin" | grep -qi "libm\.so"; then
        echo "ERROR: $bin links libm.so" >&2
        exit 1
    fi
done

# Zero-FMA check
fma_o0="$(objdump -d "$WORK_BIN/cert_O0" | grep -iE '\bv?fn?m(add|sub)' || true)"
fma_o2="$(objdump -d "$WORK_BIN/cert_O2" | grep -iE '\bv?fn?m(add|sub)' || true)"
if [ -n "$fma_o0" ] || [ -n "$fma_o2" ]; then
    echo "ERROR: FMA instructions detected" >&2
    exit 1
fi

"$WORK_BIN/cert_O0" > "$WORK_BIN/out_O0.txt"
"$WORK_BIN/cert_O2" > "$WORK_BIN/out_O2.txt"
"$WORK_BIN/cert_ubsan" > "$WORK_BIN/out_ubsan.txt"

"$WORK_BIN/cert_O0" --selftest > "$WORK_BIN/sab_O0.txt"
"$WORK_BIN/cert_O2" --selftest > "$WORK_BIN/sab_O2.txt"
"$WORK_BIN/cert_ubsan" --selftest > "$WORK_BIN/sab_ubsan.txt"

h0=$(sha256sum "$WORK_BIN/out_O0.txt" | awk '{print $1}')
h2=$(sha256sum "$WORK_BIN/out_O2.txt" | awk '{print $1}')
hs=$(sha256sum "$WORK_BIN/out_ubsan.txt" | awk '{print $1}')

s0=$(sha256sum "$WORK_BIN/sab_O0.txt" | awk '{print $1}')
s2=$(sha256sum "$WORK_BIN/sab_O2.txt" | awk '{print $1}')
ss=$(sha256sum "$WORK_BIN/sab_ubsan.txt" | awk '{print $1}')

if [ "$h0" != "$h2" ] || [ "$h0" != "$hs" ]; then
    echo "ERROR: cert output mismatch across -O0 / -O2 / UBSan" >&2
    exit 1
fi
if [ "$s0" != "$s2" ] || [ "$s0" != "$ss" ]; then
    echo "ERROR: sabotage output mismatch across -O0 / -O2 / UBSan" >&2
    exit 1
fi

{
    echo "compiler=$(gcc --version | sed -n '1p')"
    echo "cflags=$CFLAGS_BASE"
    echo "libm_linked=0"
    echo "FMA=0"
    echo "-O0 == -O2 == UBSan (cert sha256=$h0)"
    echo "-O0 == -O2 == UBSan (sabotage sha256=$s0)"
    cat "$WORK_BIN/out_O2.txt"
    cat "$WORK_BIN/sab_O2.txt"
} > "$OUT_DIR/c99_cert.txt"
cp "$OUT_DIR/c99_cert.txt" "$DIR/c99_cert.log"

cat "$OUT_DIR/c99_cert.txt"
