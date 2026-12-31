# Changelog

Each release lists what changed for someone who uses aemae. `aemae --version` prints the release you have installed.

## 0.5.0 (2026-12-31)

The first release under the name aemae, said "eh-meh". The project was called Glow Up until 0.4.1, and it does what it did then. If you have Glow Up, read [Coming from Glow Up](https://github.com/mgchi/aemae/blob/main/docs/install.md#coming-from-glow-up).

### Changed

- The command is `aemae`. It takes the place of `glow-up` and `agent-context`.
- The program is in `~/.local/share/aemae` and the settings are in `~/.config/aemae`. Your notes and saved lines stay in `~/context`.
- The installer stops while Glow Up is installed, and names the command that removes it. After that it brings the settings of Glow Up over.
- Codex asks you to approve the hooks once more, because their command has the new name: open `/hooks` there.
