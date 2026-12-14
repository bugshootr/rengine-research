# Instant handoff to COORDINATOR (6), 2026-12-14

## What is actually known
The exported previous chat COORDINATOR (6) records successful multi-call extraction and publication in user-selected Instant: P004 (75 targets, 389 references, 65 s visible worked time; truncation recovered), P005/P010 (166 targets in one subsequent response), P001 (96 targets, 61.07 s through validation, 71.01 s incl. save), and P002 (49 targets +23 context, 51.02 s through validation, 59.72 s incl. save). These are historical observations, not a controlled rerun. The earlier chat also had a mode-switch message with no execution, followed by a successful "continua" turn.

The new chat repeatedly terminated after one source retrieval or without any tool call while user reported Instant. The reduced P038 test terminated after page 1 despite explicit launch and two-page protocol. P038 has no candidate; do not report completion. The issue is observed in this conversation, not shown to be a universal Instant problem. No evidence identifies the underlying routing or tool loop cause; no account/model settings were changed. Do not spend more time on repeated prompt-only tests in this conversation unless specifically requested.

## Resume in the previously successful conversation
Return to COORDINATOR (6), select Instant, and give the following operational request:
"Continuă extracția V4 conform fluxului care a funcționat la P001 și P002. Citește instant-handoff-coordinator6.md. Procesează P008 integral, validează și salvează candidatul în GitHub în aceeași rundă. Dacă afișarea este trunchiată, recuperează segmentele lipsă și continuă. Raportează numai după salvare sau o eroare concretă."

Use the existing V4 append-only journal and frozen sources; no further optimization setup or separate noise triage. P008 was mechanically inspected in High without source text emitted: 75 targets, 7862 words, 1 context record, chunk lengths [9335,13980,11853,10241], blob 4a6cdc528f0d2b9582b42c1cbe1d5f9522ded2c1. Earlier source exposure in other contexts unknown. Read one chunk per bounded output, use actual header for validation and save once. If context length permits, combine only pages that fit reliably; retain all source information. Measure elapsed from first source retrieval through validation; save time separate. A successful turn in the prior conversation tests the practical workaround, not a controlled causal explanation.

## Authoritative journal as inspected
P001, P002, P003, P004, P005, P007, P010 exist: 538 candidate targets, 4399 remaining P targets, 868 deferred E text targets. P006 and P038 are unfinished and already partly exposed; salvage later without clean benchmark timing. P007 was extracted in High, not Instant; apply timing invalidation in instant-execution-recovery-v5.md. Preserve its immutable candidate, do not aggregate its time as Instant. All results remain candidates pending semantic audit. No production checkpoint updates.

## Limit
The prior chat cannot be switched to or executed by this tool. User must select the conversation and mode. No claim that returning to it has already fixed the issue. If it also fails, isolate a fresh dedicated extraction chat with the proven V4 instructions, rather than altering the semantic method or discarding information.
