# WebNote++

[Français](README.fr.md) · [Download the DSM package](https://github.com/skydarc/WebNotePP/releases/download/v0.4.11/WebNotePP_0.4.11-1034_noarch.spk) · [Release history](README_FR.txt)

Edit text and code directly on a Synology NAS. Right-click a file in File Station, open it in a DSM window or a browser tab, and save it with your DSM account. No Docker required.

![JavaScript editor with file explorer and function list](docs/screenshots/editor-en.png)

## Install

1. Download the [WebNote++ 0.4.11 package](https://github.com/skydarc/WebNotePP/releases/download/v0.4.11/WebNotePP_0.4.11-1034_noarch.spk) and check its [SHA-256 checksum](downloads/SHA256SUMS).
2. In DSM, open **Package Center → Manual Install**, select the package and review the prompts.
3. Refresh the DSM desktop and launch **WebNote++**. Choose the File Station integration and window behavior in Preferences.

The package declares DSM 7.1-42661 or later and uses the noarch format. File Station integration may vary by DSM version. Start with a copy of a file and report your DSM build, NAS model and browser when filing an issue. Remove private data from logs and screenshots.

## Work across devices

- Search across open documents, highlight matching words and dock the results pane.
- Compare documents, inspect hexadecimal data or record a macro.
- Reopen a synchronized session on another device with the same DSM account.

**Before editing sensitive files**, review Preferences → Sessions. Browser drafts and synchronized session copies may contain plaintext, including content from local files. Preferences, history and sessions use the user's home folder under `/home/webpad++/` when available. Synchronizing a session does not save the original file. Keep separate backups.

## Screenshots

Screenshots use sample files and a simulated DSM session.

### Search across open files in dark mode

![Search across open files in dark mode](docs/screenshots/search-en.png)

### Compare two versions of a JSON file

![Compare two versions of a JSON file](docs/screenshots/compare-en.png)

## Build and test

From the repository root on Linux with GNU tar, gzip and md5sum installed, run `sh BUILD.sh`. The built package appears in the current directory. Browser dependencies are bundled. Run these checks with Node.js:

```sh
node tests/test_v042.cjs
node tests/test_v043.cjs
```

For browser checks, install Python Playwright and set CHROMIUM to a Chromium executable before running `python tests/test_v048.py`. This test simulates DSM.

Independent community project, unaffiliated with Synology or Notepad++. Distributed under [GPL v3](LICENSE). See [third-party credits and licenses](web/NOTICES.txt).

[Data handling](SECURITY.md) · [Pre-release checks in French](WebNotePP_0.4.11_controles.md)

In Preferences → Sessions, clear **Include local files and documents without a NAS path** to exclude them from future NAS session copies. Local recovery is preserved.
