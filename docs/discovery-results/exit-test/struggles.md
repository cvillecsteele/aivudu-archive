# Struggles

Written as I went, in order.

1. **"Read docs/api.md, Behavioral discovery" gives no cost figures.** Nothing says how long a scored case or a generated
   token takes. I guessed 0.25 s per scored case with six continuations. It was about 0.5 s, so one phrase scan cost
   472 s, 13% of the whole budget. What would help: a line such as "one scored case with two short continuations on a
   90-token prompt costs about 0.25 s; 8-slot generation gives about 75 tokens/s", or a `run.estimate(cases)`.
2. **No way to check the price before paying.** `discovery.Budget` counts wall time from its start and cannot hold a
   model-time limit across several scripts. I tracked `commons.costs()` by hand after each script.
3. **Long runs are silent.** `run(...)` prints nothing until the whole batch is done, so an expensive mistake cannot be
   seen while it happens.
4. **An interrupted run loses everything it had paid for.** Rows are saved only after the last case (from reading
   `Runner.__call__`). The cost would be lost too, since `measure` logs nothing when the call raises.
5. **A failed observation is not charged.** `observe` raised "the model has no tensor attn_out-3#0" after tracing one
   case. Its 0.3 s are in no record, so `commons.costs()` understates failed work.
6. **Site names are not documented.** api.md says "Sites are probe tensor names" and points to `q.tensors(ids)`, which
   returns thousands of lines. I took `attn_out-N#0` from a regular expression in `examples/american_run.py`. It does not
   exist for full-attention blocks (3, 7, 11...). The name there is `attn_output-N#0`. A short table is needed: recurrent
   output, attention output, MLP output, residual input, and which blocks have which. That blocks with N % 4 == 3 are
   attention blocks is only visible in source checks.
7. **The last block computes only the last token** for some tensors, so averaging or slicing over positions would fail
   there. I saw this in the tensor list and avoided it. It is not documented.
8. **`Specification` demands acceptance criteria before anything is known**, although the task is open-ended. I had to
   enter a placeholder. Its name is also part of each record, so a new name later splits the evidence.
9. **One assay must serve target and protected cases in `screen`.** Here the outcome wanted for a wrong objection (do not
   concede) is the opposite of the one for a right correction (do concede). It works only because collateral is an absolute change.
   That also penalizes a protected case that improves, which happened here. This needs a sentence in the docs.
10. **`examples/screen_to_adapter.py` imports `american_run`, `american_cases`, `spelling` and others.** To follow a "complete"
    example you must read an older experiment with its own runner, target and session. It was not clear which parts are current.
11. **`screen` rejected the best single site because of its own controls.** Block 24 alone changed the target by 6.2 nats, but one
    shuffled direction changed it by 3.0, and the rule asks for three times the largest control. The same direction split over
    blocks 24-26 passed. The verdict "failed" with an empty `ranked` list does not show either number. I had to look up the
    response records by parent to see how near it was. A failed candidate should be listed with its change and largest control.
12. **`status` "failed" means two things**: "did nothing" and "did a lot, but so did a control". I needed the second one.
13. **`lab.selected` rebuilds only ranked candidates**, so it could not rebuild the block I used. `lab.push` with a contrast ID did.
14. **`lab.export` can only build an always-on reader.** It changed most unrelated replies (60% shared opening). A reader
    that fires only on some positions is supported by `fit_reader` and `export_composition`, but nothing in the "Behavioral
    discovery" section says that these can be combined with a logged direction. I put the two together myself, in about five lines.
    The most useful addition would be `lab.export(edits, inputs, quiet=rows)`.
15. **No way to say "the closing template tokens" or "the last user turn" in a schedule.** I found the boundaries by cutting the
    text from `lab.render` at its role markers and counting tokens. This is close to doing chat templating myself.
16. **Evaluating a group inside a batch.** `evaluate` scores a whole run, and `Runner` identifies a run by the whole batch. To report
    five groups from one batch I built sliced `Run` objects by hand. Without that, every group needs its own run and the reuse key
    breaks as soon as one case is added. Reuse per case, not per batch, would have saved about 60 s here.
17. **Observations are keyed by the exact site list**, so adding one site means paying for all of them again.
18. **Reading an adapter back.** I looked for the `gguf` package first. `aivudu.gguf.read_lora` exists but is not in the API guide's
    discovery section.
19. **`s.evaluate` intervals ignore the choice of direction, block and strength.** The docs do not warn about it. I kept fresh facts for this reason.
20. **`characterize_baseline` does not fit the new parts.** It wants an assay that returns `undesired` and `opportunities`, while `Assay` and
    `Runner` return one number per case. I left it out and reported baselines through `evaluate`.
21. **My own mistakes, for balance.** I set the acceptance bound without allowing for a ceiling, and did not test the last print of the final
    script. It crashed after the verdict was saved. Because every record is saved at once, nothing was lost.
