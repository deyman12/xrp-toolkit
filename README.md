# XRP Toolkit

XRP classic address derivation from a secret key, plus family seed generation and decoding with the Ripple base58 alphabet.

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/xrp-toolkit.git
```

## Usage

```bash
xrp-toolkit address
xrp-toolkit new-seed
xrp-toolkit decode-seed sEd...
```

## Notes

- XRP uses its own base58 alphabet; a Bitcoin decoder will mangle these strings.
- Ed25519 accounts (seed prefix sEd) derive differently and are not covered.

## License

MIT
