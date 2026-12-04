# Problem 1 — High-Precision Bond Pricing Engine

**Candidate Name:** [HARIHARAN B]  
**Institution & Roll Identifier:** [Anna University, College of Engineering Guindy| 2023103704]  
**GitHub Repository Link:** [https://github.com/Hariharan0607/QuantBond]  
**Target Commit Hash:** [6f6caa867ab0c0f9e9d3df3bb6660fe8d9732c71]

## 1. Problem Definition
Build a deterministic engine that ingests bond terms and market inputs, generates contractual cash flows, applies day-count conventions, calculates present value and yield, and estimates demand sensitivity to price.

## 2. Solution Approach with Use Case
The user supplies a bond term sheet and market yield. The engine validates inputs, generates coupon dates, calculates accrued interest, discounts future cash flows, and returns clean and dirty prices. The demand module applies a constant-elasticity model when base demand, base price, and elasticity are supplied.

## 3. User Interface
The reference implementation provides a CLI and optional REST API. `/price` returns price components; `/yield` solves yield from a clean price.

## 4. System Architecture & Technical Approach
Modules separate models, conventions, pricing, market ingestion, orchestration, CLI, and API. Decimal arithmetic is used for financial amounts. Yield is solved using bracketed bisection. Present value is the sum of discounted contractual payments.

## 5. Invariants, Concurrency & Edge Conditions
Validation rejects invalid dates, unsupported frequencies, non-positive face values, and yields at or below the periodic compounding boundary. Tests cover price-component reconciliation, monotonic price/yield behavior, schedule ordering, day-count arithmetic, and yield-price inversion.

## 6. Empirical Benchmarks & Performance Metrics
Run `python -m pytest` and record actual results. Benchmark representative CSV workloads on the target machine. Do not report unmeasured latency or throughput.

## 7. Trade-Off Analysis & Scalability Limits
Decimal arithmetic prioritizes reproducibility over raw throughput. Bisection is robust but requires repeated price evaluations. For larger workloads, profile first, then consider process-level parallelism for independent bonds, cached schedules, and curve-based discounting. Preserve deterministic rounding and regression tests.

## 8. AI Assistance Audit Log
**Tools used:** [List tools actually used.]  
Document a real example of flawed generated logic, its failing test, diagnosis, and fix. Do not claim an issue that did not occur.
