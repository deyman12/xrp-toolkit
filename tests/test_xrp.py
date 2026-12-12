import sys
sys.path.insert(0, "src")
from xrp_toolkit.xrp import (classic_address,
                             family_seed_decode,
                             family_seed_encode)


def test_xrp():
    assert classic_address(1).startswith("r")
    seed = family_seed_encode(bytes(16))
    assert seed.startswith("s")
    assert family_seed_decode(seed) == bytes(16)


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)
