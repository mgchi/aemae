# Install, update, uninstall

## Install

```sh
git clone https://github.com/mgchi/aemae.git
./aemae/install
```

aemae needs Git and
[uv](https://docs.astral.sh/uv/getting-started/installation/), which brings
Python 3.14. It installs no Python packages. The installer writes:

- The program in `~/.local/share/aemae/`, and the command `aemae` in
  `~/.local/bin/`.
- Hooks for session start, prompts and tool calls in `~/.claude/settings.json`
  and `~/.codex/hooks.json`, beside the ones you have. Claude Code gets one for
  the end of a turn too, for [long Conductor turns](conductor-turn-limit.md).
- `hooks = true` in `~/.codex/config.toml`, unless you turned hooks off there.
- Its settings in `~/.config/aemae/`.

It backs up each of your files before it changes one, and running it again
changes nothing. To try it without touching your setup, give it another home
folder: `./install --home /tmp/try-aemae`.

Keep the clone. `aemae update` pulls it. If you move it, run `./install` in
its new place.

## Update

```sh
aemae update
```

It pulls the clone, installs the newest release and prints that release's
changelog entry. Settings, notes and saved lines from every earlier release
carry over. Restart your agent sessions afterward: a session keeps the text it
started with.

If Git cannot pull, the command shows what Git said. If the command itself does
not start, such as after a Python upgrade, run `git pull` and `./install` in the
clone. That also repairs a broken Python environment, and finishes an install that
was stopped halfway.

## Check that it works

`aemae status` says when Claude Code and Codex last started a session with
aemae, what is saved for the folder you are in, and anything to fix.

- **Codex shows no session.** Approve the hooks in `/hooks`. Codex skips a hook
  until you do.
- **`aemae` is not found.** Run `~/.local/bin/aemae`, or add `~/.local/bin`
  to your PATH.

## Uninstall

```sh
aemae uninstall
aemae uninstall --apply
```

The first command lists what would go and what would stay. `--apply` removes the
hooks, the command and the program. Your settings, notes and saved lines stay:
delete `~/context` and `~/.config/aemae` if you want them gone. In Codex,
a hook that came after ours moves up a place, so approve it again in `/hooks`.

## Coming from Glow Up

aemae is the new name of Glow Up, and 0.5.0 is the release after Glow Up 0.4.1.
Remove Glow Up with its own command, then install aemae:

```sh
glow-up uninstall --apply
git clone https://github.com/mgchi/aemae.git
./aemae/install
```

The installer moves your settings from `~/.config/agent-context` to
`~/.config/aemae`. Your notes and saved lines are in `~/context` and stay
there. `aemae` takes the place of the commands `glow-up` and `agent-context`.
Restart your agent sessions, and approve the hooks in Codex again: open
`/hooks` there. The old clone can go.

Change the name yourself where your own files have it: a pre-commit hook that
runs `glow-up privacy` stops every commit once that command is gone, and an
instruction file that names `glow-up` sends an agent to it.

Glow Up before 0.3.0 has no `uninstall`. Remove that one by hand: delete
`~/.local/share/agent-context` and the commands `glow-up` and `agent-context`
in `~/.local/bin`, and take the hooks that name `agent-context` out of
`~/.claude/settings.json` and `~/.codex/hooks.json`.

## Another computer

Install there, then copy `~/context` over a connection you trust, while no agent
session runs. Copy `~/.config/aemae/settings.json` too if your projects
lie in the same folders. Otherwise add them with `aemae project add` under the
same names.
