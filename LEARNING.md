# AI invoice processing · Guided build

[Project home](README.md) · [Microsoft Learn](https://learn.microsoft.com/en-us/ai-builder/prebuilt-invoice-processing)

## 1 · Run the baseline

1. Download the repository with Code → Download ZIP, extract it and open a terminal in the folder containing app.py.
2. Run the two commands in the README. On Windows you can substitute py for python. Compare each line with the matching row in [sample.json](sample.json).
3. Copy the sample to trial.json. Change one input and predict the outcome before running `python app.py trial.json`. The input must remain a JSON array.
4. For the Microsoft steps, use an authorised sandbox and fictional data. Confirm access and capacity before enabling services. Keep external recipients and production connections out of the lab.

## 2 · Understand the input contract

1. Open [invoice.html](invoice.html) locally and print it to PDF. All identifiers are fictional. Compare INR 1,180.00 with 118000 paise in the JSON.
2. The three confidence values represent vendor, invoice number and total in that order. The 0.90 threshold is illustrative. Try 0.899 and 0.90.
3. Run the duplicate scenario. The seen array simulates previously stored vendor and invoice keys.

## 3 · Extract a test invoice

1. Use an environment with AI Builder capacity and a private SharePoint practice library. Create an automated cloud flow triggered when a file is created. Fetch file content by Identifier.
2. Add the AI Builder invoice extraction action and supply file content. Upload the PDF. Inspect vendor name, invoice ID, subtotal, tax, total and confidence outputs in run history.
3. Map Example Stationery to V01 through a controlled vendor table. Unknown vendors and missing predictions go to manual review. Never fill missing confidence with a passing score.

## 4 · Normalise and validate

1. Trim and uppercase invoice numbers without dropping leading zeroes. Verify currency. Convert each decimal INR amount into integer paise using fixed decimal precision and rounding to two places.
2. Check subtotal plus tax equals total for this simple document. Invoices with discounts, shipping, credits or multiple currencies require separate rules. Retain the original document link.
3. Inspect the issues list in [app.py](app.py). A low score and a total mismatch should record two reasons on the same document.

## 5 · Persist and review

1. Create a Dataverse Invoice table with VendorCode and InvoiceNumber as a composite alternate key, DocumentLink, TotalPaise, ReviewState and ExceptionReasons. Wait for the key to become active.
2. Insert once and send duplicate conflicts to a separate review log. Distinguish connectivity failures from duplicates. Create views for exception and standard reviews.
3. Require a human to compare the PDF with the fields and record a decision. The lab ends before posting or payment.

## 6 · Evaluate the extraction

1. Use the original PDF and a second fictional layout. Record the predicted and correct value for each field. Count exact matches divided by checked fields.
2. Replay the same PDF and verify no second invoice is created. A score describes the model prediction. It cannot establish invoice legitimacy.

## Portfolio check

Record inputs, expected and actual output, one failure and its fix. Save a redacted screenshot and a short demonstration. Mark tenant steps untested until you run them. Disable practice automation when finished.
