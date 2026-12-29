# FindXYZ macOS Actions Lab

Free Apple Silicon Macs from GitHub Actions, for building and testing
macOS software without owning a Mac. This lab lives inside the public
FindXYZ-Maths repository, in its own `macos-lab/` folder, so it does
not touch the practice portal files.

## How it works

- This repository is **public**, so standard GitHub-hosted runners,
  including `macos-latest`, are free with no monthly minute limit.
- The workflow in `.github/workflows/macos.yml` runs on a real Mac
  (Apple Silicon, Xcode preinstalled) when you press **Run workflow**
  in the Actions tab, or when files in `macos-lab/` change on `main`.
  Normal portal pushes do not trigger it.
- It prints the macOS/Xcode/Swift versions, compiles
  `macos-lab/Sources/main.swift` into a macOS ARM64 program, runs it,
  and uploads the result as a downloadable artifact.

## Rules to remember

- Each job can run up to 6 hours, then the Mac is wiped. It is a
  build machine, not a remote desktop.
- Anyone can see code in a public repository. Never put API keys,
  passwords, or private student data here.
- Private repositories get limited free minutes, and macOS minutes
  count at a higher rate, so keep experiments in a public repo.

## Next builds we can add

- Package a FindXYZ macOS app (`.app` / `.dmg`)
- Build the same code for Windows and Linux in one workflow
- Run tests for FindXYZ tools on every push

First macOS run triggered 29 December 2026.
