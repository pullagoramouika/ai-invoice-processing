# 4 · Database design

**AI invoice processing** · [All steps](../LEARNING.md)

Keep prediction evidence separate from decisions.

## Build and verify

1. Create Invoice with plural Invoices and primary name Invoice Code. Add Vendor Code, Invoice Number, Source URL and Review State as text. Add Subtotal, Tax and Total as decimals with two places. Add Rule Notes as multiline text.
2. Create a composite alternate key on Vendor Code and Invoice Number. Wait for Active. Create Intake Issue with document reference and reason for missing keys or duplicates.
3. Create Invoice Review, plural Invoice Reviews, with primary name Review Code, text Invoice Code, Outcome and Notes. Use a unique Review Code per invoice for this single-review lab.

**Checkpoint** — Seed INV-7 with vendor V01 and values 1000, 180, 1180. Use a separate test number for the later flow or remove only your disposable seed row.

---

[Previous](03-environment-setup.md) · [Next · Screen design](05-screen-design.md)
