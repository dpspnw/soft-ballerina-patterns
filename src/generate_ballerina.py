#!/usr/bin/env python3
"""Experimental soft-ballerina cutting pattern from the companion Excel workbook.
Usage: python generate_ballerina.py ballerina_pattern_calculator.xlsx [output.pdf]
Requires: pip install openpyxl numpy shapely reportlab
LibreOffice is used to recalculate Excel formulas automatically if installed;
otherwise save the workbook in Excel first to refresh formula caches.
"""
import sys,math,tempfile,subprocess,shutil,argparse
from pathlib import Path
import numpy as np
from openpyxl import load_workbook
from shapely.geometry import Polygon
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.units import mm

def read_excel(path):
    path=Path(path).resolve()
    if not path.exists(): raise FileNotFoundError(path)
    source=path
    with tempfile.TemporaryDirectory() as td:
        if shutil.which('libreoffice'):
            # Recalculate a copy; never modify the original workbook.
            source=Path(td)/path.name
            shutil.copy2(path,source)
            out=Path(td)/'recalc';out.mkdir()
            cmd=['libreoffice','-env:UserInstallation=file://'+td+'/lo_profile','--headless','--convert-to','xlsx','--outdir',str(out),str(source)]
            p=subprocess.run(cmd,capture_output=True,text=True,timeout=90)
            if p.returncode==0 and (out/path.name).exists(): source=out/path.name
        wb=load_workbook(source,data_only=True,read_only=True)
        m=[wb['Measurements'].cell(i,2).value for i in range(2,10)]
        v=[wb['Calculated'].cell(i,2).value for i in range(2,14)]
    if any(not isinstance(x,(float,int)) or not math.isfinite(x) or x<=0 for x in m):
        raise ValueError('All eight measurements must be positive numbers in Measurements B2:B9.')
    if any(not isinstance(x,(float,int)) or not math.isfinite(x) for x in v):
        raise ValueError('Excel formulas have no calculated values. Open and save in Excel, or install LibreOffice.')
    L,W,BG,IG,HW,HH,TH,FC=map(float,m)
    if not (L>W>HW*.7 and BG>W and IG>W and TH<L/3 and 0<HH<L/2):
        raise ValueError('Implausible measurements; check units and dimensions.')
    return m,v

def sole_outline(length,width,heel_width,n=720):
    # Smooth oval with adjustable heel width, broadest around 65% heel-to-toe.
    t=np.linspace(0,2*math.pi,n,endpoint=False)
    x=length*(1-np.cos(t))/2
    u=x/length
    # Smoothly interpolate width from heel to forefoot.
    blend=np.clip(u/.65,0,1);blend=blend*blend*(3-2*blend)
    local_width=heel_width+(width-heel_width)*blend
    y=0.5*local_width*np.sin(t)
    return np.column_stack([x,y])

def draw_poly(c,coords,closed=True):
    p=c.beginPath();p.moveTo(coords[0][0]*mm,coords[0][1]*mm)
    for x,y in coords[1:]:p.lineTo(x*mm,y*mm)
    if closed:p.close()
    c.drawPath(p,stroke=1,fill=0)

def title(c,name,detail):
    w,h=landscape(A4)
    c.setFont('Helvetica-Bold',13);c.drawString(14*mm,h-14*mm,name)
    c.setFont('Helvetica',8);c.drawString(14*mm,h-20*mm,detail)
    c.setLineWidth(.25*mm)
    c.line(14*mm,10*mm,64*mm,10*mm)
    c.drawString(14*mm,12*mm,'50 mm calibration - print 100% / Actual Size')

def make_pdf(vals,measurements,out,mode,stitch_params):
    length,width,heel_width,sa,hs,fa,toe_h,side_h,heel_h,ref_perim,*_=map(float,vals)
    overlap,inset_b2,inset_b1,pitch=stitch_params
    if mode=='B2':
        sa=overlap
        stitch_inset=inset_b2
    else:
        sa=0.0
        stitch_inset=inset_b1
    xy=sole_outline(length,width,heel_width)
    poly=Polygon(xy).buffer(0)
    if not poly.is_valid:raise ValueError('Sole geometry invalid')
    stitch=np.asarray(poly.exterior.coords)
    cut=np.asarray(poly.buffer(sa if mode=='B1' else 0,join_style=1).exterior.coords)
    perimeter=poly.length
    print(f'Sole stitch perimeter: {perimeter:.1f} mm; measured reference: {ref_perim:.1f} mm')
    if abs(perimeter-ref_perim)/ref_perim>.25:
        print('WARNING: generated sole perimeter differs >25% from measured perimeter; do not treat as fitted.')
    c=canvas.Canvas(str(out),pagesize=landscape(A4));c.setTitle('Soft ballerina experimental 1:1 pattern')
    # sole page
    title(c,'01 | SOLE - cutting line and stitching line',f'{mode}: {length:.1f} x {width:.1f} mm; prototype only')
    c.saveState();c.translate(47*mm,90*mm)
    c.setStrokeColorRGB(.08,.36,.48);c.setLineWidth(.35*mm);draw_poly(c,cut)
    c.setDash(3*mm,2*mm);c.setStrokeColorRGB(.7,.3,.2)
    holepath=poly.buffer(-stitch_inset).exterior if mode=='B2' else poly.buffer(-stitch_inset).exterior
    draw_poly(c,np.asarray(holepath.coords));c.setDash()
    for d in np.arange(0,holepath.length,pitch):
        pt=holepath.interpolate(float(d));c.circle(pt.x*mm,pt.y*mm,.45*mm,stroke=1,fill=0)
    # matching notches on sole perimeter at quarter, toe, and three-quarter arc stations
    for frac in [0,.25,.5,.75]:
        pt=poly.exterior.interpolate(frac*perimeter)
        c.setStrokeColorRGB(.12,.52,.3)
        c.circle(pt.x*mm,pt.y*mm,1.4*mm,stroke=1,fill=0)
    c.restoreState();c.showPage()
    # upper lower stitch line length equals sole perimeter. Start at heel, travel lateral -> toe -> medial -> heel.
    # center toe at half-perimeter; ball/quarter marks are approximate fractions of arc length.
    N=1000;xx=np.linspace(0,perimeter,N+1)
    phase=np.minimum(xx/perimeter,1-xx/perimeter)*2  # 0 at heel seam, 1 at toe
    # smooth interpolated upper depth, heel -> side -> toe
    heights=np.interp(phase,[0,.55,1],[heel_h,side_h,toe_h])
    # keep top edge positive; fold allowance above it.
    # full cut polygon including heel seam extensions and opening fold
    outline=[(-hs,-sa),(perimeter+hs,-sa),(perimeter+hs,heel_h+fa)]
    outline += [(float(x),float(h+fa)) for x,h in zip(xx[::-1],heights[::-1])]
    outline += [(-hs,heel_h+fa)]
    # tiled A4 landscape, with 12mm repeat overlap, fixed scale and physical registration marks.
    page_w,page_h=landscape(A4);usable_w=265.;step=245.;left=16.;bottom=68.
    tiles=max(1,math.ceil((perimeter+2*hs-usable_w)/step)+1)
    for tile in range(tiles):
        origin=-hs+tile*step
        title(c,f'02 | {mode} ONE-PIECE UPPER - tile {tile+1}/{tiles}',f'Heel seam ends | lower edge matches sole perimeter {perimeter:.1f} mm')
        c.saveState()
        # drawing window clips geometry, not physical dimensions
        clip=c.beginPath();clip.rect(left*mm, (bottom-12)*mm,usable_w*mm,112*mm)
        c.clipPath(clip,stroke=0,fill=0)
        c.translate((left-origin)*mm,bottom*mm)
        c.setLineWidth(.35*mm);c.setStrokeColorRGB(.08,.36,.48);draw_poly(c,outline)
        c.setStrokeColorRGB(.72,.30,.2);c.setDash(3*mm,2*mm)
        draw_poly(c,[(0,(-sa+stitch_inset) if mode=='B2' else stitch_inset),(perimeter,(-sa+stitch_inset) if mode=='B2' else stitch_inset)],False)
        for hx in np.arange(0,perimeter,pitch):
            c.circle(float(hx)*mm, ((-sa+stitch_inset) if mode=='B2' else stitch_inset)*mm,.45*mm,stroke=1,fill=0)
        draw_poly(c,[(0,0),(0,heel_h)],False)
        draw_poly(c,[(perimeter,0),(perimeter,heel_h)],False)
        draw_poly(c,[(0,heel_h),(perimeter,heel_h)],False) if False else None
        c.setDash()
        # alignment notches at heel, quarters, toe; cut line to stitch line
        for frac,label in [(0,'HEEL'),(.25,'QTR'),(.5,'TOE'),(.75,'QTR'),(1,'HEEL')]:
            x=frac*perimeter
            c.setStrokeColorRGB(.12,.52,.3)
            draw_poly(c,[(x,-sa),(x,3)],False)
            c.setFont('Helvetica',6);c.drawCentredString(x*mm,8*mm,label)
        c.restoreState()
        c.setFont('Helvetica',8)
        c.drawString(16*mm,35*mm,f'Tile covers upper x = {origin:.1f} to {origin+usable_w:.1f} mm. Overlap adjacent tiles by 20 mm.')
        c.drawString(16*mm,29*mm,f'{mode}: Blue cut | Red dashed stitch | Green notches | Hole pitch {pitch:g} mm | 1.5 mm leather')
        c.showPage()
    c.save()
    return perimeter,tiles

def main():
    parser=argparse.ArgumentParser(description='Generate soft ballerina pattern. B1/B2 choice is mandatory.')
    parser.add_argument('xlsx',nargs='?',default=str(Path(__file__).with_name('ballerina_pattern_calculator_B1_B2.xlsx')))
    parser.add_argument('pdf',nargs='?')
    parser.add_argument('--stitch',choices=['B1','B2'],help='Override workbook choice; if missing, prompt interactively')
    args=parser.parse_args()
    xlsx=Path(args.xlsx)
    wb=load_workbook(xlsx,data_only=True,read_only=True)
    if 'Stitching choice' not in wb.sheetnames:
        raise ValueError('Workbook must contain Stitching choice sheet. Use B1/B2 version.')
    sh=wb['Stitching choice']
    selected=sh['B2'].value
    if selected not in (None,'B1','B2'):
        raise ValueError('Stitching choice!B2 must be B1 or B2.')
    mode=args.stitch or selected
    if not mode:
        try: mode=input('Choose construction B1 (edge-to-edge) or B2 (overlap): ').strip().upper()
        except EOFError: raise SystemExit('No construction selected; pattern not generated.')
    if mode not in ('B1','B2'): raise SystemExit('Invalid selection. Answer B1 or B2; no pattern generated.')
    params=[float(sh[f'B{i}'].value) for i in range(6,10)]
    if any(v<=0 for v in params):raise ValueError('Stitching parameters must be positive.')
    m,v=read_excel(xlsx)
    out=Path(args.pdf) if args.pdf else xlsx.with_name(f'ballerina_{mode}_cutting_patterns_1to1.pdf')
    perimeter,tiles=make_pdf(v,m,out,mode,params)
    print(f'Created {out} ({tiles+1} pages), construction {mode}. Fit-test required.')
if __name__=='__main__':main()
