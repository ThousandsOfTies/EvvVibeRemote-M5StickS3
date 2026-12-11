"""Check the running offline simulator via the WebPanel HTTP interface."""

import json
from pathlib import Path
import time
from urllib.request import Request, urlopen

product = json.loads((Path(__file__).resolve().parents[1] / "product.json").read_text(encoding="utf-8"))
health_url = product["evv"]["simulator"]["health_url"]
base = health_url.removesuffix("/health")


def get(url):
    with urlopen(url, timeout=3) as response:
        return response.read()


def edge(phase):
    body = json.dumps({"type": "button", "button": "A", "phase": phase}).encode()
    with urlopen(Request(base + "/api/control", body, {"Content-Type": "application/json"}), timeout=3) as response:
        if json.load(response).get("ok") is not True:
            raise ValueError("Shared DeviceApplication did not accept the button")


health = json.loads(get(health_url))
if health.get("syntheticRepliesOnly") is not True or health.get("runtime") != "shared-cpp-wasm-node":
    raise SystemExit("Start the isolated EVV simulator before testing")
edge("down")
try:
    time.sleep(0.08)
finally:
    edge("up")
pixels = get(base + "/api/frame")
if len(pixels) != health["width"] * health["height"] * 4:
    raise SystemExit("Unexpected LCD RGBA frame length")
if all(pixels[offset:offset + 4] == pixels[:4] for offset in range(4, len(pixels), 4)):
    raise SystemExit("The LCD returned a uniform frame")
print(f"PASS: offline shared C++/WASM button path, LCD {health['width']} x {health['height']}")
