# 2 · Business requirements

**AI invoice processing** · [All steps](../LEARNING.md)

A confident prediction can still be wrong.

## Build and verify

1. Use a sample threshold of 0.90 for vendor, invoice ID and total. Missing scores require review.
2. Require INR, positive total and subtotal plus tax equal to total for this simple format. Route other formats to exceptions.

**Checkpoint** — Ready means ready for a person to inspect. It does not authorise payment.

---

[Previous](01-project-overview.md) · [Next · Environment setup](03-environment-setup.md)
