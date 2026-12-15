# AI invoice processing

Check extracted fields before a reviewer accepts an invoice. The local example starts after extraction. AI Builder supplies real predictions in the tenant lab. No payments are initiated.

**[Start the step-by-step lab](LEARNING.md)** · [Example data](sample.json) · [Tests](test_app.py) · [Portfolio](https://github.com/pullagoramouika/pullagoramouika/blob/main/PROJECTS.md)

## How it works

Invoice PDF → AI Builder → Identity and total checks → Exception queue or reviewer queue

## Run locally

Use Python 3.10 or later from the repository folder. No packages or Microsoft credentials are needed.

```sh
python app.py
python -m unittest -v
```

The [reference implementation](app.py) processes each JSON example independently. Test expectations cover 6 status outcomes. The Microsoft build is a guided lab. No deployed tenant or exported solution is included.
