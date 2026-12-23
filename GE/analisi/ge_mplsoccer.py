"""Mappe in coordinate metriche per i tag GE e le azioni StatsBomb."""
from base64 import b64encode
from io import BytesIO
from math import isfinite
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mplsoccer import Pitch


def valid(p):
    return (len(p) == 2 and all(type(v) in (float, int) and isfinite(v) for v in p)
            and 0 <= p[0] <= 105 and 0 <= p[1] <= 68)


def plot(points, passes=None):
    points = [p for p in points if valid(p)]
    passes = [(a,b) for a,b in (passes or []) if valid(a) and valid(b)]
    if not points and not passes:
        return None
    pitch = Pitch(pitch_type='custom', pitch_length=105, pitch_width=68,
                  pitch_color='#103248', line_color='#c6dee6', line_zorder=3,
                  linewidth=1.1, pad_left=1, pad_right=1, pad_top=1, pad_bottom=1)
    fig,ax = pitch.draw(figsize=(9,5.9))
    try:
        fig.set_facecolor('#103248')
        if passes:
            x,y,u,v = zip(*[(a,68-b,c,68-d) for (a,b),(c,d) in passes])
            pitch.arrows(x,y,u,v,ax=ax,color='#61d9eb',alpha=.6,width=1.6,
                         headwidth=4, headlength=4,zorder=4)
        if points:
            x,y = zip(*points)
            y = [68-t for t in y]
            if not passes:
                bins = pitch.bin_statistic(x,y,statistic='count',bins=(6,3))
                pitch.heatmap(bins,cmap='Blues',ax=ax,alpha=.5)
            pitch.scatter(x,y,ax=ax,color='#daff67',edgecolors='#102739',
                          linewidths=.9,s=65 if passes else 42,zorder=5)
        buf=BytesIO()
        fig.savefig(buf,format='png',dpi=145,bbox_inches='tight',pad_inches=.05)
        return b64encode(buf.getvalue()).decode('ascii')
    finally:
        plt.close(fig)


def session(events, side, category):
    chosen = [e for e in events if (side == -1 or e['side']==side)
              and (category == -1 or e['p']==category)]
    coords = [(e.get('x'),e.get('y')) for e in chosen]
    return dict(total=len(chosen), located=sum(map(valid,coords)), png=plot(coords))
