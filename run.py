#!/usr/bin/env python3
"""Open the portfolio locally in a browser."""
import argparse
from pathlib import Path
import os
import sys
import threading
import webbrowser

def main():
    if sys.version_info < (3, 10):
        sys.exit('Use Python 3.10 or newer, or open the offline HTML file.')
    source = Path(__file__).resolve().parent
    sys.path.insert(0, str(source))
    sys.dont_write_bytecode = True
    parser = argparse.ArgumentParser(description='Open Zeeshan Hassan’s Django portfolio on this computer.')
    parser.add_argument('--port', type=int, help='Use a specific local port instead of choosing one automatically')
    parser.add_argument('--no-browser', action='store_true', help='Print the address without opening a browser')
    parser.add_argument('--check', action='store_true', help='Check all pages and exit without opening a port')
    args = parser.parse_args()
    os.environ['DJANGO_SETTINGS_MODULE'] = 'portfolio.settings'
    os.environ['PORTFOLIO_HOSTS'] = 'localhost,127.0.0.1,[::1]'
    try:
        from portfolio.wsgi import application
    except ModuleNotFoundError as exc:
        if exc.name == 'django':
            sys.exit('Django is missing. Install the dependencies in source/requirements.txt.')
        raise
    if args.check:
        from django.core.management import call_command
        from django.test import Client
        from showcase.content import PROJECTS
        from showcase.views import FILES
        call_command('check')
        client = Client(HTTP_HOST='localhost')
        pages = ['/', '/resume/', '/?area=web', '/?area=vision']
        pages += ['/work/' + p['slug'] + '/' for p in PROJECTS]
        pages += ['/assets/' + f for f in FILES]
        for url in pages:
            response = client.get(url)
            if response.status_code != 200:
                raise SystemExit('HTTP check failed for ' + url)
            if response.streaming:
                body = b''.join(response.streaming_content)
            else:
                body = response.content
            if not body or (url == '/resume/' and not body.startswith(b'%PDF')):
                raise SystemExit('Content check failed for ' + url)
        print(f'OK. All {len(pages)} pages, filters and assets passed.')
        return
    from socketserver import ThreadingMixIn
    from wsgiref.simple_server import make_server, WSGIServer, WSGIRequestHandler

    class PortfolioServer(ThreadingMixIn, WSGIServer):
        daemon_threads = True

    class LocalRequest(WSGIRequestHandler):
        def address_string(self):
            return self.client_address[0]

        def log_message(self, fmt, *values):
            if sys.stderr and len(values)>1 and str(values[1]) not in ('200','304'):
                super().log_message(fmt, *values)

    if args.port is not None and not 0 <= args.port <= 65535:
        parser.error('The port must be in the range 0 to 65535.')
    try:
        httpd = make_server('127.0.0.1', args.port or 0, application, PortfolioServer, LocalRequest)
    except OSError as error:
        sys.exit('Could not open the local port. Try again without --port. ' + str(error))
    url = f'http://127.0.0.1:{httpd.server_port}/'
    if sys.stdout:
        print('\nZeeshan Hassan | Django portfolio\n' + url, flush=True)
        print('Leave this window open while viewing. Press Ctrl+C to stop.\n', flush=True)
    if not args.no_browser:
        t = threading.Timer(.35, webbrowser.open, [url])
        t.daemon = True
        t.start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()

if __name__ == '__main__':
    main()

