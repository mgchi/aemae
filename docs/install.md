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

### Let your agent do it

Or paste this into Claude Code or Codex. It takes the same steps, checks the
result and looks for the old name in your own files:

```text
Move this computer from Glow Up to aemae. aemae is the new name of Glow Up:
the same project in a new repository, https://github.com/mgchi/aemae. My
settings, notes and saved lines have to come along.

Before each step, look at what is already there. If I paste this a second
time, go on from where the first run stopped.

1. Look first and change nothing. Run `~/.local/bin/glow-up --version`, or
   `~/.local/bin/agent-context --version` if the first is missing, and
   `~/.local/bin/aemae --version`. See which of these folders exist:
   `~/.local/share/agent-context`, `~/.config/agent-context`,
   `~/.config/aemae`. If no command runs and none of the folders exists,
   tell me that Glow Up is not installed here, and stop.

2. Get aemae. Clone https://github.com/mgchi/aemae.git into `~/aemae`. If
   that folder is a clone of aemae already, run `git pull` in it. If
   something else is there, ask me where to put the clone.

3. Remove Glow Up, unless nothing of it is left. Its parts are the folder
   `~/.local/share/agent-context`, the commands `glow-up` and
   `agent-context` in `~/.local/bin`, and the hooks that name
   `agent-context` in `~/.claude/settings.json` and `~/.codex/hooks.json`.
   Run `~/.local/bin/glow-up uninstall`, which lists what goes and what
   stays, then `~/.local/bin/glow-up uninstall --apply`. If that command is
   missing, does not run or has no `uninstall`, take out what is left by
   hand, as "Coming from Glow Up" in `~/aemae/docs/install.md` says for
   Glow Up before 0.3.0, and copy each file before you change it.
   From here until I restart this session, a hook error that names
   `agent-context` may follow each thing you do. That is expected: this
   session still calls the hooks of Glow Up. Go on. If your commands are
   refused because of it, stop and tell me to start a new session and paste
   this text again.

4. Install aemae: run `~/aemae/install`. It says that aemae is installed,
   or that it is installed already. Keep what it prints: whatever it asks
   me to do goes into your report. If it stops instead, show me what it
   said and stop.

5. Check. `~/.local/bin/aemae --version` prints 0.5.0 or later. Nothing
   that step 3 names is left of Glow Up. My context folder is still there:
   `~/context`, unless `context_root` in `~/.config/aemae/settings.json`
   names another. `~/.local/bin/aemae status` runs and shows what I had
   saved. If one of these is not so, tell me which and stop.
   If `~/.config/agent-context` is still there, aemae had settings of its
   own before, so those of Glow Up did not come along, and my projects with
   them. Leave both folders as they are and tell me.

6. Look for the old name in my own files, and change none of them yet.
   Search for `glow-up` and `agent-context` in `~/.claude/CLAUDE.md`,
   `~/.codex/AGENTS.md` and `~/.agents/AGENTS.md`, in the `CLAUDE.md` and
   `AGENTS.md` of each project that `~/.local/bin/aemae project list` names,
   and in `.git/hooks/pre-commit` of my context folder. Show me each line
   with the change you propose. Only the name changes: `glow-up status`
   becomes `aemae status`. A pre-commit hook that still runs `glow-up` stops
   every commit there, so say so if you find one.

Do not delete my Glow Up clone, my context folder, `~/.config/agent-context`
or a backup file, and do not run `glow-up update`.

End with a short report: what you did, what step 6 found, and what is left
for me. That is what the installer asked of me, and besides: restart every
agent session, open `/hooks` in Codex and approve the hooks of aemae, and say
yes or no to the changes of step 6.
```

## Another computer

Install there, then copy `~/context` over a connection you trust, while no agent
session runs. Copy `~/.config/aemae/settings.json` too if your projects
lie in the same folders. Otherwise add them with `aemae project add` under the
same names.
