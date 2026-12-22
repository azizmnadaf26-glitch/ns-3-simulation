# ENFS Project — Development Phases

## Phase 1 — Literature Review and Baseline

Studied implicit and explicit congestion feedback mechanisms,
TCP congestion control and queue-management approaches.

Established a reproducible ns-3.47 simulation environment.

Implemented TCP NewReno reference traffic and collected
throughput, packet delay, queue occupancy and packet loss.

## Phase 2 — Explicit Binary Feedback

Implemented ENFS V1 with router-originated UDP messages.

The congestion message reduces application pacing.
The clear message allows controlled rate recovery.

Added feedback sequence numbers and stale-message diagnostics.

## Phase 3 — Temporal Hysteresis

Implemented ENFS V2 with sustained congestion and clear
threshold confirmation.

Added configurable persistence intervals.

Evaluated matched random seeds and preserved source code,
logs, statistical summaries and comparison plots.

## Phase 4 — Network Telemetry

Created a measurement-only V3-A checkpoint.

Instrumented both the bottleneck device queue and its root
queue discipline.

Measured queue occupancy, attempted arrival rates,
completed link transmission rates and traced drops.

The seed-101 reference showed that the device queue was
full in 86.82% of active-period samples, while the root
FqCoDel queue discipline accounted for 75 traced drops.

Verified that telemetry instrumentation preserved V2 behavior.

Evidence: ../evidence/telemetry-validation/

## Phase 5 — Quantitative Feedback

Replaced binary feedback in quantitative mode with versioned,
sequenced and timestamped absolute rate recommendations.

Implemented an EWMA-based controller that uses measured
traffic arrival rates and combined queue occupancy.

Retained V2 compatibility mode for controlled comparisons.

Initial experiments showed lower delay and packet loss,
but a reduction in throughput and startup utilization.

Evidence: ../evidence/controller-validation/

## Phase 6 — Startup Optimization

Investigated startup smoothing factors 0.25, 0.50 and 0.75.

Selected 0.50 for the initial controller epochs based on
five-seed development results.

The selected configuration improved the overall balance
between mean delay, queue occupancy and recorded packet loss.

Evidence:
- ../evidence/startup-sweep/
- ../evidence/startup-multiseed/

## Phase 7 — Predictive Congestion Control

Implemented V3-B using the estimated growth rate of the
smoothed combined queue.

Bounded the extrapolated queue correction.

Evaluated prediction horizons of 0, 25, 50 and 100 ms.

Selected 50 ms as a conservative development configuration
with a favorable delay, throughput and loss trade-off.

A zero prediction horizon reproduced the optimized V3-A
telemetry.

Evidence: ../evidence/prediction-sweep/

## Phase 8 — Adaptive Feedback Transmission

Implemented V3-C with feedback transmission triggered by
significant changes relative to the last advertised rate.

Added a maximum refresh interval of 200 ms.

Evaluated feedback thresholds of 0, 1, 2 and 5 percent.

Selected 1 percent because it preserved the reported
performance of periodic V3 while reducing feedback traffic.

Higher thresholds reduced more feedback traffic but
introduced measurable performance trade-offs.

Evidence: ../evidence/feedback-sweep/

## Phase 9 — Robustness Evaluation

Froze the selected controller parameters.

Evaluated seeds 106–110, which were not used for tuning.

Tested standard, low-load, heavy-load and reduced-capacity
network configurations.

Completed 60 simulations across V2, periodic V3 and
adaptive V3.

Preserved per-seed statistics, aggregate summaries and
exploratory paired confidence intervals.

Evidence: ../evidence/robustness-validation/

## Phase 10 — Final Application Goodput Validation

Instrumented the final V3.0 source to measure application
payload delivery using PacketSink.

Used the fixed measurement interval from 1 to 12 seconds.

Repeated the 60 robustness simulations.

All 60 telemetry files matched their corresponding
robustness reference files exactly.

Application goodput analysis confirmed that final V3
reduces delay and recorded packet loss at the cost of
approximately 4.2 percent goodput under congestion.

Evidence: ../evidence/final-validation/

## Phase 11 — Research Evidence Preservation

Preserved all main controller implementations, development
checkpoints, raw logs, telemetry CSVs, FlowMonitor XML files,
statistical result tables and research figures.

Prepared reproduction and analysis scripts.

Generated relative-path SHA-256 checksums for integrity
verification of the repository evidence.

The experiment archive includes exploratory runs,
parameter sweeps, matched controls and repeated measurement
validation. These must not be counted as independent trials.
