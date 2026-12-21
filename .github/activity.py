"""Refresh both profile activity blocks from one public GitHub snapshot."""

import json
import os
import re
from datetime import datetime, timezone
from itertools import chain
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
OWNER = 'narimanisakhanov-creator'
PROJECTS = {
    'omp-settings-ru': 'Settings RU',
    'omp-statusline-studio': 'Statusline Studio',
    'orca-xlsx-editor': 'XLSX Editor',
    'omp-nav-lens': 'Nav Lens',
}
START = '<!-- activity:start -->'
END = '<!-- activity:end -->'


def github(path):
    request = Request(f'https://api.github.com/repos/{OWNER}/{path}',
                      headers={'Accept': 'application/vnd.github+json'})
    if token := os.getenv('GITHUB_TOKEN'):
        request.add_header('Authorization', f'Bearer {token}')
    with urlopen(request, timeout=20) as response:
        return json.load(response)


def stable_releases(slug):
    page = 1
    while True:
        releases = github(f'{slug}/releases?per_page=100&page={page}')
        if not isinstance(releases, list):
            raise ValueError(f'Invalid releases response for {slug}')
        for release in releases:
            if not release['draft'] and not release['prerelease']:
                yield release
        if len(releases) < 100:
            return
        page += 1


def version_link(url, release):
    tag = release['tag_name']
    label = re.sub(r'[^a-zA-Z0-9.\-]', lambda m: f'&#{ord(m[0])};', tag)
    return f'[{label}]({url}/releases/tag/{quote(tag, safe="")})'


def snapshot():
    rows, history = [], []
    total_stars = total_releases = 0
    for slug, name in PROJECTS.items():
        url = f'https://github.com/{OWNER}/{slug}'
        repo = github(slug)
        if repo['visibility'] != 'public':
            raise ValueError(f'Cannot publish activity for non-public repository: {slug}')
        stars = repo['stargazers_count']
        total_stars += stars
        releases = stable_releases(slug)
        first = next(releases, None)
        version = published = '—'
        if first is not None:
            latest = github(f'{slug}/releases/latest')
            version = version_link(url, latest)
            published = latest['published_at'][:10]
            found_latest = False
            for release in chain((first,), releases):
                total_releases += 1
                date = release['published_at']
                if release['tag_name'] == latest['tag_name']:
                    found_latest = True
                    continue
                if date >= latest['published_at']:
                    continue
                if len(history) == 2 and date < history[-1][0]:
                    continue
                history.append((date, name, version_link(url, release)))
                history.sort(reverse=True)
                del history[2:]
            if not found_latest:
                raise ValueError(f"Latest release {latest['tag_name']} missing from stable releases for {slug}")
        rows.append(f'| [{name}]({url}) | {version} | {stars} | {published} |')
    previous = [f'{name} {link} ({date[:10]})' for date, name, link in history]
    return rows, previous, total_stars, total_releases


def main():
    rows, previous, stars, releases = snapshot()
    captured = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    documents = []
    for filename, summary, header, caption, label in (
        ('README.md', 'Проектов: **{}** · Звёзд на GitHub: **{}** · Стабильных релизов: **{}**',
         'Проект | Версия | Звёзды | Релиз', 'Предыдущие релизы и время обновления', 'Данные на'),
        ('README.en.md', 'Projects: **{}** · GitHub stars: **{}** · Stable releases: **{}**',
         'Project | Version | Stars | Released', 'Previous releases and snapshot time', 'Snapshot as of'),
    ):
        path = ROOT / filename
        text = path.read_bytes().decode('utf-8')
        if text.count(START) != 1 or text.count(END) != 1 or text.index(START) >= text.index(END):
            raise ValueError(f'Expected one ordered activity marker pair in {filename}')
        documents.append((path, text, summary, header, caption, label))

    for path, text, summary, header, caption, label in documents:
        prefix, _, rest = text.partition(START)
        old, _, suffix = rest.partition(END)
        newline = '\r\n' if old.startswith('\r\n') or '\r\n' in prefix else '\n'
        lines = ['', '', summary.format(len(rows), stars, releases), '', f'| {header} |',
                 '| --- | --- | ---: | --- |', *rows, '',
                 '<details>', f'<summary>{caption}</summary>', '']
        if previous:
            lines.extend([' · '.join(previous), ''])
        lines.extend([f'_{label} {captured}_', '', '</details>', '', ''])
        block = newline.join(lines)
        if block != old:
            path.write_bytes((prefix + START + block + END + suffix).encode('utf-8'))


if __name__ == '__main__':
    main()
