# 10 · Testing and validation

**AI invoice processing** · [All steps](../LEARNING.md)

Check model output against known input.

## Build and verify

1. Compare INV-7 against 1000 + 180 = 1180. Record each predicted field and score.
2. In a test copy replace one confidence with 0.89 and then 0.90. Only the first fails that threshold. Try 1179.99 as the total.
3. Upload another copy under a different file name and submit a review in the app.

**Checkpoint** — Expect one invoice per business key. Check the review record and final status independently.

---

[Previous](09-error-handling.md) · [Next · Deployment](11-deployment.md)
