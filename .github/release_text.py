"""Select one localized profile highlight from public GitHub release text."""

import re
from html import unescape

_LIMIT = 160
_MAX_LINE = 1024
_VERSION = r'[vV]?\d+(?:\.\d+)+(?:[-+][\w.-]+)?'
_DEPENDENCY = re.compile(r'\b(?:for|with|to|supports?|для|до|поддерж\w*|совместим\w*)\b', re.I)
_UPGRADE = re.compile(rf'[A-Za-z][\w.+-]* {_VERSION} (?:→|->) {_VERSION}\.?', re.ASCII)

_BLOCK = re.compile(r'<!--|<(script|style|pre|details)\b', re.I)
_CODE = r'`+[^`]+`+'
_INLINE = re.compile(
    rf'(?P<code>{_CODE})|!?\[(?P<label>[^\]]*)\]\((?:[^()]|\([^()]*\))*\)'
    r'|~~|(?<!\w)[_*]|[_*](?!\w)'
)
_LOCALE = re.compile(r'[^\w]*(ru|русский|russian|en|english|английский)(?:\s*[:·–—|-]\s*(.*))?', re.I)
_SERVICE = re.compile(
    r"what(?:['’]s)? (?:new|changed)(?: in this release)?|(?:full )?change ?log|"
    r'release(?: notes| highlights)?|(?:breaking )?changes|highlights|'
    r'new features|bug fixes|fixes|improvements|summary|features|'
    r'что (?:нового|изменилось|изменили|поменялось)|изменения|главное|новое|новые возможности|'
    r'улучшения|исправления(?: ошибок)?|описание релиза|релиз|кратко', re.I,
)
_SKIP_SECTION = re.compile(
    r'(?:install(?:ation)?|how to (?:install|update)|downloads?|usage|quick start|'
    r'known (?:issues|limitations)|limitations|requirements|(?:new )?contributors|credits|'
    r'установка|как (?:установить|обновить|обновиться)|скачать|использование|'
    r'известные (?:проблемы|ограничения)|ограничени[ея]|требования|благодарности)\b', re.I,
)
_SKIP_LINE = re.compile(
    r'(?:for|this release is for|verified|tested|coverage|by default|requires?|see also|read more|'
    r'для|этот релиз для|проверено|покрытие|по умолчанию|требуется|см\. также|'
    r'run|execute|to install|update with|use .* to install|чтобы установить|'
    r'запусти(?:те)?|выполни(?:те)?|установи(?:те)?|'
    r'скачайте|обновись|обновитесь|sudo|npm|npx|bun|pnpm|yarn|pip3?|pipx|curl|wget|git|'
    r'bash|sh|pwsh|powershell|irm|iex|iwr|invoke-\w+|node|chmod|profile-(?:ru|en))\b|[$>./\\]|'
    r'''python(?:3(?:\.\d+)?)?(?:\.exe)?\s+(?:-|["']?(?:\S*[/\\]|\S+\.pyw?\b)|["'][^"']+\.pyw?["'])''', re.I,
)


def _printable(text):
    return all(c.isprintable() or c in '\t\xa0' for c in text)


def visible_lines(source):
    """Yield Markdown lines outside comments, fences and hidden HTML blocks.

    Keep inline markup, indentation and blanks; omit oversized lines and controls.
    """
    # Track block boundaries even on oversized lines, without parsing their Markdown.
    fence = ''
    closing = None
    for raw in (source or '').removeprefix('\ufeff').split('\n'):
        line = raw.removesuffix('\r')
        if fence:
            marker = line.strip()
            if marker.startswith(fence) and not marker.strip(fence[0]):
                fence = ''
            continue
        if not closing and line.lstrip().startswith(('```', '~~~')):
            marker = line.lstrip()
            fence = marker[:len(marker) - len(marker.lstrip(marker[0]))]
            continue
        keep = len(line) <= _MAX_LINE and _printable(line)
        start = 0
        parts = []
        while closing or (opener := _BLOCK.search(line, start)):
            if not closing:
                if keep:
                    parts.append(line[start:opener.start()])
                start = opener.end()
                closing = re.compile(f'</{opener[1]}>' if opener[1] else '-->', re.I)
            if not (end := closing.search(line, start)):
                break
            closing = None
            start = end.end()
        if keep and not closing:
            yield ' '.join([*parts, line[start:]]) if parts else line[start:]


def _plain(text):
    def replace(match):
        if match[0].startswith('!'):
            return ''
        return match['code'] or match['label'] or ''

    decoded = unescape(_INLINE.sub(replace, text))
    return ' '.join(decoded.split()) if _printable(decoded) else ''


def _title(text, tag):
    # Only infer a version when the release did not supply a tag. Even an exact
    # match can be part of a compatibility claim rather than a release label.
    version = _VERSION
    if tag:
        version = ('[vV]?' + re.escape(tag.lstrip('vV')) if re.fullmatch(_VERSION, tag)
                   else re.escape(tag))
    separator = r'\s*(?:[:·—–|]|-\s)\s*'
    match = re.match(rf'(?:{version})(?:{separator}|\s+|$)|'
                     rf'((?:[\w.+-]+ )+?)(?:{version})(?:{separator}|\.?$)', text)
    if not match or (match[1] and _DEPENDENCY.search(match[1])):
        return text
    return text[match.end():]


def _sentences(text):
    # Split bilingual titles and sentences, never decimals or inline commands.
    start = 0
    bilingual = re.search('[а-яё]', text, re.I) and re.search('[a-z]', text, re.I)
    for token in re.finditer(_CODE + r'| [|/] |[.!?](?= |$)', text):
        separator = token[0].startswith(' ')
        if token[0].startswith('`') or (separator and not bilingual):
            continue
        end = token.start() if separator else token.end()
        yield text[start:end].strip()
        start = token.end()
    yield text[start:].strip()


def _news(text, lang):
    text = re.sub(r'\s+by @[\w-]+ in https?://\S+$', '', text)
    for sentence in _sentences(text):
        if re.search(r'https?://|www\.|javascript:|<[a-z!/?][^>]*>', sentence, re.I):
            continue
        plain = sentence.replace('`', '')
        if (len(plain) > _LIMIT or _SKIP_LINE.match(plain) or _SKIP_SECTION.match(plain)
                or _SERVICE.fullmatch(plain.rstrip('.!?:# ')) or len(plain.split()) < 2):
            continue
        prose = re.sub(_CODE, '', sentence)
        if '`' in prose:
            continue
        if lang == 'ru' and re.search('[а-яё]{2,}', prose, re.I):
            return plain
        if lang == 'en' and re.search('[a-z]{2,}', prose) and not re.search('[а-яё]', plain, re.I):
            return plain
    return ''


def highlight(release: dict, lang: str) -> str:
    """Return source text, not Markdown-escaped text. Empty means use a localized link."""
    if lang not in ('ru', 'en'):
        return ''
    tag = release.get('tag_name') or ''
    if len(tag) > _MAX_LINE:
        tag = ''
    leading = True
    locale = None
    skipped_level = 0
    upgrade = ''
    for raw in visible_lines(release.get('body')):
        line = raw.strip()
        if not line or raw.startswith(('    ', '\t')):
            continue
        if field := re.fullmatch(r'Profile-(RU|EN):\s*(.*)', line, re.I):
            if leading and field[1].lower() == lang and (value := _news(_title(_plain(field[2]), tag), lang)):
                return value
            continue
        leading = False
        if line.startswith(('>', '|', '![')):
            continue
        heading = re.match(r'^(#{1,6})\s+', line)
        bold = line.startswith(('**', '__')) and line.endswith(line[:2])
        level = len(heading[1]) if heading else 7 if bold else 0
        text = _plain(line[heading.end():] if heading else re.sub(r'^(?:[-*+]|\d+[.)])\s+', '', line))
        if marker := _LOCALE.fullmatch(text):
            locale = 'en' if marker[1].lower() in ('en', 'english', 'английский') else 'ru'
            skipped_level = 0
            # A shared version transition introduces compatibility notes; the
            # per-language caption can just be a description of the project.
            if not marker[2] or upgrade:
                continue
            text = marker[2]
            level = level or 7
        if locale and locale != lang:
            continue
        if skipped_level and (not level or level > skipped_level):
            continue
        skipped_level = level if level and _SKIP_SECTION.match(text) else 0
        if skipped_level:
            continue
        if _UPGRADE.fullmatch(transition := text.replace('`', '')):
            if locale is None:
                upgrade = transition
            continue
        value = _news(_title(text, tag), lang)
        if not value:
            continue
        if upgrade and not level:
            combined = f'{upgrade} {value}'
            if len(combined) <= _LIMIT:
                return combined
        return value

    name = next(visible_lines(release.get('name')), '')
    return _news(_title(_plain(name), tag), lang)
