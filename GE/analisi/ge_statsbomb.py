"""Lettura di una gara StatsBomb Open Data. Nessun caricamento di dati locali."""
import re
from math import isfinite
import requests

REVISION = "4b73468fc5b0f1950f9f66fada70ad3a4f9327cb"
ROOT = f"https://raw.githubusercontent.com/snvvbgp847-maker/open-data/{REVISION}/data/events/"


def fetch(match_id):
    if not re.fullmatch(r'[1-9][0-9]{0,9}', str(match_id)):
        raise ValueError('ID StatsBomb non valido.')
    try:
        response = requests.get(ROOT+str(match_id)+'.json',timeout=(6,30))
        response.raise_for_status()
        return response.json()
    except (requests.RequestException,ValueError) as err:
        raise ValueError('Partita non raggiungibile. Verifica l’ID o importa il JSON eventi locale.') from err


def position(p):
    if not isinstance(p, list) or len(p)<2 or not all(type(v) in (int,float) and isfinite(v) for v in p[:2]):
        return None
    if 0<=p[0]<=120 and 0<=p[1]<=80:
        return (p[0]*105/120, p[1]*68/80)


def summarize(events):
    if not isinstance(events,list) or not events:
        raise ValueError("Seleziona un JSON dalla cartella data/events di StatsBomb.")
    sides={}
    seen=set()
    for e in events:
        if not isinstance(e,dict) or not isinstance(e.get('team'),dict) or not isinstance(e.get('type'),dict):
            raise ValueError("Formato StatsBomb eventi non riconosciuto.")
        if e.get('period')==5:
            continue
        key=e.get('id')
        if key and key in seen:
            continue
        if key:
            seen.add(key)
        team=e['team']['name']
        if not isinstance(team,str) or not team.strip():
            raise ValueError('Squadra mancante.')
        d=sides.setdefault(team,dict(team=team,shots=0,points=[],xg=[],passes=0,complete=0,entries=[]))
        kind=e['type']['name']
        start=position(e.get('location'))
        if kind=='Shot':
            d['shots']+=1
            if start:
                d['points'].append(start)
            xg=e['shot'].get('statsbomb_xg')
            if type(xg) in (int,float) and 0<=xg<=1:
                d['xg'].append(xg)
        if kind=='Pass':
            d['passes']+=1
            if not e['pass'].get('outcome'):
                d['complete']+=1
                end=position(e['pass'].get('end_location'))
                if start and end and start[0]<70<=end[0]:
                    d['entries'].append([start,end])
    if len(sides)!=2:
        raise ValueError('Servono gli eventi di due squadre di una sola gara.')
    for d in sides.values():
        d['xg_count']=len(d['xg'])
        d['xg']=round(sum(d['xg']),2) if d['xg'] else None
    return list(sides.values())
