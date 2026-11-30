from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
from html import escape
import re
DATA={'Jaguaré':(35,2),'Pinheiros':(65,3),'Lapa':(12,0)}
def risco(chuva,historico):
    if not 0<=chuva<=300 or not 0<=historico<=10: raise ValueError('Valores fora da faixa')
    pontos=min(100,chuva+10*historico)
    return ('Alto' if pontos>=70 else 'Moderado' if pontos>=30 else 'Baixo',pontos)
def pagina(regiao='',chuva='',historico=''):
    resultado='Selecione uma região ou simule um cenário.'
    if regiao:
        try:
            c,h=DATA[regiao] if chuva=='' and historico=='' else (float(chuva),int(historico))
            nivel,p=risco(c,h)
            resultado=f'{escape(regiao)}: {nivel} ({p:g}/100). '+('Alerta simulado: consulte canais oficiais e evite áreas alagadas.' if nivel=='Alto' else 'Sem alerta alto neste cenário simulado.')
        except (ValueError,KeyError,OverflowError): resultado='Entrada inválida. Informe chuva de 0 a 300 e histórico inteiro de 0 a 10.'
    cards=''.join(f'<article class="region"><div class="regiontop"><span class="pin">⌖</span><span class="pill {risco(c,h)[0].lower()}">{risco(c,h)[0]}</span></div><h3>{r}</h3><small>Índice de risco simulado</small><div class="score">{risco(c,h)[1]:g}<small>/100</small></div><div class="track"><i class="{risco(c,h)[0].lower()}" style="width:{risco(c,h)[1]}%"></i></div><div class="details"><span>Chuva <b>{c} mm</b></span><span>Histórico <b>{h}</b></span></div><a href="?regiao={r}#simulador">Consultar região →</a></article>' for r,(c,h) in DATA.items())
    options=''.join(f'<option {"selected" if r==regiao else ""}>{r}</option>' for r in DATA)
    template=Path(__file__).with_name('dashboard.html').read_text(encoding='utf-8')
    values={'CARDS':cards,'OPTIONS':options,'CHUVA':escape(chuva,quote=True),'HISTORICO':escape(historico,quote=True),'RESULTADO':resultado,'STATUS':'alto' if 'Alerta simulado:' in resultado else 'moderado' if 'Entrada inválida' in resultado else 'baixo' if regiao else 'neutral'}
    return re.sub(r'@@([A-Z]+)@@',lambda m:values[m.group(1)],template)
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        q=parse_qs(urlparse(self.path).query, keep_blank_values=True); body=pagina(*(q.get(k,[''])[0] for k in ('regiao','chuva','historico'))).encode(); self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.end_headers(); self.wfile.write(body)
if __name__=='__main__': HTTPServer(('127.0.0.1',8000),Handler).serve_forever()
