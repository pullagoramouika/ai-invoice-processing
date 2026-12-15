# 7 · Invoice extraction flow

**AI invoice processing** · [All steps](../LEARNING.md)

AI Builder supplies values that the flow checks before insertion.

## Build and verify

1. In Power Automate create an automated flow on SharePoint When a file is created (properties only). Select InvoiceInbox. Get file content using Identifier.
2. Add AI Builder → Extract information from invoices. Supply File Content. Upload the practice PDF and inspect the prediction outputs in run history.
3. Map Example Stationery to V01. Trim and uppercase the invoice ID. Missing identity goes to Intake Issue. Use the original file link for Source URL. Use a stable Invoice Code such as V01-INV-7.
4. Check all three confidence scores against 0.90. Compare monetary values rounded to two decimal places. Store failed checks in Rule Notes. Set Review State to Exception or Ready and add a Dataverse row.
5. Trigger a second flow on added Invoice Reviews. Look up the invoice by its unique practice code, require exactly one match and update Review State with Outcome using the matched row ID.

**Checkpoint** — A second copy of the same invoice must hit the composite key. Send duplicate conflicts to Intake Issue and investigate other failures separately.

---

[Previous](06-power-fx-formulas.md) · [Next · Security and permissions](08-security-and-permissions.md)
