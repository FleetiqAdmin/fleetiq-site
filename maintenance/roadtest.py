"""Static rendering of the reviewed technical subset. No raw session file is served."""
from pathlib import Path
from html import escape
import json

root = Path(__file__).parent
languages = ['ro','en','de','fr','it','es']
labels = {l:{} for l in languages}
for row in (root/'roadtest.txt').read_text().splitlines():
    key, *translations = row.split('|')
    assert len(translations) == 6 and all(translations)
    for lang, value in zip(languages,translations):
        assert key not in labels[lang]
        labels[lang][key] = escape(value)
data = json.loads((root/'measurements.json').read_text())
traces = data['traces']
plots = {
    'comp': (['ACCELERATION_COMPONENT'],100,'kW'),
    'wheel': (['TOTAL_WHEEL'],130,'kW'),
    'speed': (['GNSS_SPEED','OBD_SPEED'],110,'km/h'),
    'rpm': (['OBD_RPM'],3900,'rpm'),
    'load': (['OBD_LOAD'],100,'%')
}

def number(l, value, digits=2, fixed=False):
    s = f'{value:.{digits}f}'
    if not fixed and '.' in s:
        s = s.rstrip('0').rstrip('.')
    return (s if l == 'en' else s.replace('.',',')).replace('-', '−')

def power(l, kw):
    return f"{number(l,kw,2,True)} kW / {number(l,kw*data['ratio'],2,True)} {labels[l]['hp']}"

def render_chart(l, kind):
    t = labels[l]
    keys, maximum, unit = plots[kind]
    is_power = unit == 'kW'
    xlabel = t['time']+' (s)'
    ylabel = 'kW / '+t['hp'] if is_power else unit
    x = lambda ms: 94+764*ms/data['duration']
    y = lambda n: 263-222*n/maximum
    svg, ylabels, xlabels = [], [], []
    for i in range(5):
        ms, height = data['duration']*i/4, maximum*i/4
        label = number(l,height,1)
        if is_power:
            label += ' / '+number(l,height*data['ratio'],1)
        svg.append(f'<path class="gridline" d="M94 {y(height)}H858"/>')
        ylabels.insert(0,f'<span>{label}</span>')
        xlabels.append(f'<span style="left:{i*25}%">{number(l,ms/1000,1)}</span>')
    if is_power:
        for ms in data['windows']:
            svg.append(f'<path class="reject" d="M{x(ms):.3f} 268v9"/>')
    else:
        for ms,*_ in traces['ACCELERATION_COMPONENT']:
            svg.append(f'<path class="anchor" d="M{x(ms):.3f} 41V263"/>')
    readings = []
    legends = []
    for index,key in enumerate(keys):
        rows = traces[key]
        name = {'GNSS_SPEED':'GPS','OBD_SPEED':'OBD'}.get(key,t['uncertain'] if is_power else t[kind])
        css = 'plot-b' if index or kind=='wheel' else 'plot-a'
        legends.append(f'<span class="{css}">{name}</span>')
        svg.append(f'<g class="{css}">')
        previous = None
        for row in rows:
            ms,value = row[:2]
            px,py = x(ms),y(value)
            if is_power:
                low,high,err,first,last,samples = row[2:]
                svg.append(f'<path class="barline" d="M{px:.3f} {y(low):.3f}V{y(high):.3f}m-4 0h8M{px-4:.3f} {y(low):.3f}h8"/>')
                info = f"{power(l,value)} · {t['range']} {number(l,low)}–{number(l,high)} kW · {t['window']} {number(l,first/1000,3)}–{number(l,last/1000,3)} s · {samples} {t['samples']}"
            else:
                deviation,err = row[2:]
                if previous is not None and ms-previous[0]<=1750:
                    svg.append(f'<path class="trace" d="M{x(previous[0]):.3f} {y(previous[1]):.3f}L{px:.3f} {py:.3f}"/>')
                previous = row
                info = number(l,value,2,True)+' '+unit
                if deviation is not None:
                    info += ' ±'+number(l,deviation,3)+' '+unit
            info += f" · {t['timing']} ±{err} ms"
            readings.append((ms,px,py,name,info,css))
        svg.append('</g>')
    rows_html=[]
    for i,(ms,px,py,name,info,css) in enumerate(sorted(readings)):
        time=number(l,ms/1000,3,True)+' s'
        shape = '<path d="M-5 -5L5 5M-5 5L5 -5"/>' if is_power else ('<rect x="-4" y="-4" width="8" height="8"/>' if css=='plot-b' else '<circle r="4"/>')
        svg.append(f'<g class="dot {css}" transform="translate({px:.3f} {py:.3f})">{shape}</g>')
        rows_html.append(f'<tr><th scope="row">{time}</th><td>{name} · {info}</td></tr>')
    heading=t[kind]
    initial=0
    if is_power:
        initial=max(range(len(readings)),key=lambda i:traces[keys[0]][i][1])
    return f'''<figure class="tracebox" id="{kind}" data-initial="{initial}">
<figcaption><h3>{heading}</h3><div class="legend">{''.join(legends)}</div></figcaption>
<div class="plot-frame"><div class="y-axis"><b>{ylabel}</b>{''.join(ylabels)}</div>
<div class="field"><svg viewBox="94 41 764 222" preserveAspectRatio="none" role="img" aria-label="{heading} · {xlabel} · {ylabel}">{''.join(svg)}</svg>
<div class="x-axis">{''.join(xlabels)}<b>{xlabel}</b></div></div></div>
<div class="scrub" hidden><input type="range" min="0" max="{len(readings)-1}" step="1" value="{initial}" aria-label="{heading} · {xlabel}"><output></output></div>
<details><summary>{t['table']} ({len(readings)})</summary><div class="rawrows" tabindex="0" role="region" aria-label="{heading}">
<table aria-label="{heading}"><thead><tr><th scope="col">{xlabel}</th><th scope="col">{heading} · {ylabel}</th></tr></thead><tbody>{''.join(rows_html)}</tbody></table>
</div></details></figure>'''

def report(t,kind,base):
    url = f'{base}assets/guardian-{kind}.pdf'
    return f'''<div class="reportlinks"><a href="{url}">{t['read']} · PDF</a><a href="{url}" download>{t['save']} ↓</a><small>{t['ro']}</small></div>'''

def examples(l,base,manual=False):
    t=labels[l]
    stats=[]
    for k in ['comp','wheel']:
        ms,kw,*_ = max(traces[plots[k][0][0]],key=lambda r:r[1])
        stats.append(f'''<div><span>{t[k]}</span><strong>{power(l,kw)}</strong><small>{t['observed']} · {number(l,ms/1000,3)} s · {t['uncertain']}</small></div>''')
    if manual:
        return f'''<section class="road wrap"><h2>{t['title']}</h2><p>{t['intro']}</p><p>{t['compare']}</p>{render_chart(l,'speed')}<p>{t['explain']}</p><p>{t['limit']}</p><p>{t['tip']}</p>{render_chart(l,'wheel')}<a class="button" href="{base}{l}/tests.html">{t['open']} →</a></section>'''
    chips=''.join(f'<a href="#{key}">{t[key]}</a>' for key in plots)
    readings=''.join(f'<div><dt><small>01 {pid}</small>{t[pid]}</dt><dd>{number(l,n,2,n!=int(n))} {unit}</dd></div>' for pid,(n,unit) in data['parameters'].items())
    inventory=''.join(f'<div><dt>{t[key]} · {len(pids)}</dt><dd>{" · ".join(sorted(pids))}</dd></div>' for key,pids in [('declared',data['declared']),*data['inventory'].items()])
    return f'''<div class="road wrap"><section aria-labelledby="performance">
<p class="dateline">23.11.2026 · 162 {t['raw']} · {number(l,data['duration']/1000,3)} s</p><h2 id="performance">Guardian Performance</h2>
<div class="summary-pair">{''.join(stats)}</div><p>{t['explain']}</p><p>{t['limit']}</p>
<nav class="chartlinks" aria-label="Guardian">{chips}<a href="#check">Guardian Check</a></nav>
<p class="usage">{t['tip']}</p>{render_chart(l,'comp')}{render_chart(l,'wheel')}
<p>{t['compare']}</p>{render_chart(l,'speed')}{render_chart(l,'rpm')}{render_chart(l,'load')}
{report(t,'performance',base)}</section>
<section aria-labelledby="check"><p class="dateline">03.12.2026 · OBD-II</p><h2 id="check">Guardian Check</h2>
<h3>{t['partial']}</h3><p>{t['dtc']}</p><dl class="sensor-list">{readings}</dl>
<h3>ECU · PID</h3><p>{t['inventory']}</p><dl class="inventory">{inventory}</dl>
{report(t,'check',base)}</section></div>'''
