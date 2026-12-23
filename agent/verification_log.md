# Agent Verification Log (`agent/verification_log.md`)

## Claim-by-Claim Check (Grounded Run 1 vs. `outputs/`)
| Claim in Run 1 | Source File | Verified? |
|---|---|---|
| Tier-1 listings = 1,257; total orders = 480,255; mean = 382.0644; rating = 4.0872 | `outputs/part_a_results.txt` | Yes |
| North Indian = 97,609 total orders; Biryani = 590.3534 mean orders | `outputs/part_b_results.txt` | Yes |
| Mid (INR 300-599) = 433.1409 vs Premium = 325.3695 (Welch one-tailed significant) | `outputs/part_b_results.txt` | Yes |
| Best cell = Biryani | Mid at 627.2469 | `outputs/part_b_results.txt` | Yes |
| Base top 3: Biryani (0.8050), South Indian (0.3730), Mughlai (0.2326); 4th: Desserts (0.2063) | `outputs/part_c_scores.csv` | Yes |
| Only Biryani is stable in all four weightings | `outputs/part_c_results.txt` | Yes |
| Cause of Mid vs Premium gap labelled 'cause unknown' | Guardrail check | Yes |
| Currency written in INR (no `$`), no PII, no invented numbers | Guardrail check | Yes |

## Baseline vs. Grounded Comparison
- **Baseline (ungrounded):** Guessed Korean, Mexican, and Regional Indian (Malvani/Malabari) using generic market claims unrelated to the dataset.
- **Grounded Run 1:** Correctly recommended Biryani, South Indian (conditional), and Mughlai (conditional) with exact verified metrics from `outputs/` and flagged weight sensitivity.
