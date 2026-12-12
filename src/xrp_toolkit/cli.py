"""XRP Toolkit CLI."""
import argparse
import getpass
import secrets
import sys

from xrp_toolkit.xrp import (classic_address,
                             family_seed_decode,
                             family_seed_encode)

def read_secret():
    return int(getpass.getpass(
        "Secret key (hex, hidden): "), 16)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="xrp-toolkit")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("address",
                   help="classic address from secret")
    sub.add_parser("new-seed",
                   help="generate a family seed")
    d = sub.add_parser("decode-seed")
    d.add_argument("seed")
    args = parser.parse_args(argv)
    if args.cmd == "address":
        print(classic_address(read_secret()))
    elif args.cmd == "new-seed":
        print(family_seed_encode(secrets.token_bytes(16)))
        print("this seed controls the account; store it "
              "offline", file=sys.stderr)
    else:
        try:
            print(family_seed_decode(args.seed).hex())
        except Exception as exc:
            print(f"invalid seed: {exc}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
