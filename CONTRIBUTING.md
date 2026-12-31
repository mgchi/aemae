# Contributing

Small pull requests and bug reports that someone else can reproduce are the
easiest to merge.

## Before you start

- **Bug:** search the open issues, then send a small reproduction with made-up
  data.
- **Something new:** read [what aemae leaves out](docs/scope.md) first, then
  open an issue that says what you want to happen.
- **Docs or a small fix:** go straight to a pull request.

Never include private notes, tokens, transcripts, database files or account
settings. Use made-up projects and temporary folders in examples. Report a
security problem through [SECURITY.md](SECURITY.md).

## Check your change

You need Git and
[uv](https://docs.astral.sh/uv/getting-started/installation/).

```sh
./scripts/check
```

This installs into a temporary folder, runs every test, installs again and
uninstalls. It leaves your own setup alone, and no test makes a paid call or
reads your data. To run one test file, use
`scripts/unit-tests runtime/test_guard.py`.

It first looks at [the address of your commits](#your-address).

```sh
./scripts/check-updates
```

This installs earlier releases, uses each one and updates it to your change, the
way a user would. Run it when you touch the installer, the settings or the store.
CI runs both on every pull request.

## Your address

A commit shows the email address of whoever made it, to everyone and for good.
Commit with the address you want people to see. To keep yours private, use the
no-reply address that GitHub gives you: it is under Settings, Emails, once you
keep your address private there. Set it for this clone alone:

```sh
git config user.email 12345678+your-login@users.noreply.github.com
```

`git commit --amend --reset-author --no-edit` puts it on the commit you just made.

`./scripts/check` holds you to a no-reply address once you have made a commit
here with one. It then fails if a commit under your name carries any other
address and has not reached the `main` branch of a remote yet, or if this clone
is about to make such a commit. It knows you by the name on your commits and by
the name of your GitHub account. A commit that GitHub makes itself, such as a
merge on its website, does not count.

## Where things are

| Path | What it does |
| --- | --- |
| `install`, `runtime/install_local.py` | Installs a release and brings an earlier one up to date |
| `runtime/aemae.py` | The start of every command and hook |
| `runtime/commands.py` | The commands |
| `runtime/hooks.py` | What happens when a session starts, a prompt is sent and a tool is called |
| `runtime/session_text.py` | The text a session starts with |
| `runtime/context_store.py` | Settings, projects and saved lines |
| `runtime/typed_text.py` | Which part of a prompt the user typed |
| `runtime/guard.py`, `runtime/shell.py`, `runtime/commits.py`, `runtime/credentials.py`, `runtime/passages.py` | The guard |
| `runtime/second_opinion.py` | `aemae ask` |
| `runtime/operating_config.py` | `aemae config` |
| `runtime/codex_trust.py` | What aemae writes in Codex's own settings |
| `runtime/uninstall_local.py` | `aemae uninstall` |
| `runtime/addons/` | The source refresh and the Conductor hand-off |
| `evals/` | The tests with real models, and their results |

Nothing outside `runtime/addons/refresh` may use a Python package, because a tool
call waits for the hook to load.

The releases up to 0.4.1 went out under the name Glow Up. Where the code speaks
of an earlier release, or of one before 0.4, it means those.

## What makes a change easy to review

- It updates every earlier release without a step by hand. `aemae update` runs
  the new `install`, so what has to change on a user's computer is done there.
- A test fails without it. Test what a user sees, so that the test still passes
  when only the inside changes.
- It stays inside the [budgets](docs/scope.md#budgets).
- Comments say why. Names and tests say the rest.
- The pull request says what you ran and what you could not check.

## Release

1. Set `VERSION` in `runtime/aemae.py`.
2. Add `## <version> (<date>)` at the top of `CHANGELOG.md`, in a few lines a
   user cares about. An update prints it. Keep each paragraph and list item on
   one line, because GitHub shows line breaks as written.
3. Merge. From then on `aemae update` installs it.
4. Tag that commit, with the version in place of `X.Y.Z`. The tag publishes the
   changelog entry as a GitHub release:

```sh
git tag vX.Y.Z
git push origin vX.Y.Z
```

## Measure

`evals/` holds two tests that run real, paid sessions on your own Claude account.
Run them after you change what a session is told or how a line is saved.
[evals/README.md](evals/README.md) has the commands, the costs and the results.

## License

Your contribution is licensed under the project's [MIT license](LICENSE). Follow
the [Code of Conduct](CODE_OF_CONDUCT.md).
