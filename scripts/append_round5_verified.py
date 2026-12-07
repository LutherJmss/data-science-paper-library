"""Historical round-five appender; disabled to enforce shared hard eligibility gates.

Do not run against the current corpus. New batches must pass through
make_reviewed_batch.py, verify_expand_batch.py and append_expand_batch.py.
"""
raise SystemExit("Historical appender disabled; use the reviewed-batch pipeline.")
