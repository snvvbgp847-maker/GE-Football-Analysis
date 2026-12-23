"""Normalizzazione dei tag Sportscode. I dati restano sul dispositivo."""
from io import BytesIO
from kloppy import sportscode


def timeline(xml):
    if not isinstance(xml, str) or '<!' in xml or len(xml)>12_000_000:
        raise ValueError("Usa XML Sportscode senza dichiarazioni DTD.")
    try:
        records = sportscode.load(BytesIO(xml.encode('utf-8'))).records
    except Exception as exc:
        raise ValueError("XML non leggibile in Kloppy. Verifica ID, code, start ed end.") from exc
    groups = {}
    seen = set()
    for r in records:
        a, b = r.timestamp.total_seconds(), r.end_timestamp.total_seconds()
        if a < 0 or a > b or not r.code.strip():
            raise ValueError("Intervallo invertito o tag senza nome.")
        team = str(r.labels.get('Team', 'Da verificare'))
        key = (team, r.code, a, b, repr(r.labels))
        if key in seen:
            continue
        seen.add(key)
        groups.setdefault((team, r.code), []).append((a, b))
    if not groups:
        raise ValueError("Nessuna azione nella sessione.")
    result = []
    it = dict(Corner='Angolo', Shot='Tiro', Penalty='Rigore', Goal='Gol')
    it['Free kick'] = 'Punizione'
    for (team, code), spans in sorted(groups.items()):
        stop = seconds = 0
        for a,b in sorted(spans):
            seconds += max(0, b - max(stop, a))
            stop = max(stop, b)
        result.append([team, it.get(code, code), len(spans), round(seconds, 2)])
    return dict(rows=result, total=len(seen), duplicates=len(records)-len(seen))
