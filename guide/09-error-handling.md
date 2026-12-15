# 9 · Error handling

**AI invoice processing** · [All steps](../LEARNING.md)

Distinguish a failed prediction from a failed connector.

## Build and verify

1. Use a Try scope for extraction and a failure scope on failure or timeout. Log the document ID and run ID in Intake Issue.
2. Route unreadable files to manual review. Check the invoice key before resubmitting a recovered run.

**Checkpoint** — A failed extraction should leave a visible issue and no invented totals.

---

[Previous](08-security-and-permissions.md) · [Next · Testing and validation](10-testing-and-validation.md)
