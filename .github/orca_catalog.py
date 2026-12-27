"""Read the public XLSX Editor install count from its canonical Orca card."""

import gzip
import zlib
from html.parser import HTMLParser
from http.client import HTTPException, HTTPSConnection
from io import BytesIO
from urllib.parse import urlsplit

CATALOG_URL = 'https://orca.dev/plugins/narimanisakhanov-creator/orca-xlsx-editor'
MAX_BYTES = 1024 * 1024
HEADERS = {
    'Accept-Encoding': 'gzip',
    'User-Agent': 'GitHub-profile-sync/1.0',
    'Accept': 'text/html',
}


class _Card(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonical = False
        self.count = None

    def handle_starttag(self, tag, attrs):
        # Keep duplicate attributes visible; a dict would silently pick the last.
        for name, value in attrs:
            if name == 'data-install-count':
                if tag != 'span' or self.count is not None:
                    raise ValueError('Unexpected or duplicate Orca install count')
                if not value or not value.isascii() or not value.isdecimal():
                    raise ValueError('Invalid Orca install count')
                self.count = int(value)

        if tag == 'link':
            relations = [(v or '').lower().split() for k, v in attrs if k == 'rel']
            if any('canonical' in tokens for tokens in relations):
                hrefs = [v for k, v in attrs if k == 'href']
                if self.canonical or len(relations) != 1 or hrefs != [CATALOG_URL]:
                    raise ValueError('Wrong or ambiguous canonical Orca card')
                self.canonical = True


def _read_body(response):
    headers = response.headers
    for name in ('Content-Type', 'Content-Encoding', 'Content-Length', 'Transfer-Encoding'):
        if len(headers.get_all(name, [])) > 1:
            raise ValueError(f'Ambiguous Orca header: {name}')
    if headers.get_content_type() != 'text/html' or 'Content-Range' in headers:
        raise ValueError('Expected a complete HTML Orca card')
    encoding = headers.get('Content-Encoding', 'identity').strip().lower()
    if encoding not in ('gzip', 'identity'):
        raise ValueError('Unsupported Orca content encoding')

    length = headers.get('Content-Length')
    if 'Transfer-Encoding' in headers:
        if headers['Transfer-Encoding'].lower() != 'chunked' or length is not None:
            raise ValueError('Invalid Orca transfer framing')
    if length is not None:
        length = length.strip()
        if not length.isascii() or not length.isdecimal():
            raise ValueError('Invalid Orca content length')
        length = int(length)
        if length > MAX_BYTES:
            raise ValueError('Orca response exceeds size limit')

    body = response.read(MAX_BYTES + 1)
    if len(body) > MAX_BYTES or (length is not None and len(body) != length):
        raise ValueError('Oversized or incomplete Orca response')
    if encoding == 'gzip':
        try:
            with gzip.GzipFile(fileobj=BytesIO(body), mode='rb') as archive:
                body = archive.read(MAX_BYTES + 1)
        except (gzip.BadGzipFile, EOFError, zlib.error) as error:
            raise ValueError('Invalid Orca gzip response') from error
        if len(body) > MAX_BYTES:
            raise ValueError('Expanded Orca card exceeds size limit')
    return body


def installs() -> int:
    url = urlsplit(CATALOG_URL)
    connection = HTTPSConnection(url.hostname, timeout=5)
    try:
        connection.request('GET', url.path, headers=HEADERS)
        with connection.getresponse() as response:
            if response.status != 200:
                raise HTTPException(f'Orca returned HTTP {response.status}')
            body = _read_body(response)
    finally:
        connection.close()

    card = _Card()
    card.feed(body.decode('utf-8'))
    card.close()
    if not card.canonical or card.count is None:
        raise ValueError('Missing canonical Orca card or install count')
    return card.count
