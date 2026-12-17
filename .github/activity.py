"""Refresh both profile activity blocks from one public GitHub snapshot."""

import json
import os
import re
from datetime import datetime, timezone
from heapq import nlargest
from itertools import chain
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
OWNER = 'narimanisakhanov-creator'
PROJECTS = {
    'omp-statusline-studio': 'Statusline Studio',
    'omp-settings-ru': 'Settings RU',
    'omp-nav-lens': 'Nav Lens',
    'orca-xlsx-editor': 'XLSX Editor',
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
    for slug, name in PROJECTS.items():
        url = f'https://github.com/{OWNER}/{slug}'
        repo = github(slug)
        if repo['visibility'] != 'public':
            raise ValueError(f'Cannot publish activity for non-public repository: {slug}')
        stars = repo['stargazers_count']
        pushed = (repo['pushed_at'] or '—')[:10]
        releases = stable_releases(slug)
        first = next(releases, None)
        version = published = '—'
        if first is not None:
            latest = github(f'{slug}/releases/latest')
            version = version_link(url, latest)
            published = latest['published_at'][:10]
            older = (release for release in chain([first], releases)
                     if release['tag_name'] != latest['tag_name']
                     and release['published_at'] < latest['published_at'])
            for release in nlargest(2, older, key=lambda item: item['published_at']):
                history.append((release['published_at'], name, version_link(url, release)))
        rows.append(f'| [{name}]({url}) | {version} | {stars} | {published} | {pushed} |')
    previous = [f'{name} {link} ({date[:10]})' for date, name, link in sorted(history, reverse=True)[:2]]
    return rows, previous


def main():
    documents = []
    for filename, header, caption in (
        ('README.md', 'Проект | Версия | Звёзды | Дата релиза | Последний пуш', 'Предыдущие релизы'),
        ('README.en.md', 'Project | Version | Stars | Released | Last push', 'Previous releases'),
    ):
        path = ROOT / filename
        text = path.read_bytes().decode('utf-8')
        if text.count(START) != 1 or text.count(END) != 1 or text.index(START) >= text.index(END):
            raise ValueError(f'Expected one ordered activity marker pair in {filename}')
        documents.append((path, text, header, caption))

    rows, previous = snapshot()
    captured = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    for path, text, header, caption in documents:
        prefix, _, rest = text.partition(START)
        old, _, suffix = rest.partition(END)
        newline = '\r\n' if old.startswith('\r\n') or '\r\n' in prefix else '\n'
        label = 'Данные на' if path.name == 'README.md' else 'Snapshot as of'
        lines = ['', '', f'_{label} {captured}_', '', f'| {header} |',
                 '| --- | --- | ---: | --- | --- |', *rows]
        if previous:
            lines.extend(['', f'**{caption}:** ' + ' · '.join(previous)])
        block = newline.join([*lines, '', ''])
        if block != old:
            path.write_bytes((prefix + START + block + END + suffix).encode('utf-8'))


if __name__ == '__main__':
    main()
