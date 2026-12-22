# ENFS V3.0 — Predictive Adaptive Feedback Congestion Control

## Project Overview

Explicit Negative Feedback Signaling (ENFS) is an experimental
network congestion-control mechanism implemented using ns-3.47.

ENFS supplements TCP NewReno with router-originated explicit
feedback that adjusts application-level sender pacing.

Version 3 introduces quantitative rate recommendations,
queue growth prediction, and adaptive feedback transmission.

## Development Evolution

| Phase | Implementation |
|---|---|
| Control | TCP NewReno reference without ENFS feedback |
| V1 | Sequenced binary congestion and clear feedback |
| V2 | Temporal hysteresis for congestion confirmation |
| V3-A | Queue and traffic telemetry with quantitative rate control |
| V3-B | Bounded queue growth prediction |
| V3-C | Event-triggered transmission of rate recommendations |
| V3.0 | Selected controller with fixed-window application goodput measurement |

## Final Controller Configuration

| Parameter | Value |
|---|---:|
| Telemetry interval | 10 ms |
| Controller interval | 50 ms |
| Startup EWMA factor | 0.50 |
| Normal EWMA factor | 0.25 |
| Startup adaptation duration | 500 ms |
| Queue prediction horizon | 50 ms |
| Target utilization | 98% |
| Target queue drainage time | 6 ms |
| Utilization correction gain | 0.30 |
| Queue correction gain | 0.20 |
| Maximum rate increase per update | 5% |
| Maximum rate decrease per update | 15% |
| Feedback-change threshold | 1% |
| Maximum feedback refresh interval | 200 ms |
| Minimum application pacing rate | 0.5 Mbps |
| Maximum application pacing rate | 3 Mbps |

## Experimental Methodology

Development experiments used matched random seeds 101–105.

Robustness evaluation used previously unseen seeds 106–110
without further controller parameter tuning.

Each robustness scenario was evaluated using:

- V2 compatibility mode.
- V3 with periodic feedback.
- V3 with adaptive feedback.

| Scenario | Senders | Bottleneck capacity |
|---|---:|---:|
| Standard | 5 | 8 Mbps |
| Low load | 2 | 8 Mbps |
| Heavy load | 8 | 8 Mbps |
| Reduced capacity | 5 | 5 Mbps |

The robustness evaluation contains 60 simulations.

Another 60 simulations were performed using the final
instrumented source to measure application goodput and verify
telemetry equivalence.

These repeated simulations are measurement-validation runs,
not additional independent random trials.

## Final Results

All values below are five-seed means.

### Mean Packet Delay

| Scenario | V2 (ms) | Final V3 (ms) |
|---|---:|---:|
| Standard | 29.8822 | 19.8686 |
| Low load | 12.5182 | 12.5182 |
| Heavy load | 36.3668 | 21.7706 |
| Reduced capacity | 41.1510 | 23.1028 |

### FlowMonitor Recorded Lost Packets

| Scenario | V2 | Final V3 |
|---|---:|---:|
| Standard | 75.0 | 33.6 |
| Low load | 0.0 | 0.0 |
| Heavy load | 150.2 | 71.0 |
| Reduced capacity | 87.6 | 38.2 |

### Application Goodput

Application goodput measures TCP application payload delivered
during the fixed simulation interval from 1 to 12 seconds.
The cleanup interval is excluded.

| Scenario | V2 (Mbps) | Final V3 (Mbps) |
|---|---:|---:|
| Standard | 7.208524 | 6.902979 |
| Low load | 5.967757 | 5.967757 |
| Heavy load | 7.207898 | 6.908190 |
| Reduced capacity | 4.512018 | 4.317353 |

### Adaptive Feedback Reduction

The reference for these reductions is periodic V3 feedback,
not V2 feedback.

| Scenario | Feedback reduction |
|---|---:|
| Standard | 29.59% |
| Low load | 74.89% |
| Heavy load | 33.79% |
| Reduced capacity | 37.90% |

## Research Results and Observations

- Final V3 reduced mean packet delay by approximately 34–44%
  across the three tested congested scenarios.
- FlowMonitor recorded approximately 53–56% fewer lost packets
  in those scenarios.
- Low-load application goodput and delay remained unchanged.
- Adaptive feedback produced identical telemetry to periodic
  V3 in all 25 matched development and robustness trials.
- Application goodput was identical between periodic and
  adaptive V3 in the 20 matched robustness-validation trials.
- All 60 final instrumented simulations reproduced the
  corresponding robustness telemetry exactly.

## Important Trade-offs and Limitations

V3 is not superior to V2 in every metric.

- Application goodput is approximately 4.2% lower than V2
  in the tested congested scenarios.
- Sampled peak combined queue occupancy is higher in some
  scenarios.
- Explicit feedback remains more frequent than in V2.
- The controller operates at the application pacing layer,
  rather than modifying TCP's internal congestion window.
- The evaluated network uses a single bottleneck, TCP NewReno,
  and FqCoDel at the root queue discipline.
- Queue prediction is bounded linear extrapolation, not an
  artificial intelligence or machine learning model.
- The combined queue metric is sampled across two queue layers.
  It is not a direct measurement of end-to-end packet delay.
- FlowMonitor lost packets are not equivalent to application
  data loss.
- Five-seed statistical intervals are exploratory and are
  not adjusted for multiple comparisons.
- Wider topologies, mixed traffic, feedback loss and delay,
  dynamic bandwidth, and production deployment remain future
  research topics.

## Research Figures

### Mean Packet Delay

![Packet delay](plots/03_packet_delay.png)

### Packet Loss

![Packet loss](plots/04_packet_loss.png)

### Application Goodput

![Application goodput](plots/01_application_goodput.png)

### Feedback Reduction

![Feedback reduction](plots/11_feedback_reduction.png)

All 11 figures are available in PNG and PDF formats under
[plots/](plots/).

## Repository Contents

- [Simulation source code](src/)
- [Development checkpoints](checkpoints/)
- [Experimental evidence](evidence/)
- [Development history](docs/DEVELOPMENT_HISTORY.md)
- [Reproduction guide](docs/REPRODUCTION_GUIDE.md)
- [Reproduction and analysis scripts](scripts/)
- [Evidence integrity checksums](SHA256SUMS)

## Conclusion

ENFS V3.0 demonstrates a reproducible delay-loss-goodput
trade-off under the evaluated simulation conditions.

Quantitative feedback and bounded queue prediction reduce
persistent queue buildup. Adaptive feedback suppresses
redundant rate recommendations without observed performance
degradation in the matched experiments.

These findings support further research into explicit
feedback-based application pacing, but do not establish
universal superiority over existing congestion-control methods.
