import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
m=json.load(open("model.json"))
wb=Workbook()
INK="1F2326"; EMB="D9531E"; SAND="EFE7DA"; INPUT="FFF4D6"
hf=Font(bold=True,color="FFFFFF",name="Calibri"); hfill=PatternFill("solid",fgColor=INK)
inp=PatternFill("solid",fgColor=INPUT); bold=Font(bold=True)
def head(ws,row,vals):
    for j,v in enumerate(vals,1):
        c=ws.cell(row,j,v); c.font=hf; c.fill=hfill; c.alignment=Alignment(wrap_text=True,vertical="center")
def widths(ws,w):
    for i,x in enumerate(w,1): ws.column_dimensions[L(i)].width=x
# ---- Assumptions
A=wb.active; A.title="Assumptions"
A["A1"]="Cindershore network model: change the yellow cells, everything else recalculates"; A["A1"].font=Font(bold=True,size=14)
A["A2"]="All prices are PLANNING ESTIMATES. Replace with vendor and carrier quotes and cite them on the Works Cited page."
rows=[("Contingency on capital",0.10,"pct"),("Retrofit: share of new-build Cat6A cost",0.60,"pct"),("Retrofit: migration cost per arena",12000,"$"),
("New arenas",3,"#"),("Retrofit arenas",3,"#"),("Pop-up kits",2,"#"),("Pop-up kit cost each",16500,"$"),
("HQ hub firewall HA pair",56000,"$"),("HQ edge switches",18000,"$"),("NOC displays + workstations",12000,"$"),
("Baseline consumer gear avoided per arena",35000,"$"),("Baseline ISP + callouts per arena per year",46800,"$"),
("Events per arena per year",110,"#"),("Outage rate today (share of events)",0.08,"pct"),("Outage rate with design",0.01,"pct"),("Cost per outage",18000,"$"),
("Stream revenue lift per arena",40000,"$"),("Sponsor retention value per arena",36000,"$"),("VIP packages per arena",25000,"$"),("Cafe dwell value per arena",20000,"$"),
("Pop-up events per year",10,"#"),("Net margin per pop-up event",15000,"$"),("Benefit scale (1 = base)",1.0,"x"),
("Discount rate",0.08,"pct"),("Ramp year 1",0.60,"pct"),("Ramp year 2",0.90,"pct"),("Ramp year 3",1.0,"pct"),("Ramp year 4",1.0,"pct"),("Ramp year 5",1.0,"pct"),("Growth per year after year 2",0.03,"pct")]
head(A,4,["Input","Value","Unit"])
ref={}
for i,(n,v,u) in enumerate(rows,5):
    A.cell(i,1,n); c=A.cell(i,2,v); c.fill=inp; A.cell(i,3,u)
    if u=="pct": c.number_format="0.0%"
    elif u=="$": c.number_format='$#,##0'
    ref[n]=f"Assumptions!$B${i}"
widths(A,[48,16,8])
# ---- BOM
B=wb.create_sheet("BOM per arena")
head(B,1,["Item","Reference class","Qty","Unit price","Extended","Category"])
for i,(it,rf,q,p,cat,e) in enumerate(m["bom"],2):
    B.cell(i,1,it); B.cell(i,2,rf); B.cell(i,3,q).fill=inp; c=B.cell(i,4,p); c.fill=inp; c.number_format='$#,##0'
    B.cell(i,5,f"=C{i}*D{i}").number_format='$#,##0'; B.cell(i,6,cat)
n=len(m["bom"])+1
B.cell(n+1,1,"Subtotal").font=bold; B.cell(n+1,5,f"=SUM(E2:E{n})").number_format='$#,##0'
B.cell(n+2,1,"Cat6A drops (retrofit adjusts this line)"); B.cell(n+2,5,f'=SUMIF(A2:A{n},"Cat6A*",E2:E{n})').number_format='$#,##0'
B.cell(n+3,1,"Contingency"); B.cell(n+3,5,f"=E{n+1}*{ref['Contingency on capital']}").number_format='$#,##0'
B.cell(n+4,1,"TOTAL per NEW arena").font=bold; B.cell(n+4,5,f"=E{n+1}+E{n+3}").number_format='$#,##0'; B.cell(n+4,5).font=bold
B.cell(n+5,1,"TOTAL per RETROFIT arena").font=bold
B.cell(n+5,5,f"=(E{n+1}-E{n+2}*(1-{ref['Retrofit: share of new-build Cat6A cost']})+{ref['Retrofit: migration cost per arena']})*(1+{ref['Contingency on capital']})").number_format='$#,##0'; B.cell(n+5,5).font=bold
NEWC=f"'BOM per arena'!$E${n+4}"; RETC=f"'BOM per arena'!$E${n+5}"
widths(B,[52,34,7,13,14,16])
# ---- Opex
O=wb.create_sheet("Opex")
head(O,1,["Per-arena yearly cost","Annual $"])
r=2
for k,v in m["site_opex"].items():
    O.cell(r,1,k); c=O.cell(r,2,v); c.fill=inp; c.number_format='$#,##0'; r+=1
O.cell(r,1,"Per-arena total").font=bold; O.cell(r,2,f"=SUM(B2:B{r-1})").number_format='$#,##0'; site_tot=f"Opex!$B${r}"; r+=2
head(O,r,["Central yearly cost","Annual $"]); r+=1; c0=r
for k,v in m["central_opex"].items():
    O.cell(r,1,k); c=O.cell(r,2,v); c.fill=inp; c.number_format='$#,##0'; r+=1
O.cell(r,1,"Central total").font=bold; O.cell(r,2,f"=SUM(B{c0}:B{r-1})").number_format='$#,##0'; cen=f"Opex!$B${r}"; r+=2
O.cell(r,1,"Gross yearly running cost (6 arenas + central)").font=bold; O.cell(r,2,f"=6*{site_tot}+{cen}").number_format='$#,##0'; gross=f"Opex!$B${r}"; r+=1
O.cell(r,1,"Less: what Cindershore pays today (6 arenas)"); O.cell(r,2,f"=-6*{ref['Baseline ISP + callouts per arena per year']}").number_format='$#,##0'; r+=1
O.cell(r,1,"NET yearly running cost").font=bold; O.cell(r,2,f"=B{r-2}+B{r-1}").number_format='$#,##0'; NETOP=f"Opex!$B${r}"
widths(O,[58,16])
# ---- ROI
R=wb.create_sheet("ROI")
R["A1"]="Capital"; R["A1"].font=bold
cap=[("New arenas",f"={ref['New arenas']}*{NEWC}"),("Retrofit arenas",f"={ref['Retrofit arenas']}*{RETC}"),
("HQ hub + NOC",f"=({ref['HQ hub firewall HA pair']}+{ref['HQ edge switches']}+{ref['NOC displays + workstations']})*(1+{ref['Contingency on capital']})"),
("Pop-up kits",f"={ref['Pop-up kits']}*{ref['Pop-up kit cost each']}*(1+{ref['Contingency on capital']})")]
for i,(a,f) in enumerate(cap,2):
    R.cell(i,1,a); R.cell(i,2,f).number_format='$#,##0'
R["A6"]="Gross capital"; R["B6"]="=SUM(B2:B5)"; R["A7"]="Less: consumer gear avoided"; R["B7"]=f"=-({ref['New arenas']}+{ref['Retrofit arenas']})*{ref['Baseline consumer gear avoided per arena']}"
R["A8"]="NET capital"; R["B8"]="=B6+B7"
for c in ("B6","B7","B8"): R[c].number_format='$#,##0'
for c in ("A6","A8","B6","B8"): R[c].font=bold
R["A10"]="Benefit per arena per year (base)"; R["A10"].font=bold
ben=[("Avoided outage cost",f"={ref['Events per arena per year']}*({ref['Outage rate today (share of events)']}-{ref['Outage rate with design']})*{ref['Cost per outage']}"),
("Stream revenue lift",f"={ref['Stream revenue lift per arena']}"),("Sponsor retention",f"={ref['Sponsor retention value per arena']}"),
("VIP packages",f"={ref['VIP packages per arena']}"),("Cafe dwell",f"={ref['Cafe dwell value per arena']}")]
for i,(a,f) in enumerate(ben,11):
    R.cell(i,1,a); R.cell(i,2,f).number_format='$#,##0'
R["A16"]="Per arena total"; R["B16"]="=SUM(B11:B15)"; R["A17"]="Pop-up program per year"; R["B17"]=f"={ref['Pop-up events per year']}*{ref['Net margin per pop-up event']}"
R["A18"]="Base benefit, 6 arenas + pop-up, full ramp"; R["B18"]="=6*B16+B17"
for c in ("B16","B17","B18"): R[c].number_format='$#,##0'
for c in ("A16","A18","B16","B18"): R[c].font=bold
head(R,20,["Year","0","1","2","3","4","5"])
R["A21"]="Ramp"; R["A22"]="Growth"; R["A23"]="Benefit"; R["A24"]="Net running cost"; R["A25"]="Net cash"; R["A26"]="Cumulative"; R["A27"]="Discounted"
R["B26"]="=-B8"; R["B27"]="=-B8"; R["B25"]="=-B8"
ramps=["Ramp year 1","Ramp year 2","Ramp year 3","Ramp year 4","Ramp year 5"]
for y in range(1,6):
    col=L(y+2)
    R[f"{col}21"]=f"={ref[ramps[y-1]]}"; R[f"{col}21"].number_format="0%"
    R[f"{col}22"]="=1" if y<=2 else f"={L(y+1)}22*(1+{ref['Growth per year after year 2']})"; R[f"{col}22"].number_format="0.000"
    R[f"{col}23"]=f"=$B$18*{ref['Benefit scale (1 = base)']}*{col}21*{col}22"
    R[f"{col}24"]=f"={NETOP}"
    R[f"{col}25"]=f"={col}23-{col}24"
    R[f"{col}26"]=f"={L(y+1)}26+{col}25"
    R[f"{col}27"]=f"={col}25/(1+{ref['Discount rate']})^{y}"
    for rr in (23,24,25,26,27): R[f"{col}{rr}"].number_format='$#,##0'
R["B26"].number_format='$#,##0'; R["B25"].number_format='$#,##0'; R["B27"].number_format='$#,##0'
R["A29"]="5-year NPV"; R["B29"]="=SUM(B27:G27)"; R["B29"].number_format='$#,##0'
R["A30"]="5-year cumulative net cash"; R["B30"]="=G26"; R["B30"].number_format='$#,##0'
R["A31"]="Payback (years)"; 
R["B31"]='=IF(G26<0,"not within 5 yrs",IF(C26>=0,-B26/C25,IF(D26>=0,1+(-C26)/D25,IF(E26>=0,2+(-D26)/E25,IF(F26>=0,3+(-E26)/F25,4+(-F26)/G25)))))'
R["B31"].number_format="0.0"
for c in ("A29","A30","A31","B29","B30","B31"): R[c].font=bold
R["A33"]="Tip: set 'Benefit scale' on the Assumptions sheet to 0.7 for the conservative case, 1.3 for optimistic."
widths(R,[46,15,15,15,15,15,15])
wb.save("../docs/Cindershore_Financial_Model.xlsx")
