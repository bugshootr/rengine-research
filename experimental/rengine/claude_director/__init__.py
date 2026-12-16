"""EXPERIMENTAL: collection runs directed by Claude from a session on the owner's PC.

executor.py  run state, selection, quotas, audit gate and FTS5 index (offline reference v2)
live.py      real providers and extraction from the existing engine, bookmarklet and Reddrix imports
cli.py       the commands the director runs (python -m rengine.claude_director --help)

No model is called from here. The director is the Claude session that runs the commands.
"""
