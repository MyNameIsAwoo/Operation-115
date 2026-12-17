# Folder patcher

The release ZIP puts the manifest and 27 delta files under `data/` beside `installer.py`. The copy of the manifest here records the SHA-256 input, output and delta hashes for review. Use the [release ZIP](https://github.com/MyNameIsAwoo/Operation-115/releases/download/r277/Operation-115-R277.zip) for installation.

The patcher checks the complete input set before staging changes. It applies copy and literal records to unpacked zone data and repacks the result. It compares the SHA-256 of every staged file against the manifest, replaces the file index last and rolls back replacements if a commit fails. Two large map archives use different compression from the console development build. Their decoded bytes and file lengths were checked against it.

Run `python3 installer/test_install.py /path/to/Operation-115-R277 /path/to/PPSA34501` to exercise install, repeat install, foreign file rejection, rollback and restoration on temporary copies.
