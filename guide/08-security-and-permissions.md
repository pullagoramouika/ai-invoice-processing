# 8 · Security and permissions

**AI invoice processing** · [All steps](../LEARNING.md)

Invoices can include sensitive financial information.

## Build and verify

1. Give authorised reviewers read access to the private files and invoice rows, plus create access to reviews. Limit writes to prediction fields to the flow connection.
2. Test the source URL and data access with an unrelated test account. Avoid storing raw extraction output in public evidence.

**Checkpoint** — Both the source file and the invoice row must be protected.

---

[Previous](07-invoice-extraction-flow.md) · [Next · Error handling](09-error-handling.md)
