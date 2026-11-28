# Lab 13 - Explicit Waits Experiment

Artificial API delay: 1 second
Fixed sleep duration: 0.2 seconds
Explicit wait timeout: 10 seconds

| Trial | Fixed Sleep | Explicit Wait |
|---|---|---|
| 1 | FAIL | PASS |
| 2 | FAIL | PASS |
| 3 | FAIL | PASS |
| 4 | FAIL | PASS |
| 5 | FAIL | PASS |

Fixed Sleep: 0/5 passed
Explicit Wait: 5/5 passed

Explicit waits synchronize tests with actual UI updates.