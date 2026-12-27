# The register

Made by `build.py` from `registry.json`; never edit these files by hand. `check.py` refuses a page that differs from the register, a dead link, a missing field or an unknown state.

To change something: edit `registry.json`, run `build.py`, then `check.py`, and publish only after the owner has read the text.

Check the files: `cd registry && sha256sum -c SHA256SUMS`
