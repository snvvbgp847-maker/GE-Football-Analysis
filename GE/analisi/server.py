"""Cruscotto GE a utente singolo. Ascolto solo su loopback."""
import json
import secrets
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock

import ge_kloppy
import ge_mplsoccer
import ge_penaltyblog
import ge_statsbomb

ROOT=Path(__file__).resolve().parent
TOKEN=secrets.token_urlsafe(32)
PLOT_LOCK=Lock()


def run(data):
    op=data['op']
    if op=='session':
        if not data['events']:
            raise ValueError('Apri una sessione con eventi.')
        tags=ge_kloppy.timeline(data['xml'])
        with PLOT_LOCK:
            chart=ge_mplsoccer.session(data['events'],data['side'],data['phase'])
        return dict(tags=tags,chart=chart)
    if op=='statsbomb':
        events=data['events'] if 'events' in data else ge_statsbomb.fetch(data['id'])
        sides=ge_statsbomb.summarize(events)
        with PLOT_LOCK:
            for d in sides:
                d['entries_n']=len(d['entries'])
                d['png']=ge_mplsoccer.plot(d.pop('points'),d.pop('entries'))
        return sides
    if op=='season':
        return ge_penaltyblog.estimate(data['csv'],data['home'],data['away'],data['cutoff'])
    raise ValueError('Operazione sconosciuta.')


def page():
    html=(ROOT.parent/'GE_Football_Analysis.html').read_text(encoding='utf8')
    js=(ROOT/'pannello.js').read_text(encoding='utf8')
    js=js.replace('__GE_KEY__',TOKEN).replace('__GE_SAMPLE__',json.dumps((ROOT/'esempio.csv').read_text()))
    return (html.replace("connect-src 'none'", "connect-src 'self'")
            .replace("'Report staff'];","'Report staff','Dati avanzati'];")
            .replace('team,pre,report][i]', 'team,pre,report,advanced][i]')
            .replace('</script>',js+'\n</script>')).encode()


class Handler(BaseHTTPRequestHandler):
    def send(self,status,data,mime='application/json'):
        self.send_response(status)
        self.send_header('Content-Type',mime+'; charset=utf-8')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('X-Frame-Options','DENY')
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def valid_host(self):
        return self.headers.get('Host')==f'127.0.0.1:{self.server.server_port}'

    def do_GET(self):
        if not self.valid_host() or self.path!='/':
            return self.send(404,b'{}')
        self.send(200,page(),'text/html')

    def do_POST(self):
        if (not self.valid_host() or self.path!='/analisi' or
            self.headers.get('Origin')!='http://'+self.headers.get('Host') or
            self.headers.get('X-GE')!=TOKEN or self.headers.get_content_type()!='application/json'):
            return self.send(403,b'{}')
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=32_000_000:
                raise ValueError('Richiesta vuota o superiore a 32 MB.')
            result=run(json.loads(self.rfile.read(n)))
            output=json.dumps(result,allow_nan=False).encode()
        except ValueError as exc:
            return self.send(400,json.dumps({'error':str(exc)[:240]}).encode())
        except Exception:
            return self.send(400,json.dumps({'error':'Formato non valido. Verifica campi e tipo di file.'}).encode())
        self.send(200,output)


if __name__=='__main__':
    if '--test' in sys.argv:
        print('Moduli importati.')
        sys.exit(0)
    try:
        http=ThreadingHTTPServer(('127.0.0.1',8765),Handler)
    except OSError:
        sys.exit('Porta 8765 occupata. Verifica se GE è già aperto nel browser.')
    with http:
        url='http://127.0.0.1:8765/'
        print('GE Football Analysis ·',url,'· Ctrl+C per chiudere',flush=True)
        if '--no-browser' not in sys.argv:
            webbrowser.open(url)
        try:
            http.serve_forever()
        except KeyboardInterrupt:
            pass
