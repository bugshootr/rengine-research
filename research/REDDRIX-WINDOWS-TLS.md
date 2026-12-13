# Reddrix: Windows TLS verification behind the local filter

Date: 2026-12-13. Status: owner-reported successful fix on melody_reddit.py; H03 fix prepared, live retest not yet confirmed.

## Incident

On Windows, Python 3.13 with Reddrix 1.2.20 and wreq 0.13.1 stopped during H03 query 2 of 11 with `CERTIFICATE_VERIFY_FAILED`, alongside `ConnectionResetError` and `DecodingError`. The traceback identified the local filter endpoint `127.0.0.1:5180`. The first query completed; the incremental output contained 1,509 unique records (66 posts, 1,443 comments, including 129 comments whose parent was missing). These are raw candidates, not validated findings.

The owner supplied a prior changelog and working source for `C:\research-pipeline\melody_reddit.py` version `2026-12-13.1`. According to that source, the local proxy re-signs TLS using a certificate trusted by Windows but not Python's CA bundle. Python's SSL integration and the Rust-backed wreq transport require separate trust configuration. The precise cause of the H03 connection resets was not independently established.

## Remediation

Apply the following initialization before making any authorized network requests. This is the relevant code from the owner-provided working script, not a new TLS bypass. Use the existing approved proxy and preserve verification.

```python
import os
from pip._vendor import truststore
truststore.inject_into_ssl()
os.environ.setdefault('HTTP_PROXY', 'http://127.0.0.1:5180')
os.environ.setdefault('HTTPS_PROXY', 'http://127.0.0.1:5180')
os.environ.setdefault('NO_PROXY', 'localhost,127.0.0.1,::1')

import ssl
from functools import partial
import reddrix.reddrix as reddrix_core
from wreq.tls import CertStore

windows_roots = [cert for cert, encoding, _ in ssl.enum_certificates('ROOT')
                 if encoding == 'x509_asn']
reddrix_core.Client = partial(reddrix_core.Client,
                              tls_verify=CertStore(der_certs=windows_roots))
```

Operational notes: `setdefault` does not replace existing proxy variables; verify that effective network configuration still uses the required local filter. `pip._vendor` is a private bundled API and `reddrix_core.Client` is an implementation detail; retest compatibility after upgrades. Use only roots already trusted by the Windows store. Never disable verification, install unverified roots, change the filter, or bypass it. This note does not authorize direct retrieval, stealth, anti-bot circumvention, or override HANDOFF.md access restrictions. Apply the TLS setup only to authorized operations.

## Evidence and status

- Owner-supplied changelog reports a completed melody run: 157 posts, 3,383 comments, 323.8 seconds. Reported SHA-256 for `melody_reddit.py`: `7bd406aea01c06b1b4df33f455bb5c3951fea8b13161df082642c4be8edc8184`.
- Reported previous version: `archive/melody_reddit.2026-12-13.orig.py`, SHA-256 `5fdbb6952f0d63d1ebecd4564b345f0e936d2cd8bec57066bce8206a41269690`.
- H03 corrected local filename: `reddrix_h03_collect_tls.py`. Existing checkpoint and JSONL output should be retained; the H03 live retest has not been reported. No H03 completion or independently verified Windows test is claimed.
- If TLS still fails, stop and inspect the approved proxy/certificate configuration. Do not retry via an alternate access route or relax verification.

Scope: troubleshooting documentation only; no changes to validated or experimental engine code, frozen comparison arms, or access policy.
