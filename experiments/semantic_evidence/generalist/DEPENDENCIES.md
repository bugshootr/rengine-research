# Dependencies, routing and approval status

Each framework uses its own CPython 3.13 environment. The build plan is binary wheels only, pinned by SHA-256 and resolved separately for Linux x86-64 and Windows x64. No extras other than LangExtract's OpenAI provider. Registry metadata resolution is distinct from downloading and installing wheels. Present the full transitive pins and wheel hashes for approval before installation.

| Arm | Exact top-level requirement | Findings and runtime checks |
| --- | --- | --- |
| A | CPython 3.13 standard library, existing llama.cpp b13171, selected verified GGUF | Reuse the checked CPU runtime. Test the tokenizer, chat template, context use and structured response support for the supplied checkpoint. |
| B | langextract[openai]==1.7.2 | Python ≥3.10, Apache-2.0. The optional OpenAI provider accepts base_url. The core manifest includes Google GenAI and cloud storage alongside local libraries. Keep them out of the code path. One worker, one document at a time, no URL input or fetching. Compare quote alignments with original body offsets. |
| C | contextgem==1.7.0 | Python ≥3.11,<3.15, Apache-2.0. Source pins LiteLLM 1.110.3, OpenAI 3.58.0 and genai-prices 0.2.5. Uses wtpsplit-lite and language data. Use explicit local routing and typed concepts. Audit segmentation assets, reference emission and cost/telemetry behavior. Cached or bundled segmenter only until any separate asset is approved. |
| D | docetl==0.3.0 | Python ≥3.10, MIT. Core requires LiteLLM ≥1.112.0 and OpenAI Agents with LiteLLM, plus scientific and cloud packages. This LiteLLM requirement conflicts with C's pin, so the two cannot share an unchanged environment. Use static map and local input, with optimizer, agents, filters, web tools, retries and embedding lookups disabled. Verify the base URL reaches the local backend. |
| E | Existing Codex CLI 0.172.0-alpha.2 | Official CLI supports ChatGPT sign-in, non-interactive execution, read-only sandbox, JSONL usage events and final JSON Schema. Account plan, workspace policy and remaining included quota have not been verified. |

Primary sources and inspected Git blobs.

- [LangExtract manifest](https://github.com/google/langextract/blob/HEAD/pyproject.toml) at blob 1258200eb65ad58b8b3bd8043169bd7e4e0d6672 and [OpenAI provider](https://github.com/google/langextract/blob/HEAD/langextract/providers/openai.py) at blob cee1a51da6dfbbb72f6f47323d3b73acc884a162.
- [ContextGem manifest](https://github.com/shcherbak-ai/contextgem/blob/HEAD/pyproject.toml) at blob 5c4f2530dcb6fe382d32f1e2cda3ad87a8b032e6 and [PyPI release](https://pypi.org/project/contextgem/1.7.0/).
- [DocETL manifest](https://github.com/ucbepic/docetl/blob/HEAD/pyproject.toml) at blob 74646613ddd5fb2557cb91b2abd9b762b918f4cf, [map documentation](https://ucbepic.github.io/docetl/operators/map/) and [LiteLLM local OpenAI-compatible configuration](https://docs.litellm.ai/docs/providers/openai_compatible).
- [Codex authentication](https://developers.openai.com/codex/auth), [non-interactive execution](https://developers.openai.com/codex/noninteractive), [model selection](https://developers.openai.com/codex/models) and [included usage and credits](https://developers.openai.com/codex/pricing).

## Current approval boundaries

- **A** is authorized on the previously used 12 development records after the owner supplies the exact verified Qwen3.5-4B Q4_K_M GGUF. Cap the pilot at 36 requests and run strictly offline using existing llama.cpp b13171. The owner did not authorize a new download path.
- **B–D** metadata resolution is authorized only through the existing HANDOFF filter. The selected cloud environment has no listener at 127.0.0.1:5180. Hold registry resolution until that route becomes available. Package installation and framework execution require a reviewed lock and separate approval.
- **E** has conditional approval for up to three development requests, one separately approved de-identified excerpt per request. GPT-6.2 Sol with low reasoning effort if offered and approved in that workspace. An allowed route, approved text and included-only billing are outstanding. No Platform API key, purchased credits or pay-as-you-go. The CLI has no verified hard cap on charged tokens. Bound requests, stop on a limit/billing signal or unapproved tool event, and do not retry or fall back. Record reported usage and keep this hosted pilot separate from A–D.

The repository's HANDOFF filter rules continue to apply. The previous narrow exception applied to prior approved downloads. This preparation used existing GitHub access and public documentation and model-pointer metadata. No registry resolution, package install, binary download, hosted quota or credential changes occurred. For local inference constrain model and wrapper processes to localhost, remove external provider credentials from those processes, use a throwaway loopback token and stop on unexplained destinations.
