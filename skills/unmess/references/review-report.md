# Review and handoff

For an audit, write each actionable finding with its location, observable consequence, and a focused next change. Put findings that can corrupt data or change public behavior first. Mention uncertainty when a caller or runtime path is unavailable.

For an edit, use this short handoff:

- **Behavior checked** — Which entry points and edge cases were exercised.
- **Changes** — What changed and the reason, with file or symbol references.
- **Verification** — Exact commands and results, including baseline failures that persist.
- **Open findings** — Items that remain relevant to the requested scope and evidence needed to resolve them.

Example finding:

> `checkout.py::place_order` sends the receipt before it stores the order. If saving fails, a retry can send another receipt. Trace the transaction and any existing idempotency key before moving the send.
