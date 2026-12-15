# 6 · Power Fx formulas

**AI invoice processing** · [All steps](../LEARNING.md)

Preserve extracted fields when recording the human decision.

## Build and verify

1. Set the gallery row button OnSelect to `NewForm(ReviewForm); Navigate(ReviewScreen)`. Set Open PDF.OnSelect to `Launch(QueueGallery.Selected.'Source URL')` for flow-generated URLs only.
2. Unlock the Review Code and Invoice Code cards. Set both Update properties to `QueueGallery.Selected.'Invoice Code'`. Display that code read-only. Use a dropdown with Items `["Verified","Needs correction"]` and bind its card Update to the selected Value.
3. Set Save.OnSelect to `SubmitForm(ReviewForm)`, ReviewForm.OnSuccess to `Refresh('Invoice Reviews'); Back()` and an error label Text to `ReviewForm.Error`.

**Checkpoint** — A saved review points to the selected invoice. If the form edits the extraction itself, check its data source.

---

[Previous](05-screen-design.md) · [Next · Invoice extraction flow](07-invoice-extraction-flow.md)
