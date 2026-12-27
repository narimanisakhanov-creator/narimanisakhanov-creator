"""Exercise the two real profile templates against deterministic public API fixtures."""

import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

import activity


OWNER = 'narimanisakhanov-creator'
STUDIO = 'omp-statusline-studio'
PLUGINS = ('omp-settings-ru', STUDIO, 'orca-xlsx-editor', 'omp-nav-lens')
NOW = datetime(2026, 12, 28, 12, 45, tzinfo=timezone.utc)


def repo(slug, **fields):
    return dict({'name': slug, 'owner': {'login': OWNER}, 'visibility': 'public', 'private': False,
                 'fork': False, 'archived': False, 'disabled': False, 'topics': ['omp-plugin'],
                 'stargazers_count': 2}, **fields)


def release(number, **fields):
    return dict({'id': number, 'tag_name': f'v1.0.{number}', 'name': None, 'body': None,
                 'author': {'login': OWNER}, 'draft': False, 'prerelease': False,
                 'published_at': '2026-12-20T13:00:00Z'}, **fields)


class RefreshTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.paths = [self.root / name for name in ('README.md', 'README.en.md')]
        for path, eol in zip(self.paths, ('\r\n', '\n')):
            source = (activity.ROOT / path.name).read_text(encoding='utf-8')
            path.write_bytes((source + '\nManual: 20% & Ω\n').replace('\n', eol).encode())
        self.repos = [repo(slug) for slug in PLUGINS]
        self.history = {slug: [release(1)] for slug in PLUGINS}
        self.history[STUDIO] = [
            release(7, tag_name='v3.1.7', body='## Русский\n\n**Поиск по цветам**\n\n'
                    '## English\n\n**Search by color**', published_at='2026-12-28T11:00:00Z'),
            release(8, draft=True, published_at=None), release(9, prerelease=True),
            release(3, published_at='2026-12-26T14:00:00Z')]
        self.latest = {k: v[0] for k, v in self.history.items()}
        self.closed = set()
        self.get = self.enterContext(patch('activity.github', side_effect=self.api))
        self.count = self.enterContext(patch('activity.installs', return_value=121))

    def api(self, path):
        if path.startswith(f'users/{OWNER}/repos?'):
            rows = self.repos
        else:
            _, owner, name, resource, *tail = path.split('/')
            if resource == 'issues':
                n = int(tail[0])
                return {'repository_url': f'https://api.github.com/repos/{owner}/{name}',
                        'user': {'login': OWNER}, 'number': n,
                        'state': 'closed' if n in self.closed else 'open'}
            if tail == ['latest']:
                return self.latest[name]
            rows = self.history[name]
        start = (int(path.rsplit('page=', 1)[1]) - 1) * 100
        return rows[start:start + 100]

    def documents(self):
        return tuple(path.read_bytes().decode() for path in self.paths)

    def refresh(self, when=NOW):
        activity.refresh(self.root, when)
        return self.documents()

    def test_new_stable_version_is_shared_and_manual_sections_survive(self):
        ru, en = self.refresh()
        for doc, line, other in [(ru, 'Поиск по цветам', 'Search by color'),
                                 (en, 'Search by color', 'Поиск по цветам')]:
            self.assertIn('Statusline Studio 3.1.7', doc)
            self.assertIn(line, doc)
            self.assertNotIn(other, doc)
            self.assertIn('/releases/tag/v3.1.7', doc)
            self.assertNotIn('/releases/tag/v3.0.0', doc)
            self.assertNotIn('v1.0.8', doc)
            self.assertNotIn('v1.0.9', doc)
            self.assertIn('v1.0.3', doc)
            self.assertIn('Manual: 20% & Ω', doc)
            self.assertIn('<kbd>W</kbd>', doc)
        self.assertIn('Стабильных релизов: **5**', ru)
        self.assertIn('Stable releases: **5**', en)
        self.assertNotIn('\n', ru.replace('\r\n', ''))
        self.assertNotIn('\r', en)
        self.assertEqual(self.refresh(NOW.replace(day=29)), (ru, en))

    def test_pagination_discovery_and_public_scope(self):
        self.repos.extend([repo('secret', private=True), repo('mirror', fork=True),
                           repo('private', visibility='private'), repo('old', archived=True),
                           repo('not-a-plugin', topics=[]), repo('off', disabled=True),
                           repo(OWNER), repo(OWNER + '.github.io'), repo('no-stable')])
        self.history['no-stable'] = [release(1, prerelease=True)]
        self.repos.extend(repo(f'library-{i}', topics=[]) for i in range(90))
        self.repos.append(repo('sheet-lab', topics=['orca-plugin'], stargazers_count=7))
        self.history['sheet-lab'] = [release(i) for i in range(1, 102)]
        self.latest['sheet-lab'] = self.history['sheet-lab'][-1]
        ru, en = self.refresh()
        for doc in (ru, en):
            self.assertIn('/sheet-lab/releases/tag/v1.0.101', doc)
            self.assertNotIn('no-stable', doc)
        self.assertIn('Projects: **5** · GitHub stars: **15** · Stable releases: **106**', en)

    def test_missing_translation_and_edited_notes_do_not_reuse_old_highlights(self):
        self.refresh()
        self.latest[STUDIO].update(body='## English\n\n**Compare two presets**', tag_name='v3.2.0')
        ru, en = self.refresh()
        self.assertNotIn('Поиск по цветам', ru)
        self.assertNotIn('Compare two presets', ru)
        self.assertIn('Compare two presets', en)
        self.assertIn('/releases/tag/v3.2.0', ru.split('<kbd>W</kbd>')[0])
        self.latest[STUDIO]['body'] = None
        self.assertNotIn('Compare two presets', self.refresh()[1])

    def test_settings_uses_current_coverage_and_never_an_old_count(self):
        settings = self.latest['omp-settings-ru']
        settings['body'] = ('OMP 20.0.0 → 20.0.1.\n### RU · Каталог настроек\n'
                            'Переводы актуальны.\n- Покрытие: 20.0.0 500/500, 20.0.1 509/510.\n'
                            '### EN · Settings catalog\nTranslations are current.\nCoverage: 20.0.1 509/510.')
        ru, en = self.refresh()
        self.assertIn('509 из 510', ru)
        self.assertIn('509 of 510', en)
        settings['body'] = settings['body'].replace('Переводы актуальны.', 'Добавлен поиск по разделам.')
        settings['body'] = settings['body'].replace('Translations are current.', 'Search across sections.')
        ru, en = self.refresh()
        self.assertIn('Добавлен поиск по разделам.', ru)
        self.assertIn('Search across sections.', en)
        settings['body'] = settings['body'].replace('Coverage: 20.0.1 509', 'Coverage: 20.0.1 510')
        ru, en = self.refresh()
        self.assertNotIn('509 из 510', ru)
        self.assertNotIn('510 of 510', en)
        settings['body'] = 'Profile-EN: Search with keyboard shortcuts\n' + settings['body']
        self.assertIn('Search with keyboard shortcuts', self.refresh()[1])

    def test_hidden_or_repeated_coverage_is_not_public_evidence(self):
        settings = self.latest['omp-settings-ru']
        body = ('OMP 20.0.0 → 20.0.1.\n## RU\nДобавлен поиск по разделам.\n'
                'Покрытие: 20.0.1 509/510.\n## EN\nSearch across sections.\n')
        for extra in ('<!-- Coverage: 20.0.1 509/510. -->', '```\nCoverage: 20.0.1 509/510.\n```',
                      'Покрытие: 20.0.1 509/510.'):
            settings['body'] = body + extra
            ru, en = self.refresh()
            self.assertNotIn('509 из 510', ru)
            self.assertNotIn('509 of 510', en)

    def test_sensitive_release_fields_do_not_propagate(self):
        marker = 'ghp_' + 'X' * 36
        for field in (marker, 'ACCESS_TOKEN=redactedValue', 'DB_PASSWORD: redactedValue'):
            self.latest[STUDIO].update(body=f'## RU\nСекрет публикации {field}\n## EN\nRelease key {field}')
            before = self.refresh()
            for doc in before:
                self.assertNotIn('X' * 36, doc)
                self.assertNotIn('redactedValue', doc)
        self.repos.append(repo('omp-' + marker))
        with self.assertRaises(ValueError):
            self.refresh()
        self.assertEqual(self.documents(), before)
        self.repos.pop()
        self.latest[STUDIO]['tag_name'] = marker
        with self.assertRaises(ValueError):
            self.refresh()
        self.assertEqual(self.documents(), before)

    def test_one_missing_issue_does_not_hide_another_update(self):
        self.refresh()
        self.closed.update((1662, 1661))

        def missing(path):
            if path.endswith('/issues/1662'):
                raise activity.GitHubError(404)
            return self.api(path)
        self.get.side_effect = missing
        en = self.refresh()[1]
        self.assertIn('Issue open', en)
        self.assertIn('<!-- issue-1661:start -->closed<!-- issue-1661:end -->', en)

    def test_external_markup_and_untrusted_authors_cannot_add_links(self):
        self.latest[STUDIO].update(tag_name='v4/rc)](x!|', body='## English\n\n'
                                   '**[Read here](https://bad.invalid/) <img src=x>**')
        ru, en = self.refresh()
        for doc in (ru, en):
            self.assertIn('/releases/tag/v4%2Frc%29%5D%28x%21%7C', doc)
            self.assertNotIn('<img src=x>', doc)
            self.assertNotIn('bad.invalid', doc)
        self.latest[STUDIO].update(author={'login': 'someone-else'}, body='## English\n\n**Wrong author**')
        self.assertNotIn('Wrong author', self.refresh()[1])

    def test_catalog_declension_and_failed_fetch_preserve_last_known_date(self):
        for value, label in [(1, '1 установка'), (2, '2 установки'), (5, '5 установок'),
                             (11, '11 установок'), (21, '21 установка'), (0, '0 установок')]:
            self.count.return_value = value
            ru, en = self.refresh()
            self.assertIn(f'**{label}**', ru)
            self.assertIn(f'**{value} install{"" if value == 1 else "s"}**', en)
        self.count.return_value = 132
        first = self.refresh()
        self.count.side_effect = TimeoutError
        self.assertEqual(first, self.refresh(NOW.replace(day=29)))
        self.repos[0]['stargazers_count'] = 3
        ru, en = self.refresh(NOW.replace(day=30))
        self.assertIn('**132 установки**', ru)
        self.assertIn('**132 installs**', en)
        self.assertIn('2026-12-28', en.split('<!-- installs:end -->')[0].split('<!-- installs:start -->')[1])
        self.assertIn('GitHub stars: **9**', en)

    def test_closed_issue_does_not_imply_a_published_fix(self):
        self.closed.add(1662)
        ru, en = self.refresh()
        self.assertIn('Задача закрыта', ru)
        self.assertIn('Issue closed', en)
        self.assertNotIn('until release', en)
        self.assertNotIn('до релиза', ru)
        self.closed.clear()
        original = self.api

        def unavailable(path):
            if '/issues/' in path:
                raise TimeoutError
            return original(path)
        self.get.side_effect = unavailable
        self.assertEqual((ru, en), self.refresh(NOW.replace(day=29)))
        self.get.side_effect = self.api
        self.assertIn('Issue open', self.refresh()[1])

    def test_raw_release_and_discovery_errors_never_replace_known_data(self):
        before = self.refresh()
        for invalid in [None, -1, True]:
            with self.subTest(stars=invalid):
                self.repos[0]['stargazers_count'] = invalid
                with self.assertRaises(ValueError):
                    self.refresh()
                self.assertEqual(self.documents(), before)
        self.repos.pop(0)
        with self.assertRaises(ValueError):
            self.refresh()
        self.assertEqual(self.documents(), before)

    def test_invalid_second_template_aborts_both_writes(self):
        en = self.paths[1]
        original = en.read_bytes()
        for broken in [original.replace(b'<!-- activity:end -->', b''),
                       original + b'<!-- studio:start -->',
                       original.replace(b'<!-- studio:end -->', b'') + b'<!-- studio:end -->']:
            en.write_bytes(broken)
            before = self.documents()
            with self.assertRaises(ValueError):
                self.refresh()
            self.assertEqual(before, self.documents())

    def test_incomplete_or_inconsistent_release_data_aborts_both_writes(self):
        before = self.documents()
        for malformed in [[], [release(7, draft=None)], [release(7, prerelease=0)],
                          [release(7, published_at=None)], [release(7, tag_name='')],
                          [release(2)], [release(7), release(7)]]:
            with self.subTest(data=malformed):
                self.history[STUDIO] = malformed
                with self.assertRaises(ValueError):
                    self.refresh()
                self.assertEqual(before, self.documents())
        self.get.side_effect = TimeoutError
        with self.assertRaises(TimeoutError):
            self.refresh()
        self.assertEqual(before, self.documents())


if __name__ == '__main__':
    unittest.main()
