"""Negative control: the second merge record loses its operation id.

Run it with:

    python -m pytest tests/test_events.py -q -p tests.mutation.drop_merge_operation

Both merge assertions must then fail, which proves the shared-operation check
is not vacuous. This plugin is never imported by the normal suite.
"""

from __future__ import annotations

from app import events

_STATE = {"merge_calls": 0}


def pytest_configure(config):
    original = events.history.record_change

    def patched(*args, **kwargs):
        if kwargs.get("reason") == events.REASON_CONTACT_MERGE:
            _STATE["merge_calls"] += 1
            if _STATE["merge_calls"] % 2 == 0:
                kwargs["operation_id"] = None
        return original(*args, **kwargs)

    events.history.record_change = patched
    print("MUTATION ACTIVE: every second merge record drops its operation_id")
