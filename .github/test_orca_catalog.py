import gzip
import unittest
from http.client import HTTPException, HTTPMessage
from io import BytesIO
from unittest.mock import patch

import orca_catalog


URL = 'https://orca.dev/plugins/narimanisakhanov-creator/orca-xlsx-editor'
CANONICAL = f'<link href="{URL}" rel="canonical">'
COUNT = '<span data-install-count="126">126 installs</span>'


class CatalogTests(unittest.TestCase):
    def fetch(self, html, media_type='text/html; charset=utf-8', status=200, headers=()):
        response = BytesIO(html.encode() if isinstance(html, str) else html)
        response.status = status
        response.headers = HTTPMessage()
        response.headers['Content-Type'] = media_type
        for name, value in headers:
            response.headers[name] = value
        if status == 302:
            response.headers['Location'] = 'https://example.org/other'
        with patch('orca_catalog.HTTPSConnection') as connect:
            connection = connect.return_value
            connection.getresponse.return_value = response
            try:
                return orca_catalog.installs()
            finally:
                self.assertEqual(connect.call_args.args[0], 'orca.dev')
                connection.request.assert_called_once_with(
                    'GET', '/plugins/narimanisakhanov-creator/orca-xlsx-editor',
                    headers={'Accept-Encoding': 'gzip', 'User-Agent': 'GitHub-profile-sync/1.0',
                             'Accept': 'text/html'})

    def test_reads_only_attribute_including_zero(self):
        self.assertEqual(self.fetch(CANONICAL + COUNT), 126)
        html = CANONICAL + f'<!--{COUNT}--><script>"{COUNT}"</script>'
        self.assertEqual(self.fetch(html + '<span data-install-count="0">126 installs</span>'), 0)

    def test_missing_duplicate_or_invalid_count(self):
        for body in ('126 installs', COUNT * 2, '<span data-install-count>',
                     '<span data-install-count="1" data-install-count="2">',
                     '<div data-install-count="126">',
                     '<span data-install-count="-1">', '<span data-install-count="1.5">',
                     '<span data-install-count="１２６">', '<span data-install-count="">'):
            with self.subTest(body=body), self.assertRaises(ValueError):
                self.fetch(CANONICAL + body)

    def test_requires_one_exact_canonical_card(self):
        other = CANONICAL.replace('orca-xlsx-editor', 'orca-xlsx-editor-other')
        for links in ('', other, CANONICAL * 2, CANONICAL + other,
                      CANONICAL.replace('canonical', 'alternate'),
                      f'<link rel="canonical" href="{URL}" href="/other">'):
            with self.subTest(links=links), self.assertRaises(ValueError):
                self.fetch(links + COUNT)

    def test_rejects_non_html_and_oversized_body_even_with_valid_prefix(self):
        with self.assertRaises(ValueError):
            self.fetch(CANONICAL + COUNT, 'text/plain')
        with self.assertRaises(ValueError):
            self.fetch(CANONICAL + COUNT + ' ' * orca_catalog.MAX_BYTES)

    def test_complete_encoded_responses(self):
        body = (CANONICAL + COUNT).encode()
        for encoding, wire in [('identity', body), ('gzip', gzip.compress(body))]:
            headers = [('Content-Encoding', encoding), ('Content-Length', str(len(wire)))]
            with self.subTest(encoding=encoding):
                self.assertEqual(self.fetch(wire, headers=headers), 126)
        self.assertEqual(self.fetch(gzip.compress(body), headers=[
            ('Content-Encoding', 'gzip'), ('Transfer-Encoding', 'chunked')]), 126)

    def test_unreliable_headers(self):
        body = CANONICAL + COUNT
        length = ('Content-Length', str(len(body)))
        for headers in ([('Content-Length', str(len(body) + 1))],
                        [('Content-Length', 'bad')], [length, length],
                        [length, ('Transfer-Encoding', 'chunked')],
                        [('Content-Range', 'bytes 0-5/100')], [('Transfer-Encoding', 'deflate')],
                        [('Content-Encoding', 'br')],
                        [('Content-Encoding', 'identity'), ('Content-Encoding', 'gzip')]):
            with self.subTest(headers=headers), self.assertRaises(ValueError):
                self.fetch(body, headers=headers)

    def test_invalid_or_oversized_gzip(self):
        body = (CANONICAL + COUNT).encode()
        wire = gzip.compress(body)
        expanded = body.ljust(orca_catalog.MAX_BYTES + 1)
        for name, data in [('not gzip', body), ('truncated', wire[:-1]),
                           ('invalid deflate', wire[:10] + b'\x07' + wire[11:]),
                           ('bad checksum', wire[:-8] + bytes(8)), ('junk', wire + b'junk'),
                           ('expanded limit', gzip.compress(expanded)),
                           ('wire limit', gzip.compress(expanded[:-1], compresslevel=0))]:
            with self.subTest(name=name), self.assertRaises(ValueError):
                self.fetch(data, headers=[('Content-Encoding', 'gzip')])

    def test_does_not_follow_redirect_or_use_redirect_body(self):
        with self.assertRaises(HTTPException):
            self.fetch(CANONICAL + COUNT, status=302)
