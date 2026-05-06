import argparse
import json

from runpod_connector import RunpodServerlessClient


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--ints", type=int, nargs="+", required=True)
    p.add_argument("--timeout-s", type=int, default=600)
    args = p.parse_args()

    client = RunpodServerlessClient.from_env()
    client = RunpodServerlessClient(
        endpoint_id=client.endpoint_id,
        api_key=client.api_key,
        timeout_s=args.timeout_s,
    )

    res = client.run_sync({"fn": "tst", "ints": args.ints})
    print(json.dumps(res, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
