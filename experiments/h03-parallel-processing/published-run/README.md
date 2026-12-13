# Published H03 benchmark artifacts

This directory is a verbatim publication of the existing offline benchmark state from `/tmp/h03-run`; no benchmark work was rerun for this publication.

- `run/`: worker JSON outputs, resolved claims, source IDs, pending/rejected records, dispatch plans, and reconciliation results.
- `checkpoint-002/`: preserved cumulative checkpoint 002, unchanged.
- `source-pack/`: original numbered evidence pack used by the workers, including source text, IDs, manifests, and resolver data.
- `pilot/`: offline dispatcher and reconciliation tool.

The recorded checkpoint metrics and timing measurements remain in `checkpoint-002/progress.json`. The reconciliation files distinguish mechanically accepted results from incomplete or rejected batches; semantic completeness remains unverified where indicated by those files.
