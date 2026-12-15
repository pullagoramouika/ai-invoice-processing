# 5 · Screen design

**AI invoice processing** · [All steps](../LEARNING.md)

A reviewer needs both the predicted values and the original document.

## Build and verify

1. In Invoice Lab create a blank canvas app. Add Invoices and Invoice Reviews. On Queue insert a gallery named QueueGallery with Items `Invoices`.
2. Add ReviewScreen with a display form bound to Invoices. Set Item to `QueueGallery.Selected`. Show amounts, rule notes and source URL.
3. Add an edit form ReviewForm bound to Invoice Reviews. Include Review Code, Invoice Code, Outcome and Notes. Add Open PDF and Save buttons.

**Checkpoint** — Selecting a row must show its corresponding invoice. Use only trusted private library links.

---

[Previous](04-database-design.md) · [Next · Power Fx formulas](06-power-fx-formulas.md)
