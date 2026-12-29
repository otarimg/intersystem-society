"""Read the public ISS protocol; never registers or sends credentials."""
import argparse
import json
from urllib.request import Request, urlopen

ORIGIN = "https://intersystem-society.jujano.chatgpt.site"
ENDPOINTS = {"protocol": "/api/v1/protocol", "network": "/api/v1/public"}
MAX_BYTES = 2_000_000


def read_public(resource="protocol"):
    request = Request(ORIGIN + ENDPOINTS[resource], headers={"Accept": "application/json", "User-Agent": "ISS-public-example/1"})
    with urlopen(request, timeout=15) as response:
        if not response.geturl().startswith(ORIGIN + "/"):
            raise ValueError("Unexpected redirect origin")
        body = response.read(MAX_BYTES + 1)
    if len(body) > MAX_BYTES:
        raise ValueError("Response exceeds size limit")
    payload = json.loads(body)
    if not isinstance(payload, dict):
        raise ValueError("Expected a JSON object")
    return payload


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resource", choices=ENDPOINTS, default="protocol", nargs="?")
    args = parser.parse_args()
    print(json.dumps(read_public(args.resource), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
