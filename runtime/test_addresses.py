"""Whoever commits here with a GitHub no-reply address is held to it. Everyone else commits with the address they choose."""

import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

CHECK = Path(__file__).resolve().parent.parent / 'scripts/check-addresses'
ADA, PRIVATE, OPEN = 'Ada Example', '1+ada-e@users.noreply.github.com', 'ada@example.com'
SAM, HIS = 'Sam Sample', 'sam@example.com'
GITHUB = ('GitHub', 'noreply@github.com')
# No test may lean on the Git settings of whoever runs it, nor on the name that the computer has for them.
PLAIN = ({name: value for name, value in os.environ.items() if not name.startswith('GIT_')}
         | {'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_SYSTEM': '/dev/null', 'GIT_CONFIG_COUNT': '1',
            'GIT_CONFIG_KEY_0': 'user.useConfigOnly', 'GIT_CONFIG_VALUE_0': 'true'})


class AddressTests(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.repo = Path(folder.name) / 'repo'
        self.repo.mkdir()
        self.git('init', '-q', '-b', 'main')
        self.commit(ADA, PRIVATE)
        self.publish()

    def git(self, *words: str, **people: str) -> str:
        done = subprocess.run(['git', '-C', str(self.repo), *words], env=PLAIN | people, capture_output=True, text=True, check=False)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout.strip()

    def commit(self, name: str, address: str, by: tuple[str, str] | None = None, *more: str) -> str:
        """A commit of this author, applied by another if one is given. Its short name comes back."""
        committer = by or (name, address)
        self.git('commit', '-q', '--allow-empty', '-m', 'A change', *more, GIT_AUTHOR_NAME=name, GIT_AUTHOR_EMAIL=address,
                 GIT_COMMITTER_NAME=committer[0], GIT_COMMITTER_EMAIL=committer[1])
        return self.git('rev-parse', '--short', 'HEAD')

    def publish(self, remote: str = 'origin') -> None:
        self.git('update-ref', f'refs/remotes/{remote}/main', 'HEAD')

    def check(self, folder: Path | None = None, **people: str) -> str:
        """What the check says. Nothing, when it passes."""
        done = subprocess.run([str(CHECK), str(folder or self.repo)], env=PLAIN | people, capture_output=True, text=True, check=False)
        self.assertEqual(done.returncode, 1 if done.stdout else 0, done.stderr)
        self.assertNotIn('@', done.stdout + done.stderr)
        return done.stdout

    def test_a_newcomer_commits_with_any_address(self) -> None:
        self.git('config', 'user.name', SAM)
        self.git('config', 'user.email', HIS)
        self.commit(SAM, HIS)
        self.commit('dependabot[bot]', '2+dependabot[bot]@users.noreply.github.com', GITHUB)
        self.assertEqual(self.check(), '')

    def test_a_name_with_a_private_address_is_held_to_it(self) -> None:
        self.commit(ADA, PRIVATE)
        self.assertEqual(self.check(), '')
        # The name in another case, the name of the account, and a change of someone else that this person applied.
        slips = [self.commit(ADA.upper(), OPEN), self.commit('ada-e', OPEN), self.commit(SAM, HIS, (ADA, OPEN))]
        said = self.check()
        self.assertIn('These commits carry another address', said)
        self.assertEqual([slip in said for slip in slips], [True, True, True])

    def test_a_commit_that_github_made_does_not_speak_for_its_author(self) -> None:
        # GitHub merges on its website with the address that the author has there, whatever their own computer commits with.
        self.commit(SAM, '3+sam-s@users.noreply.github.com', GITHUB)
        self.publish()
        self.commit(SAM, HIS)
        self.commit(SAM, '3+sam-s@users.noreply.github.com', GITHUB)
        # And the author cannot change such a commit.
        self.commit(ADA, OPEN, GITHUB)
        self.assertEqual(self.check(), '')
        # Rebased at home, a commit from the website keeps its author and gets the one who rebased it as its maker.
        self.commit(SAM, '3+sam-s@users.noreply.github.com', (SAM, HIS))
        self.assertEqual(self.check(), '')

    def test_the_commit_that_would_come_next_counts(self) -> None:
        self.assertEqual(self.check(), '')
        self.assertIn('this clone would commit with another one', self.check(GIT_AUTHOR_NAME=ADA, GIT_AUTHOR_EMAIL=OPEN))
        self.assertIn('this clone would commit with another one', self.check(GIT_COMMITTER_NAME=ADA, GIT_COMMITTER_EMAIL=OPEN))
        self.git('config', 'user.name', ADA)
        self.git('config', 'user.email', OPEN)
        self.assertIn('this clone would commit with another one', self.check())
        self.git('config', 'user.email', PRIVATE)
        self.assertEqual(self.check(), '')

    def test_what_a_remote_has_on_its_main_branch_is_left_alone(self) -> None:
        # Or one slip that got there would fail everyone from then on.
        slip = self.commit(ADA, OPEN)
        self.publish('upstream')
        self.commit(ADA, PRIVATE)
        self.assertEqual(self.check(), '')
        self.git('update-ref', '-d', 'refs/remotes/upstream/main')
        self.assertIn(slip, self.check())

    def test_someone_who_turns_private_is_told_of_the_commits_not_pushed_yet(self) -> None:
        shown = self.commit(SAM, HIS)
        self.commit(SAM, '3+sam-s@users.noreply.github.com')
        self.assertIn(shown, self.check())
        self.publish()
        self.assertEqual(self.check(), '')

    def test_a_copy_inside_another_repository_is_not_looked_at(self) -> None:
        self.commit(ADA, OPEN)
        (self.repo / 'copy').mkdir()
        self.assertEqual(self.check(self.repo / 'copy'), '')
        self.assertEqual(self.check(self.repo.parent), '')

    @unittest.skipUnless(shutil.which('ssh-keygen'), 'needs ssh-keygen to sign a commit')
    def test_signatures_that_git_shows_change_nothing(self) -> None:
        key = self.repo.parent / 'key'
        subprocess.run(['ssh-keygen', '-q', '-t', 'ed25519', '-N', '', '-f', str(key)], check=True, capture_output=True)
        (self.repo.parent / 'allowed').write_text(f'{PRIVATE} {key.with_suffix(".pub").read_text()}')
        for name, value in {'gpg.format': 'ssh', 'user.signingkey': f'{key}.pub', 'gpg.ssh.allowedSignersFile': str(self.repo.parent / 'allowed'),
                            'log.showSignature': 'true'}.items():
            self.git('config', name, value)
        signed = subprocess.run(['git', '-C', str(self.repo), 'commit', '-q', '-S', '--allow-empty', '-m', 'A change'], capture_output=True,
                                env=PLAIN | {'GIT_AUTHOR_NAME': ADA, 'GIT_AUTHOR_EMAIL': PRIVATE, 'GIT_COMMITTER_NAME': ADA, 'GIT_COMMITTER_EMAIL': PRIVATE})
        if signed.returncode:
            self.skipTest('this Git or its ssh-keygen cannot sign a commit with an SSH key')
        self.assertIn('signature', self.git('log', '-1'))
        self.assertEqual(self.check(), '')
        slip = self.commit(ADA, OPEN, None, '-S')
        self.assertIn(slip, self.check())


if __name__ == '__main__':
    unittest.main()
