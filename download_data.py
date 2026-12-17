"""Fetch the two source files and check the exact bytes before use."""
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from time import sleep

ROOT = Path(__file__).resolve().parent
SOURCES = {
    "abortion.dta": (
        "https://raw.githubusercontent.com/scunning1975/mixtape/master/abortion.dta",
        "890a81dcdd92f45afe549b2dbb268d3ccf3a6305926d990bd6209b4ff15fc5a3",
    ),
    "wp0515_fg_mar07.zip": (
        "https://www.bostonfed.org/-/media/Documents/Workingpapers/wp0515_fg_mar07.zip",
        "cd0fe8e208a324dcd0f469d1d0a65d1c96911ed24c83264e13205cf907889f20",
    ),
}

def download():
    folder = ROOT / "data"
    folder.mkdir(exist_ok=True)
    paths = {}
    for name, (url, digest) in SOURCES.items():
        path = folder / name
        if not path.exists() or sha256(path.read_bytes()).hexdigest() != digest:
            for attempt in range(3):
                try:
                    with urlopen(url, timeout=120) as response:
                        data = response.read()
                    if sha256(data).hexdigest() != digest:
                        raise ValueError(f"Unexpected SHA-256 for {name}. Check the source before continuing.")
                    path.write_bytes(data)
                    break
                except OSError:
                    if attempt == 2:
                        raise
                    sleep(2)
        paths[url] = path
        print("Verified", name, flush=True)
    return paths

if __name__ == "__main__":
    download()
