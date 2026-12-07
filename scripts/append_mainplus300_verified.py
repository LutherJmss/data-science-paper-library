"""Historical +300 appender; disabled to enforce shared hard eligibility gates.

Do not run against the current corpus. New candidates must be human-reviewed and
pass through make_reviewed_batch.py, verify_expand_batch.py and
append_expand_batch.py. Citation counts are metadata only, never a gate.
"""
raise SystemExit("Historical appender disabled; use the reviewed-batch pipeline.")
