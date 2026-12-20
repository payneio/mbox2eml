# mbox2eml

Convert MBOX mailbox files to individual `.eml` files.

Reads an `.mbox` file and exports each message as a separate `.eml` file, with
clean, descriptive filenames based on date, sender, and recipient.

## Usage

```bash
mbox2eml mailbox.mbox                 # Write .eml files to ./eml_output
mbox2eml mailbox.mbox -o output_dir/  # Choose the output directory
mbox2eml mailbox.mbox --max-length 80 # Cap filename length (default: 100)
```

Existing files are preserved. If a name is taken, the exporter adds a numeric
suffix within the filename limit. Use an empty directory for a fresh export
to avoid creating additional copies on a second run.

## Install

```bash
uv tool install --editable .
```

## License

Copyright (C) 2026 Paul Payne. Licensed under the GNU AGPLv3 — see [LICENSE](LICENSE).
