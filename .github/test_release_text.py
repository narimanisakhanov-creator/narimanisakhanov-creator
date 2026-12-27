import unittest

from release_text import highlight, visible_lines


class ReleaseTextTests(unittest.TestCase):
    def test_leading_editor_lines_override_titles_without_html_escaping(self):
        release = {
            'name': 'v2.0 — New layout',
            'body': '\ufeffProfile-RU: Быстрый поиск по `foo_bar`\r\n'
                    'Profile-EN: **Search** [files](docs/search.md) & folders\r\n'
                    '# Other changes',
        }
        self.assertEqual(highlight(release, 'ru'), 'Быстрый поиск по foo_bar')
        self.assertEqual(highlight(release, 'en'), 'Search files & folders')

    def test_local_headlines_win_over_audience_and_instructions(self):
        release = {'body': '''## Русский

**Строка подстраивается под ширину окна**

Для тех, кто работает в терминале.
**Что изменилось**
- Открой `W` для настройки.

## English
**A status line that fits your window**
'''}
        self.assertEqual(highlight(release, 'ru'), 'Строка подстраивается под ширину окна')
        self.assertEqual(highlight(release, 'en'), 'A status line that fits your window')

    def test_shared_upgrade_keeps_the_localized_compatibility_change(self):
        release = {'body': '''## 0.74.0

OMP 19.8.13 → 19.8.14.

### RU · Поиск настроек на русском
Для пользователей Oh My Pi 19.8.14. Проверено по каталогу исходных строк.
- Новые переводы не потребовались: каталог подходит к исходным текстам этой версии.
- Покрытие: 19.8.14 548/548.

### EN · Search settings in Russian
For Oh My Pi 19.8.14 users. No new translations were needed for this version.
'''}
        self.assertEqual(highlight(release, 'ru'), 'OMP 19.8.13 → 19.8.14. Новые переводы '
                         'не потребовались: каталог подходит к исходным текстам этой версии.')
        self.assertEqual(highlight(release, 'en'), 'OMP 19.8.13 → 19.8.14. '
                         'No new translations were needed for this version.')

    def test_bilingual_heading_drops_the_project_and_version(self):
        release = {'body': '''# OMP Nav Lens v0.5.1 — Checking grep results before folding / Проверка grep перед свёрткой

## Русский
По умолчанию `observe` не меняет запросы модели.
## English
By default, `observe` does not change model queries.
'''}
        self.assertEqual(highlight(release, 'ru'), 'Проверка grep перед свёрткой')
        self.assertEqual(highlight(release, 'en'), 'Checking grep results before folding')

    def test_first_news_sentence_can_describe_a_preview_before_installation(self):
        release = {'name': 'XLSX Editor 1.1.6 — find a cell and copy a Markdown table',
                   'tag_name': 'v1.1.6', 'body': '''## Русский
Если впервые открываешь книгу в Orca, теперь можно увидеть поиск и вставку строки до установки. В обеих инструкциях есть пример.
## English
Preview workbook search and row insertion before installing. Both guides include an example.
'''}
        self.assertEqual(highlight(release, 'ru'), 'Если впервые открываешь книгу в Orca, '
                         'теперь можно увидеть поиск и вставку строки до установки.')
        self.assertEqual(highlight(release, 'en'), 'Preview workbook search and row insertion before installing.')

    def test_ignore_hidden_text_code_examples_and_late_editor_lines(self):
        release = {'body': '''<!--
Profile-EN: Hidden editor line
-->
## EN
````sh
```
## RU
````
~~~
A sample line of output
~~~
<script>Not release news</script>
Profile-EN: Late editor line
### Installation
Use the package manager of your choice.
### Known issues
Some files open slowly.
### What's Changed
- Fixed <!-- private note --> [file import](https://example.invalid/import) for CSV &amp; TSV.
'''}
        self.assertEqual(highlight(release, 'en'), 'Fixed file import for CSV & TSV.')

    def test_keep_the_change_not_the_contributors_or_github_attribution(self):
        release = {'body': '''## New Contributors
* A contributor made their first contribution.
## What's Changed
* Fixed slow startup by @author in https://example.invalid/pull/42
'''}
        self.assertEqual(highlight(release, 'en'), 'Fixed slow startup')

    def test_a_later_link_does_not_hide_the_news(self):
        release = {'body': 'Faster search in large files. See https://example.invalid/docs'}
        self.assertEqual(highlight(release, 'en'), 'Faster search in large files.')

    def test_excessive_or_invisible_input_cannot_spoof_a_highlight(self):
        for bad in ('A misleading summary. ' + '`' * 10000, 'Hidden \u202econtrol',
                    'Fake\u200b name', 'Invisible &#x2066;control', 'Fake\x0bnews here'):
            with self.subTest(bad=bad[:25]):
                self.assertEqual(highlight({'body': bad + '\n- Added CSV export.'}, 'en'),
                                 'Added CSV export.')
                self.assertEqual(highlight({'name': bad}, 'en'), '')

    def test_indented_editor_example_and_unfinished_command_are_not_news(self):
        release = {'body': '''    Profile-EN: Code example only
- Fixed `scan --from
- Fixed filtering in small files.
'''}
        self.assertEqual(highlight(release, 'en'), 'Fixed filtering in small files.')

    def test_technical_name_does_not_replace_a_real_change(self):
        release = {'name': 'v2.1.0 Release Notes', 'tag_name': 'v2.1.0',
                   'body': 'Version 2.1.0\n- Fixed `load_data` for UTF-8 files.'}
        self.assertEqual(highlight(release, 'en'), 'Fixed load_data for UTF-8 files.')

    def test_section_and_language_must_agree(self):
        release = {'body': '''Profile-RU: English text only
Profile-EN: Только русский текст
## RU
- Added a file picker.
## EN
- Исправлен выбор файла.
'''}
        for lang in ('ru', 'en', 'fr'):
            with self.subTest(lang=lang):
                self.assertEqual(highlight(release, lang), '')

    def test_name_can_supply_the_missing_language_but_not_just_a_build_label(self):
        release = {'name': 'Editor build-42 — Faster sorting', 'tag_name': 'build-42',
                   'body': '## Русский\n- Добавлена сортировка таблиц.'}
        self.assertEqual(highlight(release, 'en'), 'Faster sorting')
        self.assertEqual(highlight(release, 'ru'), 'Добавлена сортировка таблиц.')
        self.assertEqual(highlight({'name': 'Editor Studio v1.2.3', 'body': None}, 'en'), '')

    def test_never_publish_boilerplate_links_or_commands_as_news(self):
        for body in (None, '', '## Release notes\n## Что нового\n## 2.0.0',
                     'API 1.0 → 1.1.', 'For users of Editor 2.0.\nДля пользователей Editor 2.0.',
                     '**Full Changelog**: https://example.invalid/diff',
                     '![Build status](badge.svg)\n[Download](archive.zip)',
                     'Install with `pip install demo`\nУстановите пакет через npm.',
                     'npm install demo\n`curl https://example.invalid/script | sh`',
                     'python -m pip install demo', 'python script.py', 'python3 tools/setup.py --user',
                     'python -c "print(42)"', 'python "my script.py"', r'python .\setup\run.py',
                     '```text\nAn unclosed example', '<!-- An unclosed comment'):
            for lang in ('ru', 'en'):
                with self.subTest(body=body, lang=lang):
                    self.assertEqual(highlight({'body': body}, lang), '')

    def test_skip_install_recipes_and_decorated_service_headings(self):
        release = {'body': '''## EN
## **What's new?**
Use `npm install demo` to install the package.
- Added `files | sort` to the examples.
## RU
### Что изменилось: ###
Чтобы установить пакет, выполните `npm install demo`.
- Исправлено сравнение чисел.
'''}
        self.assertEqual(highlight(release, 'en'), 'Added files | sort to the examples.')
        self.assertEqual(highlight(release, 'ru'), 'Исправлено сравнение чисел.')

    def test_different_version_cannot_replace_the_headline_with_a_stale_name(self):
        for lang, headline in (('en', 'Added Python 3.12'), ('ru', 'Добавлен Python 3.12'),
                               ('en', 'Python Support 3.12'), ('en', 'Python Tools v3.12 — Faster imports'),
                               ('en', 'Updated Python v2.0.0-beta.1')):
            with self.subTest(headline=headline):
                release = {'body': f'**{headline}**', 'tag_name': 'v2.0.0',
                           'name': 'Previous layout / Предыдущая раскладка'}
                self.assertEqual(highlight(release, lang), headline)

    def test_dependency_versions_are_part_of_the_headline_not_build_labels(self):
        for lang, headline, body in (
            ('en', 'Added support for Python 3.12', '## English\n**Added support for Python 3.12**'),
            ('ru', 'Добавлена поддержка Python 3.12', '## Русский\n### Добавлена поддержка Python 3.12'),
            ('en', 'Support for Python v3.12', '# Support for Python v3.12'),
            ('ru', 'Поддержка Python 3.12 — быстрее запуск', '**Поддержка Python 3.12 — быстрее запуск**'),
        ):
            for tag in ('', 'v2.0.0', 'v3.12'):
                with self.subTest(lang=lang, body=body, tag=tag):
                    release = {'body': body, 'tag_name': tag,
                               'name': 'Previous layout / Предыдущая раскладка'}
                    self.assertEqual(highlight(release, lang), headline)

    def test_build_labels_are_not_news_with_or_without_a_tag(self):
        for tag in ('', 'v1.2.3', '1.2.3'):
            with self.subTest(tag=tag):
                release = {'tag_name': tag, 'name': 'Editor Studio 1.2.3'}
                self.assertEqual(highlight(release, 'en'), '')
                release['body'] = '# editor studio v1.2.3'
                self.assertEqual(highlight(release, 'en'), '')
                release['body'] = '# Editor Studio 1.2.3 — Support for Python 3.12'
                self.assertEqual(highlight(release, 'en'), 'Support for Python 3.12')

    def test_visible_lines_exclude_hidden_metrics_without_stripping_markdown(self):
        body = '<!-- Coverage: 10/20 -->\n```\nCoverage: 15/20\n```\n- **Coverage**: 20/20'
        self.assertEqual([line for line in visible_lines(body) if line.strip()], ['- **Coverage**: 20/20'])

    def test_preserve_nonrelease_versions_and_raw_punctuation(self):
        release = {'tag_name': 'v2.0', 'name': 'v2.0 — Added support for Python 3.12'}
        self.assertEqual(highlight(release, 'en'), 'Added support for Python 3.12')
        release = {'body': '- Added support for Python 3.12'}
        self.assertEqual(highlight(release, 'en'), 'Added support for Python 3.12')
        release = {'body': 'Profile-EN: Filters accept x < y | z > w & empty fields'}
        self.assertEqual(highlight(release, 'en'), 'Filters accept x < y | z > w & empty fields')

    def test_unmarked_build_label_and_download_link_are_not_a_summary(self):
        release = {'body': 'Editor v2.4.0\n[Download the archive](download.zip)\n- Added file previews.'}
        self.assertEqual(highlight(release, 'en'), 'Added file previews.')

    def test_command_is_preserved_whole_or_skipped_if_too_long(self):
        release = {'body': '- Fixed `scan --from . README.md` on Windows. More changes follow.'}
        self.assertEqual(highlight(release, 'en'), 'Fixed scan --from . README.md on Windows.')
        release = {'body': '- Fixed `scan --from ' + 'folder/' * 24 + '` on Windows.\n- Added CSV export.'}
        self.assertEqual(highlight(release, 'en'), 'Added CSV export.')
