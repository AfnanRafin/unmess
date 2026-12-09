# Try Unmess on a shipping rule

Give the assistant this Python snippet and ask it to remove duplication while preserving both entry points and all return values.

```python
def web_shipping(subtotal, member):
    if subtotal >= 50 or member:
        return 0
    return 5


def phone_shipping(subtotal, member):
    if member:
        return 0
    if subtotal >= 50:
        return 0
    return 5
```

A focused result keeps both functions callable and puts the shared rule in one place. Verify both entry points with a member below the threshold and a nonmember just below, at, and above it. Real repositories may also have callers that depend on return types or validation order, so trace those before consolidating.

See the runnable [before](shipping_before.py) and [after](shipping_after.py) files. Run the test suite from the repository root to check both entry points against the same boundary cases.
