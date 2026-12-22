# ENFS V3.0 Reproduction Guide

## Prerequisites

- Linux or WSL environment.
- ns-3.47 source tree.
- Supported C++ compiler, CMake and build dependencies.
- Python 3.
- NumPy and Matplotlib for generating plots.

The full ns-3 source tree is not bundled in this repository.

## Verify Repository Evidence

From the repository root:

    cd v3
    sha256sum -c SHA256SUMS
    cd ..

The portable checksum manifest verifies the exported V3
package. Older checksum files inside the preserved archives
may refer to their original development locations.

## Reproduce Final Experiments

From the repository root:

    bash v3/scripts/reproduce_final.sh /path/to/ns-3.47

The script installs the final source into an ns-3.47 scratch
directory, builds the simulator, and executes all 60 final
validation configurations.

It refuses to overwrite an existing different source file.

Results are saved under:

    ~/enfs-v3-reproduction/

The ENFS_OUTPUT_DIR environment variable can override the
default results location.

## Experimental Configurations

Three modes are evaluated:

- V2: quantitativeFeedback=false
- Periodic V3: quantitativeFeedback=true, feedback threshold 0
- Adaptive V3: quantitativeFeedback=true, feedback threshold 1

The prediction horizon is 50 ms and the startup EWMA factor
is 0.50 for the quantitative V3 configurations.

Random seeds are 106–110, with run number 1.

Each run uses 12 seconds of configured traffic duration,
with application goodput measured between seconds 1 and 12.

## Inspect Preserved Analysis

The final application goodput analysis is available in:

    v3/evidence/final-validation/final_seed_results.csv
    v3/evidence/final-validation/final_aggregate_summary.csv
    v3/evidence/final-validation/final_goodput_paired_statistics.csv

The robustness analysis is available in:

    v3/evidence/robustness-validation/

## Regenerate Preserved Research Figures

From the repository root:

    python3 v3/scripts/generate_final_plots.py

The plot script reads the archived statistical summaries.

It creates 11 figures in PNG and PDF formats.

## Reproducibility Limitations

Exact numerical or byte-level reproduction can depend on
the ns-3 version, compiler, build profile, operating system
and library versions.

The supplied reproduction script generates fresh raw
simulation evidence. The archived analysis tables and
figure script preserve the reported research results.

The reproduction script is syntax-checked. Independent
execution on a fresh installation is still recommended.
