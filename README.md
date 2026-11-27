# Diné Philosophy · Six-Week Student Research Engine

A console simulation ([app.py](app.py)) and self-contained interactive browser demo ([index.html](index.html)) modeling a 6-week academic research journey through the four pillars of Diné cyclical learning philosophy.

## Files

- **`app.py`** — Python console simulation (`StudentResearchJourney`) that runs the 6-week cycle in the terminal.
- **`index.html`** — Single-file, offline-ready web dashboard that ports `app.py` to JavaScript with an animated four-direction wheel, readiness meter, weekly pause summaries, verbatim console transcript, and final assessment modal.
- **`README.md`** — This documentation.

---

## The Four-Direction Cycle

Each week executes one full cycle in order (`for week in range(1, 7)`), exiting early if `accumulated_knowledge >= target_readiness`:

| Direction | Pillar | Python Method | JS Method | Produces |
|---|---|---|---|---|
| East | Nitsáhákees (Thinking) | `_nitsahakees_thinking` | `thinking` | Central research question + 3 focus areas |
| South | Nahat'á (Planning) | `_nahata_planning` | `planning` | 3 tasks with random target point values |
| West | Iiná (Doing) | `_iina_implementing` | `implementing` | Weekly knowledge gain across the 3 tasks |
| North | Siihasin (Reflection) | `_siihasin_reflection` | `reflection` | Updated score, gap carried forward, and readiness check |

### Weekly Themes

1. Literature Review & Problem Framing
2. Theoretical Framework & Hypothesis Generation
3. Data Collection & Empirical Investigation
4. Data Analysis & Results Interpretation
5. Addressing Knowledge Gaps & Peer Critique
6. Synthesis, Argument Construction & Outline Finalization

### State & Feedback Loop

- **`accumulated_knowledge`** — Running total of knowledge points across completed weeks.
- **`knowledge_gaps`** — Stack of gaps recorded during North/Reflection when readiness is not yet met; the next week's East/Thinking phase reads the latest gap to frame its central inquiry.
- **`weekly_insights`** — One reflection summary per completed week, shown in the final report.
- **`ready_to_write`** — Set to `True` once `accumulated_knowledge >= target_readiness`, ending the loop early.

### Scoring Math

- **Estimated task value:** `U(4.5, 7.5)` per task, 3 tasks per week.
- **Comprehension factor:** `0.80 + 0.03 * week` (`0.83` in Week 1 up to `0.98` in Week 6).
- **Actual task gain:** `estimated_knowledge_val * comprehension_factor * U(0.75, 1.25)`.
- **RNG:** Unseeded in both `app.py` and `index.html`, so identical inputs can produce different outcomes across runs.

---

## Using the Demo

Serve the folder locally and open `http://localhost:8000` in your browser (or open `index.html` directly):

```bash
python3 -m http.server 8000
```

Runs the default demonstration (`Aria Begay`, `"Microgrid Resiliency in Rural Southwestern Communities"`, `target_readiness=90.0`) and prints the phase-by-phase transcript plus the `6-WEEK RESEARCH KNOWLEDGE SUMMARY REPORT`.

### Controls & UI

- **Inputs:** Student name, paper topic, target readiness slider (`40`–`140`, step `5`, default `90`), and pace selector (`Instant`, `Fast`, `Normal`, `Slow`).
- **Actions:**
  - **Start journey** — Runs one week at a time, pausing after each incomplete week.
  - **Run to end** — Runs continuously through all remaining weeks until readiness is reached or Week 6 completes.
  - **Reset** — Clears the transcript, wheel, meter, and week chips back to idle.
  - **How it works** — Opens the model summary modal.
- **Pause strip:** After each incomplete week in step mode, displays the week's gain, cumulative total, readiness tier (`Foundational`, `Developing`, `Consolidating`, `Approaching threshold`, or `Hózhó — ready`), carried-forward gap, and **Resume ▸**.
- **Console transcript & Final assessment:** Displays the verbatim `app.py` output (including ASCII banners) and opens the summary report modal when the journey finishes.
