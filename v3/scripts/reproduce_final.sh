#!/usr/bin/env bash

set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage: $0 /path/to/ns-3.47"
    exit 1
fi

NS3_DIR="$(realpath "$1")"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
V3_DIR="$(dirname "$SCRIPT_DIR")"

if [[ ! -x "$NS3_DIR/ns3" ]]; then
    echo "ERROR: ns-3 launcher not found."
    exit 1
fi

TARGET_DIR="$NS3_DIR/scratch/enfs-feedback-v3-final"
SOURCE="$V3_DIR/src/enfs-feedback-v3-final.cc"
DEST="$TARGET_DIR/enfs-feedback-v3-final.cc"

mkdir -p "$TARGET_DIR"

if [[ -f "$DEST" ]]; then

    if ! cmp -s "$SOURCE" "$DEST"; then
        echo "ERROR: An existing different source was found."
        echo "It has not been overwritten."
        exit 1
    fi

else
    cp "$SOURCE" "$DEST"
fi

cd "$NS3_DIR"

if [[ ! -d cmake-cache ]]; then
    ./ns3 configure
fi

cmake --build cmake-cache --target help \
  | grep -F 'scratch_enfs-feedback-v3-final_enfs-feedback-v3-final'

cmake --build cmake-cache \
    --target scratch_enfs-feedback-v3-final_enfs-feedback-v3-final \
    -j2

EXE="${ENFS_EXE:-$NS3_DIR/build/scratch/enfs-feedback-v3-final/ns3.47-enfs-feedback-v3-final-default}"

if [[ ! -x "$EXE" ]]; then
    echo "ERROR: Expected executable not found."
    echo "Set ENFS_EXE if using another build profile."
    exit 1
fi

EXE="$(realpath "$EXE")"

export LD_LIBRARY_PATH="$NS3_DIR/build/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"

OUTPUT_BASE="${ENFS_OUTPUT_DIR:-$HOME/enfs-v3-reproduction}"

mkdir -p "$OUTPUT_BASE"

OUT="$(mktemp -d "$OUTPUT_BASE/experiment-XXXXXX")"

completed=0

for scenario in standard low-load heavy-load reduced-capacity; do

    case "$scenario" in
        standard) SENDERS=5; CAPACITY=8 ;;
        low-load) SENDERS=2; CAPACITY=8 ;;
        heavy-load) SENDERS=8; CAPACITY=8 ;;
        reduced-capacity) SENDERS=5; CAPACITY=5 ;;
    esac

    for seed in 106 107 108 109 110; do

        for mode in v2 v3-periodic v3-adaptive; do

            case "$mode" in
                v2) QUANT=false; THRESHOLD=0 ;;
                v3-periodic) QUANT=true; THRESHOLD=0 ;;
                v3-adaptive) QUANT=true; THRESHOLD=1 ;;
            esac

            DIR="$OUT/$scenario/seed$seed/$mode"

            mkdir -p "$DIR"

            (
                cd "$DIR"

                "$EXE" \
                    --numberOfSenders="$SENDERS" \
                    --bottleneckMbps="$CAPACITY" \
                    --simulationTime=12 \
                    --startOffsetMs=50 \
                    --seed="$seed" \
                    --run=1 \
                    --jitterMin=0.90 \
                    --jitterMax=1.10 \
                    --recoveryMbps=0.25 \
                    --persistenceMs=50 \
                    --quantitativeFeedback="$QUANT" \
                    --v3StartupAlpha=0.50 \
                    --v3PredictionMs=50 \
                    --v3FeedbackThresholdPct="$THRESHOLD" \
                    > run.log 2>&1
            )

            completed=$((completed+1))

            echo "Completed $completed/60: $scenario $seed $mode"

        done

    done

done

echo "All final simulations completed."
echo "Results saved in: $OUT"
