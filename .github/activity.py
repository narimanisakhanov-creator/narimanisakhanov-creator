"""Refresh the marked parts of both profile READMEs from public releases."""

import json
import os
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from http.client import HTTPException, HTTPSConnection
from pathlib import Path
from urllib.parse import quote

from orca_catalog import CATALOG_URL, installs
from release_text import highlight, visible_lines

ROOT = Path(__file__).resolve().parents[1]
OWNER = 'narimanisakhanov-creator'
STUDIO = 'omp-statusline-studio'
PROJECTS = {
    'omp-settings-ru': 'Settings RU',
    STUDIO: 'Statusline Studio',
    'orca-xlsx-editor': 'XLSX Editor',
    'omp-nav-lens': 'Nav Lens',
}
# Only these author-selected reports may appear. Issue closure is not a release.
REPORTS = {
    1662: 'mksglu/context-mode', 1661: 'mksglu/context-mode', 24591: 'can1357/oh-my-pi',
    1621: 'mksglu/context-mode', 1573: 'mksglu/context-mode', 24592: 'can1357/oh-my-pi',
}
BLOCKS = ('studio', 'settings', 'nav', 'xlsx', 'more',
          *(f'issue-{n}' for n in REPORTS), 'installs', 'activity')
SOURCE_ERRORS = (OSError, HTTPException, ValueError, KeyError, TypeError)
# Do not amplify credential-like strings or email addresses from release metadata.
SENSITIVE = re.compile(
    r'(?:gh[pousr]_|github_pat_|sk-(?:proj-)?)[a-z0-9_-]{16,}|\bAKIA[A-Z0-9]{16}\b|'
    r'(?:\b|_)(?:password|api[_-]?key|token|secret)\s*[:=]\s*\S+|\S+@\S+\.\S+', re.I,
)


class GitHubError(HTTPException):
    def __init__(self, status):
        super().__init__(f'GitHub returned HTTP {status}')
        self.status = status


@dataclass(frozen=True)
class Project:
    slug: str
    stars: int
    latest: dict
    releases: int

    @property
    def url(self):
        return f'https://github.com/{OWNER}/{self.slug}'

    @property
    def name(self):
        return PROJECTS.get(self.slug, self.slug)


def github(path):
    # Never follow a redirect with the workflow credential, even for public data.
    headers = {'Accept': 'application/vnd.github+json', 'User-Agent': f'{OWNER}-profile'}
    if token := os.getenv('GITHUB_TOKEN'):
        headers['Authorization'] = f'Bearer {token}'
    connection = HTTPSConnection('api.github.com', timeout=15)
    try:
        connection.request('GET', '/' + path, headers=headers)
        with connection.getresponse() as response:
            if response.status != 200:
                raise GitHubError(response.status)
            limit = 16 * 1024 * 1024
            data = response.read(limit + 1)
            if len(data) > limit:
                raise ValueError('GitHub response exceeds size limit')
            return json.loads(data)
    finally:
        connection.close()


def pages(path):
    separator = '&' if '?' in path else '?'
    for page in range(1, 101):
        rows = github(f'{path}{separator}per_page=100&page={page}')
        if not isinstance(rows, list) or len(rows) > 100 or not all(isinstance(r, dict) for r in rows):
            raise ValueError('Invalid GitHub collection')
        yield from rows
        if len(rows) < 100:
            return
    raise ValueError('GitHub collection did not terminate')


def repositories():
    plugins = {}
    for repo in pages(f'users/{OWNER}/repos?type=owner'):
        slug = repo['name']
        if repo['owner']['login'] != OWNER or repo['visibility'] != 'public' or repo['private'] is not False:
            continue
        if any(type(repo[k]) is not bool for k in ('fork', 'archived', 'disabled')):
            raise ValueError('Invalid repository flags')
        if repo['fork'] or repo['archived'] or repo['disabled'] or slug in (OWNER, OWNER + '.github.io'):
            continue
        topics = repo['topics']
        if not isinstance(topics, list) or not all(isinstance(t, str) for t in topics):
            raise ValueError('Invalid repository topics')
        if slug not in PROJECTS and not {'omp-plugin', 'orca-plugin'}.intersection(topics):
            continue
        stars = repo['stargazers_count']
        if (not re.fullmatch(r'[A-Za-z0-9._-]{1,100}', slug) or slug in ('.', '..')
                or SENSITIVE.search(slug) or slug in plugins or type(stars) is not int or stars < 0):
            raise ValueError('Invalid or duplicate plugin')
        plugins[slug] = stars
    if not PROJECTS.keys() <= plugins.keys():
        raise ValueError('Missing public featured plugin')
    return plugins


def stable(release):
    if not isinstance(release, dict) or any(type(release[k]) is not bool for k in ('draft', 'prerelease')):
        raise ValueError('Invalid release flags')
    if release['draft'] or release['prerelease']:
        return False
    tag, date = release['tag_name'], release['published_at']
    if (type(release['id']) is not int or not isinstance(tag, str) or not tag.strip() or len(tag) > 255
            or tag in ('.', '..') or not tag.isprintable() or SENSITIVE.search(tag) or not isinstance(date, str)):
        raise ValueError('Invalid stable release')
    datetime.strptime(date, '%Y-%m-%dT%H:%M:%SZ')
    return True


def snapshot():
    plugins = repositories()
    projects, previous = {}, []
    for slug in (*PROJECTS, *sorted(plugins.keys() - PROJECTS.keys())):
        path = f'repos/{OWNER}/{slug}/releases'
        published = {}
        for release in pages(path):
            if not stable(release):
                continue
            tag = release['tag_name']
            if tag in published:
                raise ValueError('Duplicate stable release')
            published[tag] = (release['id'], release['published_at'])
        if not published and slug not in PROJECTS:
            continue  # Discovered plugins join on their first stable release.
        if not published:
            raise ValueError('Missing stable releases for a featured plugin')
        latest = github(path + '/latest')
        if (not stable(latest) or published.get(latest['tag_name']) != (latest['id'], latest['published_at'])
                or not all(latest[k] is None or isinstance(latest[k], str) for k in ('name', 'body'))):
            raise ValueError('Latest release inconsistent with stable releases')
        projects[slug] = Project(slug, plugins[slug], latest, len(published))
        for tag, (_, date) in published.items():
            if date < latest['published_at']:
                previous.append((date, slug, tag))
                previous.sort(reverse=True)
                del previous[2:]
    return projects, previous


def report_states():
    states = {}
    for number, repo in REPORTS.items():
        try:
            issue = github(f'repos/{repo}/issues/{number}')
            if (issue['repository_url'] != f'https://api.github.com/repos/{repo}' or 'pull_request' in issue
                    or issue['number'] != number or issue['user']['login'] != OWNER
                    or issue['state'] not in ('open', 'closed')):
                raise ValueError('Unverified issue')
            states[number] = issue['state']
        except SOURCE_ERRORS as error:
            print(f'Keeping previous report status for #{number}: {type(error).__name__}')
            if isinstance(error, GitHubError) and error.status in (401, 403, 429):
                break
    return states


def label(text):
    # Literal text in Markdown, HTML links and GFM tables. Do not copy markup.
    return re.sub(r'[^\w .,-]', lambda m: f'&#{ord(m[0])};', text).replace('_', '&#95;')


def release_url(project, tag):
    return f'{project.url}/releases/tag/{quote(tag, safe="")}'


def news(project, lang):
    release = project.latest
    if (release.get('author') or {}).get('login') not in (OWNER, 'github-actions[bot]'):
        return ''
    change = highlight(release, lang)
    if SENSITIVE.search(change):
        return ''
    if project.slug == 'omp-settings-ru' and (upgrade := re.match(r'OMP [0-9.]+ → (\d+\.\d+\.\d+)\.', change)):
        # Coverage supplements the change; it must never replace a feature headline.
        pair = rf'\b{re.escape(upgrade[1])} ([0-9]{{1,7}})/([0-9]{{1,7}})\b'
        rows = [line for line in visible_lines(release['body']) if not line.startswith(('    ', '\t', '>'))]
        ru, en = ([m for line in rows if key in line for m in re.findall(pair, line)]
                  for key in ('Покрытие:', 'Coverage:'))
        if len(ru) == 1 and ru == en:
            done, total = ru[0]
            coverage = (f'Переведено {done} из {total} записей.' if lang == 'ru' else
                        f'{done} of {total} entries translated.')
            if int(done) <= int(total) and int(total) and len(change) + len(coverage) < 160:
                change = f'{change} {coverage}'
    return label(change)


def announcement(project, lang):
    tag = project.latest['tag_name']
    url = release_url(project, tag)
    change = news(project, lang)
    notes = 'Все изменения' if lang == 'ru' else 'Release notes'
    if project.slug == STUDIO:
        version = re.sub(r'^[vV](?=[0-9])', '', tag)
        return f'## [{project.name} {label(version)}]({project.url})\n\n[{change or notes}]({url})'
    if not change:
        return f'<a href="{url}">{label(tag)} · {notes}</a><br />'
    return f'<a href="{url}">{label(tag)}</a> · {change}<br />'


def statistics(projects, previous, ru):
    summary = ('Проектов: **{}** · Звёзд на GitHub: **{}** · Стабильных релизов: **{}**' if ru else
               'Projects: **{}** · GitHub stars: **{}** · Stable releases: **{}**')
    header = 'Проект | Версия | Звёзды | Релиз' if ru else 'Project | Version | Stars | Released'
    caption = 'Предыдущие релизы и время обновления' if ru else 'Previous releases and snapshot time'
    lines = [summary.format(len(projects), sum(p.stars for p in projects.values()),
                            sum(p.releases for p in projects.values())), '', f'| {header} |',
             '| --- | --- | ---: | --- |']
    for p in projects.values():
        tag = p.latest['tag_name']
        lines.append(f'| [{label(p.name)}]({p.url}) | [{label(tag)}]({release_url(p, tag)}) | '
                     f'{p.stars} | {p.latest["published_at"][:10]} |')
    lines.extend(['', '<details>', f'<summary>{caption}</summary>', ''])
    if previous:
        links = []
        for date, slug, tag in previous:
            p = projects[slug]
            links.append(f'{label(p.name)} [{label(tag)}]({release_url(p, tag)}) ({date[:10]})')
        lines.extend([' · '.join(links), ''])
    return '\n'.join(lines)


def catalog(value, ru):
    if ru:
        noun = 'установок'
        if value % 100 not in (11, 12, 13, 14):
            if value % 10 == 1:
                noun = 'установка'
            elif value % 10 in (2, 3, 4):
                noun = 'установки'
        suffix = 'по данным каталога Orca на'
    else:
        noun = 'install' if value == 1 else 'installs'
        suffix = 'in the Orca directory as of'
    return f'[XLSX Editor: **{value} {noun}**]({CATALOG_URL}) {suffix}'


MARKER = re.compile(r'<!-- ([a-z0-9-]+):(start|end) -->')


def sections(text):
    markers = list(MARKER.finditer(text))
    if [m.groups() for m in markers] != [(key, edge) for key in BLOCKS for edge in ('start', 'end')]:
        raise ValueError('Expected exactly one ordered pair of markers per profile block')
    return {start[1]: (start.end(), end.start()) for start, end in zip(markers[::2], markers[1::2])}


def render(text, spans, lang, projects, previous, states, installed, now):
    ru = lang == 'ru'
    newline = '\r\n' if '\r\n' in text else '\n'
    updates = {'studio': '\n\n' + announcement(projects[STUDIO], lang) + '\n\n'}
    for key, slug in [('settings', 'omp-settings-ru'), ('nav', 'omp-nav-lens'), ('xlsx', 'orca-xlsx-editor')]:
        updates[key] = announcement(projects[slug], lang)
    extras = [f'<p><strong><a href="{p.url}">{label(p.name)}</a></strong><br />\n'
              f'{announcement(p, lang)}</p>' for slug, p in projects.items() if slug not in PROJECTS]
    updates['more'] = '\n\n' + '\n\n'.join(extras) + '\n\n' if extras else '\n'
    for number, state in states.items():
        opened = state == 'open'
        if number == 1662:
            value = ('Задача открыта' if opened else 'Задача закрыта') if ru else (
                'Issue open' if opened else 'Issue closed')
        else:
            value = ('открыто' if opened else 'закрыто') if ru else state
        updates[f'issue-{number}'] = value

    # Date only a material change to the corresponding block, not a workflow run.
    def dated(key, content, pattern, stamp, suffix):
        old = text[slice(*spans[key])].replace('\r\n', '\n')
        if not re.fullmatch(re.escape(content) + pattern + re.escape(suffix), old):
            updates[key] = content + stamp + suffix

    if installed is not None:
        dated('installs', '\n\n' + catalog(installed, ru) + ' ', r'\d{4}-\d{2}-\d{2}',
              now.date().isoformat(), '.\n\n')
    title = 'Данные на' if ru else 'Snapshot as of'
    dated('activity', '\n\n' + statistics(projects, previous, ru) + f'\n_{title} ',
          r'\d{4}-\d{2}-\d{2} \d{2}:\d{2} UTC', now.strftime('%Y-%m-%d %H:%M UTC'), '_\n\n</details>\n\n')
    parts, last = [], 0
    for key, (start, end) in spans.items():
        if key in updates:
            parts.extend((text[last:start], updates[key].replace('\n', newline)))
            last = end
    parts.append(text[last:])
    return ''.join(parts)


def refresh(root, now):
    documents = []
    for name, lang in [('README.md', 'ru'), ('README.en.md', 'en')]:
        path = root / name
        text = path.read_bytes().decode('utf-8')
        documents.append((path, text, sections(text), lang))
    projects, previous = snapshot()
    states = report_states()
    try:
        installed = installs()
    except SOURCE_ERRORS as error:
        print(f'Keeping previous Orca count: {type(error).__name__}')
        installed = None
    # Validate both documents and finish both renders before writing either one.
    changes = []
    for path, text, spans, lang in documents:
        updated = render(text, spans, lang, projects, previous, states, installed, now)
        if updated != text:
            changes.append((path, updated.encode('utf-8')))
    for path, data in changes:
        path.write_bytes(data)


if __name__ == '__main__':
    refresh(ROOT, datetime.now(timezone.utc))
