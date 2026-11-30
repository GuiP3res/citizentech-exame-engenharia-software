# CitizenTech — Alerta Cidadão

FIAP | Engenharia de Software | Exame 2026
Guilherme Verrillo Peres — RM 563981 — 2CCPH

MVP local de consulta regional e simulação de risco de alagamento. Dados fictícios; não constitui previsão oficial.

## Execução
Python 3.10+ (biblioteca padrão). Execute `python app.py` e abra http://127.0.0.1:8000. Testes: `python -m unittest -v`.

## Requisitos
RF01: consultar indicadores regionais. RF02: simular risco com chuva e histórico. RF03: apresentar alerta de risco alto. RNF: interface responsiva e validação de entradas.

Regra didática: min(100, chuva + 10 × histórico); baixo <30, moderado <70, alto >=70.

## Gestão
[Trello](https://trello.com/b/s71IgMOt/exame-engenharia-de-software-citizentech-mvp). Prazo: 02/12/2026. Sem implantação em produção. Dados reais e mapa geográfico ficam fora do MVP.
