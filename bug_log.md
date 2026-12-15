
# Bug Log – JSON Bouncer

## Bug 1: Dataset file not found

**Problem:** When running `python3 run_dataset.py`, Python displayed a FileNotFoundError because it could not locate dataset.csv.

**Cause:** The dataset had been uploaded to GitHub but had not yet been saved in the local project folder.

**Fix:** Created dataset.csv in the local project folder and copied the 30-event dataset into it.

**Verification:** Ran `python3 run_dataset.py` again. The dataset processed successfully.

