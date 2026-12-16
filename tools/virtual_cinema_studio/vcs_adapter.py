"""Opt-in local VCS R05.3 gate adapter. Never renders or publishes."""
import argparse, hashlib, json, subprocess, sys
from pathlib import Path

PINS = {
    "vcs_engine.py": "a123eb9cdd785cd42288b62e169fb344cbbcd63e9acbf299c544fe361816cb42",
    "vcs_gate.py": "2fa791b2c208c8ccf544d80d94d147be185de3c3179f48a0cb2545836739a81d",
}
def verify(root):
    hashes={}
    for name, expected in PINS.items():
        file=root/name
        if not file.is_file() or file.is_symlink():
            raise ValueError(f"missing or symlinked pinned support file: {name}")
        actual=hashlib.sha256(file.read_bytes()).hexdigest()
        if actual!=expected:
            raise ValueError(f"SHA256 mismatch: {name}")
        hashes[name]=actual
    return hashes

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("command",choices=["verify-installation","validate","preflight","verify-output"])
    p.add_argument("--studio-root",type=Path,default=Path(__file__).resolve().parent)
    p.add_argument("--plan",type=Path)
    p.add_argument("--mode",choices=["preview","production","calibration"])
    p.add_argument("--asset-receipt",type=Path)
    p.add_argument("--out",type=Path)
    a=p.parse_args(argv)
    try:
        root=a.studio_root.resolve()
        hashes=verify(root)
        if a.command=="verify-installation":
            print(json.dumps({"status":"VCS_PINNED_INSTALLATION_PASS","sha256":hashes,
                              "render_authorized":False,"release_authorized":False},indent=2))
            return 0
        if a.mode is None or a.plan is None:
            raise ValueError("--plan and --mode required")
        args=[sys.executable,"-B",str(root/"vcs_gate.py"),a.command,"--mode",a.mode,
              "--plan",str(a.plan.resolve()),"--engine",str(root/"vcs_engine.py")]
        for flag,value in (("--asset-receipt",a.asset_receipt),("--out",a.out)):
            if value is not None:
                args.extend((flag,str(value.resolve())))
        return subprocess.run(args,check=False).returncode
    except (OSError,ValueError) as e:
        print(json.dumps({"status":"HOLD","error":str(e),"render_authorized":False,
                          "release_authorized":False}))
        return 1
if __name__=="__main__":
    sys.exit(main())
