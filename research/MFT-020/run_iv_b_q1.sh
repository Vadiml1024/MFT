#!/usr/bin/env bash
# Three sequential, separately bounded numerical-only processes. No retries.
set -u
if [ "$#" -ne 4 ]; then
  echo 'usage: run_iv_b_q1.sh SOURCE_COMMIT MANIFEST_SHA256 PR50_ZIP OUTPUT_DIR' >&2
  exit 2
fi
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$4"
(set -o noclobber; printf '%s\n' "$1" > "$4/Q1-attempt.lock") || exit 2
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
printf 'A NOT_RUN\nB NOT_RUN\nC NOT_RUN\n' > "$4/stage-status.txt"
for stage in A B C; do
  timeout --signal=KILL 43s /usr/bin/time -v \
    python "$here/validate_iv_b_q1.py" --stage "$stage" --source-commit "$1" \
    --manifest-sha256 "$2" --archive-zip "$3" --output-dir "$4" \
    > "$4/$stage-stdout.log" 2> "$4/$stage-resource.log"
  code=$?
  printf '%s\n' "$code" > "$4/$stage-exit.txt"
  if [ "$code" -ne 0 ]; then
    sed -i "s/^$stage NOT_RUN$/$stage STOPPED_EXIT_$code/" "$4/stage-status.txt"
    cat "$4/stage-status.txt"
    exit "$code"
  fi
  sed -i "s/^$stage NOT_RUN$/$stage PASS_EXIT_0/" "$4/stage-status.txt"
done
cat "$4/stage-status.txt"
