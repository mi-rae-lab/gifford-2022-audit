#!/usr/bin/env python3
"""Check map labels and aggregate image readings. No child coordinates are needed."""
from pathlib import Path
import argparse
import csv
import hashlib
import io
import subprocess
import tempfile

BASE = Path(__file__).resolve().parents[1] / 'data'
SHA = 'ec6610b795905047ff3c551eca81fbcce8441b83093c83da09443209112f77fb'
DOI = '10.1121/10.0013428'
PMC = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/'
TASKS = ['CNC', 'BabyBio']
MAPS = ['CIS4', 'CIS8', 'CIS12', 'CIS16', 'M16']
CODES = ['A', 'B', 'D', 'AB', 'BD', 'ABD']
NAMES = ['above', 'between', 'below']
MODES = [('1pp', ''), ('stroke', '_stroke'), ('2pp', '_2pp')]


def require(test, message):
    if not test:
        raise ValueError(message)


def read(name):
    with (BASE / name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def output(name, rows, write):
    f = io.StringIO()
    writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    content = f.getvalue().encode('utf-8')
    path = BASE / name
    if write:
        path.write_bytes(content)
    else:
        require(path.read_bytes() == content, 'Recomputed aggregate mismatch in ' + name)


def check_maps():
    raw = read('fig1.csv')
    ids = [list(range(22, 0, -1)), [21,20,19,17,16,15,13,12,11,9,8,7,5,4,3,1],
           [22,21,19,17,15,13,11,9,7,5,4,3], [22,19,16,13,10,7,4,1], [20,14,8,2]]
    require(len(raw) == 62, 'Figure 1 band count')
    for n, (name, electrodes) in enumerate(zip(['all on 16-of-m','16 CIS','12 CIS','8 CIS','4 CIS'], ids), 1):
        r = [a for a in raw if a['map'] == name]
        require([int(k['electrode']) for k in r] == electrodes, name+' contact order')
        require(all(k['panel'] == f'row {n} from top' and int(k['band_from_left']) == j for j,k in enumerate(r,1)), 'map labels')
        lo = [int(k['low_edge']) for k in r]
        hi = [int(k['high_edge']) for k in r]
        require(lo[0] == 188 and hi[-1] == 7938 and lo[1:] == hi[:-1] and all(a < b for a,b in zip(lo,hi)), 'Frequency allocation')


def bands(pdf):
    """Recover outer blue bars from the article's native RGB raster via Poppler."""
    require(hashlib.sha256(pdf.read_bytes()).hexdigest() == SHA, 'This calibration requires the PMC PDF used here')
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(['pdfimages','-f','4','-l','4',str(pdf.resolve()),str(Path(tmp)/'fig')], check=True)
        raw = (Path(tmp)/'fig-000.ppm').read_bytes()
    tag, dims, limit, pixels = raw.split(b'\n', 3)
    require((tag,dims,limit,len(pixels)) == (b'P6',b'1473 463',b'255',1473*463*3), 'PPM format')
    def rgb(x,y):
        start = 3 * (1473*y+x)
        return pixels[start:start+3]
    def blue(x,y):
        r,g,b = rgb(x,y)
        return b - max(r,g) > 110
    result = []
    for xc in [210,317,424,531,638,923,1029,1136,1243,1350]:
        hits = [sum(blue(x,y) for x in range(xc-16,xc+17)) for y in range(463)]
        parts = []
        for i,v in enumerate(hits):
            if v >= 24:
                if not parts or i > parts[-1][-1]+1:
                    parts.append([])
                parts[-1].append(i)
        centers = [sum(j*hits[j] for j in group)/sum(hits[j] for j in group) for group in parts]
        require(len(centers) >= 2, 'Blue cap not found')
        # The lower cap of the first BabyBio bar is outside the visible range.
        result.append((centers[0],centers[-1]))
    return result


def figure_two(pdf):
    expected = [(292,313.5,335),(131,190,250),(110,147.5,185),(114.5,135,155),(80,104,128),
                (278,330,None),(104,153.5,203),(74,115,157),(78,112.5,147.5),(72.5,100,128)]
    if pdf:
        for (top,mid,bot),(first,last) in zip(expected,bands(pdf)):
            require(abs(first-top) < 0.65 and abs(last-(mid if bot is None else bot)) < 0.65, 'Blue bar check')
    reported = ['16.6','56.8','70.6','74.8','84.8','14.3','73.0','85.4','86.5','90.7']
    symbols = ['', '***','**','ns','**', '', '****','*','ns','*']
    bounds = {'':'', '*':'p < 0.05','**':'p < 0.01','***':'p < 0.001','****':'p < 0.0001','ns':'p > 0.05'}
    rows = []
    for i,(top,mid,bot) in enumerate(expected):
        zero,full = [(364.6,57.45),(372.91,72.30)][i//5]
        slope = 100/(zero-full)
        mean = (zero-mid)*slope
        sd = ((mid-top) if bot is None else (bot-top)/2)*slope
        require(abs(mean-float(reported[i])) < 1.6, 'Figure 2 mean discrepancy')
        rows.append(dict(id='F2-'+str(i+1),task=TASKS[i//5],panel=['left','right'][i//5],
                         condition=MAPS[i%5],reported_mean_pct=reported[i],y0_px=zero,y100_px=full,
                         upper_y_px=top,marker_y_px=mid,lower_y_px='' if bot is None else bot,
                         mean_pct_est=f'{mean:.2f}',sd_pp_est=f'{sd:.2f}',mean_tolerance_pp='1.6',
                         sd_tolerance_pp='2.0' if bot is None else '1.1',
                         sd_method='Upper arm only' if bot is None else 'Half cap span',
                         error_bar='±1 SD',versus=MAPS[i%5-1] if i%5 else '',symbol=symbols[i],
                         caption_threshold=bounds[symbols[i]],test_scale='RAU',
                         doi=DOI,source='PMC9488908 PDF p. 4, Fig. 2 and §§3.1–3.2',url=PMC+'#f2'))
    return rows


def line_value(knots, x):
    if x <= knots[0][0]:
        return knots[0][1]
    for (x0,y0),(x1,y1) in zip(knots, knots[1:]):
        if x <= x1:
            return y0 + (x-x0)*(y1-y0)/(x1-x0)
    return knots[-1][1]


def classify(x, y, upper, lower, mode):
    # Positive y is better. Shared tick calibration is used for marks and lines.
    gap = 0 if mode == 'nominal' else 2
    width = {'nominal':0, 'stroke':0, '1pp':1, '2pp':2}[mode]
    hi,lo = y+gap+width,y-gap-width
    flags = [hi > line_value(upper,x-width),
             lo <= line_value(upper,x+width) and hi >= line_value(lower,x-width),
             lo < line_value(lower,x+width)]
    return ''.join(letter for letter,flag in zip('ABD',flags) if flag)


def validate_picks(picks, axis, task, column, lines, tallies):
    # Independent local rereading may differ. Only report total panel agreement.
    seq = [p for p in picks if p['task']==task and int(p['column'])==column]
    agrees = True
    for mode, tallies_here in tallies.items():
        counts = {code:0 for code in CODES}
        for p in seq:
            x = 100*(float(p['x_px'])-float(axis['x0_px']))/float(axis['x_extent_px'])
            y = 100*(float(axis['y0_px'])-float(p['y_px']))/float(axis['y_extent_px'])
            require(0<=x<=100 and 0<=y<=100, 'Center outside panel')
            counts[classify(x,y,*lines,mode)] += 1
        agrees &= all(counts[code]==int(tallies_here[code]) for code in CODES)
    return agrees


def figure_three(local_file=None):
    data = read('fig3_tallies.csv')
    axes = read('fig3_axes.csv')
    require(len(data) == 40 and len(axes) == 10, 'Figure 3 input size')
    limits = read('fig3_limits.csv')
    if local_file:
        with local_file.open(encoding='utf-8',newline='') as f:
            local = csv.DictReader(f)
            require(local.fieldnames==['task','column','x_px','y_px'], 'Only unlinked center picks are supported')
            picks = list(local)
            require(all(p['task'] in TASKS and 1<=int(p['column'])<=5 for p in picks),'Panel labels')
        matched = 0
    out = []
    for i,task in enumerate(TASKS):
        lines = []
        for line in ('upper','lower'):
            knots = [(int(k['x_pct']),int(k['y_pct_est'])) for k in limits if k['task']==task and k['line']==line]
            require(knots[0][0] == 0 and knots[-1][0] == 100 and
                    all(x1>x0 and y1>=y0 for (x0,y0),(x1,y1) in zip(knots,knots[1:])), 'Reference curve')
            lines.append(knots)
        require(all(line_value(lines[0],x)>=line_value(lines[1],x) for x in range(101)), 'Envelope order')
        require(classify(50,50,*lines,'nominal')=='B' and
                classify(50,line_value(lines[0],50),*lines,'nominal')=='B' and
                classify(50,line_value(lines[0],50),*lines,'stroke')=='AB', 'Boundary convention')
        for j,y in enumerate(['CIS12','CIS16','M8','M16','M16'],1):
            def here(row):
                return row['task'] == task and row['column'] == str(j)
            axis, = [z for z in axes if here(z)]
            for coord,scale in [('x',184),('y',123)]:
                require(abs(float(axis[coord+'_extent_px'])-scale)<1 and float(axis[coord+'_max_interior_tick_residual_px'])<=0.55,'Axis calibration')
            r = {a['mode']:a for a in data if here(a)}
            if local_file:
                matched += int(validate_picks(picks,axis,task,j,lines,r))
            nominal = r['nominal']
            n = sum(int(nominal[k]) for k in 'ABD')
            extra = 10-n
            reported = [[3,4,7,8,''],[4,5,7,8,'']][i][j-1]
            result = dict(task=task,column=j,x='CIS8' if j<5 else 'M8',y=y,reported=reported,visible=n,hidden=extra)
            require(0<n<=10 and len(r)==4,'Marker count')
            for mode,suffix in MODES:
                a = r[mode]
                h = a['overlap_options']
                counts = {c:int(a[c]) for c in CODES}
                require(sum(counts.values())==n and min(counts.values())>=0,'Visible tally')
                require(h == nominal['overlap_options'] and (h in ['AB','ABD'] if extra else not h),'Overlap rule')
                for code,label in zip('ABD',NAMES):
                    lower = counts[code]
                    upper = sum(counts[c] for c in CODES if code in c) + (extra if code in h else 0)
                    result[label+'_lo'+suffix] = lower
                    result[label+'_hi'+suffix] = upper
            for code,label in zip('ABD',NAMES):
                result['nominal_'+label] = int(nominal[code])
                result[label+'_hi_unrestricted'] = result[label+'_hi'] + (extra if code not in nominal['overlap_options'] else 0)
                lo,hi=label+'_lo',label+'_hi'
                require(result[lo+'_2pp']<=result[lo]<=result[lo+'_stroke']<=int(nominal[code])<=result[hi+'_stroke']<=result[hi]<=result[hi+'_2pp']<=10, 'Nested sensitivity')
            result.update(id='F3-'+str(5*i+j),doi=DOI,source='PMC9488908 Fig. 3, PDF p. 5. Text §3.3 p. 4.',
                          url=PMC+'#f3',unit='children',status='Visual outer bounds conditional on 10 plotted. Nominal counts cover resolved representatives only.')
            out.append(result)
    if local_file:
        print(f'Local center readings match all aggregate tallies in {matched} of 10 panels.')
        require(matched==10, 'Local reading differs from aggregate inputs. Inspect visually.')
    return out


def check_display_tables():
    figures = (BASE.parent / 'FIGURE_AUDIT.md').read_text(encoding='utf-8')
    signals = (BASE.parent / 'SIGNAL_METHODS.md').read_text(encoding='utf-8')

    def cells(source, prefix, min_commas=0):
        lines = [line for line in source.splitlines()
                 if line.startswith('| '+prefix+' |') and line.count(',')>=min_commas]
        require(len(lines)==1, 'Missing or duplicate display row '+prefix)
        return [v.strip() for v in lines[0].strip('|').split('|')]

    require('**±1 SD**' in figures, 'Figure 2 uncertainty type')
    for j,label in enumerate(['M16 example','CIS16','CIS12','CIS8','CIS4'],1):
        v = cells(signals,label,4)
        rows = [row for row in read('fig1.csv') if row['panel']==f'row {j} from top']
        contacts = '22 down through 1' if j==1 else ', '.join(row['electrode'] for row in rows)
        edges = ', '.join([rows[0]['low_edge']]+[row['high_edge'] for row in rows])
        require(v[1:]==[contacts,edges], 'Figure 1 band display')
    for row in read('fig2.csv'):
        v = cells(figures, row['task']+' | '+row['condition'])
        require(v[2:4]==[row['reported_mean_pct'],row['mean_pct_est']], 'Figure 2 mean display')
        require(v[4].split()[0]==row['sd_pp_est'], 'Figure 2 SD display')
        require(v[5].strip(chr(96))==(row['symbol'] or '—'), 'Figure 2 symbol display')
    for r in read('fig3.csv'):
        v = cells(figures, r['task']+' '+r['column'])
        require(v[1]==r['x']+' → '+r['y'] and v[2]==(r['reported'] or '—'), 'Figure 3 labels')
        require(v[3]=='/'.join(r['nominal_'+name] for name in NAMES) and v[4]==r['hidden'], 'Figure 3 readings')
        def span(category, suffix=''):
            a,b = r[category+'_lo'+suffix],r[category+'_hi'+suffix]
            return a if a==b else a+'–'+b
        require(v[5:]==[span(k) for k in NAMES]+[span('above','_stroke'),span('above','_2pp')], 'Figure 3 range display')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf',type=Path,help='Check native Figure 2 cap positions on the locally supplied PMC PDF.')
    parser.add_argument('--write',action='store_true',help='Regenerate the two derived aggregate CSVs.')
    parser.add_argument('--private-picks',type=Path,help='Compare locally supplied unlinked marker readings with the published aggregate tallies.')
    args = parser.parse_args()
    check_maps()
    output('fig2.csv',figure_two(args.pdf),args.write)
    output('fig3.csv',figure_three(args.private_picks),args.write)
    check_display_tables()
    print('Figure 1 map checks, Figure 2 geometry and Figure 3 aggregate tallies passed.')
    print('Native Figure 2 cap check passed.' if args.pdf else 'Native PDF pixels not tested in this invocation.')
