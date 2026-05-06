# runpod-connector

Runpod Serverless worker + Python client for a `tst` function that sums a list of integers on GPU (A4000 configured on the Runpod endpoint).

## Worker (serverless)

- Entry point: `serverless/handler.py`
- Input format:

```json
{
  "input": {
    "fn": "tst",
    "ints": [1, 2, 3]
  }
}
```

## Client (runsync)

```bash
cd runpod-connector
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .

export RUNPOD_API_KEY="..."
export RUNPOD_ENDPOINT_ID="..."

python scripts/run_tst.py --ints 1 2 3 4
```

## Notes

- GPU type (A4000) is selected in the Runpod endpoint/template configuration; you call that endpoint’s `RUNPOD_ENDPOINT_ID`.
