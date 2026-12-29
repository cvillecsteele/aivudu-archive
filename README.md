# Aivudu research archive

This repository preserves the measurements behind the Aivudu research reports. The **snapshot-2026-12-29** tag identifies the first public evidence set, drawn from the 1,053 result files in the original project at `d5aa002`. The original commit identifiers in the records refer to that earlier project. They are provenance and do not resolve in these new repositories.

## Verify the snapshot

Run from the repository root with Python 3.11 or later. No model or third-party package is needed.

```bash
python3 verify.py
```

[SHA256SUMS](SHA256SUMS) covers every file under `docs/`. The verifier checks for missing, changed and unexpected files. Keep each inventory with its numerical artifacts. Some studies intentionally repeat identical arrays so that each snapshot can be loaded independently.

## Find a study

| Study | Where to start |
|---|---|
| [Behavioral discovery](docs/discovery-results/) | [Spelling evidence](docs/discovery-results/commons/inventory.json), [independent investigation](docs/discovery-results/exit-test/report.md) and [follow-up predictions](docs/discovery-results/exit-test/followup/PREDICTIONS.md) |
| [Recurrent memory](docs/latch-results/) | [Frozen results](docs/latch-results/results.json) and [transplant trials](docs/latch-results/trials.jsonl) |
| [Conditional writes](docs/composition-results/) | [Clean confirmation](docs/composition-results/clean/summary.json) and [unrelated generations](docs/composition-results/clean/native.jsonl) |
| [Resources](docs/resource-results/) | [Allocation inventory](docs/resource-results/inventory/inventory.json) and [cost comparison](docs/resource-results/comparison.json) |
| [Dynamics](docs/dynamics-results/) | [Run summary](docs/dynamics-results/summary.json) and [extended inventory](docs/dynamics-results/inventory/inventory.json) |
| [Reasoning governor](docs/governor-results/) | [Pilot results](docs/governor-results/results.json) and [paired trials](docs/governor-results/trials.jsonl) |
| [Capacity](docs/capacity-results/) | [Protected synthesis comparison](docs/capacity-results/summary.json) |
| [Interference](docs/spectrum-results/) | [Holdout trials](docs/spectrum-results/holdout.jsonl) |

## Scope and provenance

Use the companion [aivudu-research](https://github.com/cvillecsteele/aivudu-research) checkout for interpretation and reproduction. Its `prepare.py` assembles this archive with the matching [toolkit](https://github.com/cvillecsteele/aivudu) checkout. The toolkit has small copies of selected inputs for its own offline examples.

The archive contains only the originally committed results. Raw local captures, private transcripts, base models and uncommitted builds remain outside this release. Some records reference those inputs. Adapter files are experimental artifacts specific to the recorded checkpoint. Historical scripts, labels, raw replies and prompts retain their original wording, including profanity and distressing content in the persona study. Archived script snapshots may use earlier module names.

Two console logs in the exit test had local account or path information removed. [Redaction records](redactions.json) retain the prior and public file hashes. The exit-test manifest reflects the sanitized log hashes. Measurements, verdicts, model identifiers and adapter bytes are unchanged.

Use a new version for subsequent evidence. Retain failed and inconclusive results with their controls and scope.

## Reuse and citation

The evidence stays under `docs/*-results/`. Archived scripts, including `*.py.txt` and patches, count as software. Use the snapshot, study and file digest to identify a measurement precisely.

| Material | Terms |
|---|---|
| Original software and code examples | [Apache-2.0](LICENSE) |
| Original documentation, reports and figures | [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Credit Aivudu Project and any named authors, link the source and license, and indicate changes. |
| Original measurements and evidence metadata, including scores, counts and trial settings | [CC0 1.0](LICENSES/CC0-1.0.txt). Citation is appreciated and optional. |

The Qwen4 studies used [Qwen4-35B-A3B-Unbound by nokeep](https://nokeep.ai), derived from [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) by Alibaba Cloud. See the [upstream notice](LICENSES/Qwen4-Unbound-NOTICE.txt) and [model provenance](MODEL_PROVENANCE.md) for redistribution and attribution requirements.

The CC0 dedication excludes model parameters, adapters, traces, generated replies and token sequences. Third-party rights remain with their respective holders.

[Privacy and safe sharing](PRIVACY.md) · [Citation metadata](CITATION.cff) · [Attribution notices](NOTICE) · [Contributing and verification](CONTRIBUTING.md)
