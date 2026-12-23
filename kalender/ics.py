import json,os,sys,shutil,re
from datetime import *; from zoneinfo import ZoneInfo
os.chdir(os.path.dirname(os.path.abspath(__file__)));out='ics';shutil.rmtree(out,ignore_errors=True);os.makedirs(out)
d=json.load(open('data.json'));T=ZoneInfo('Europe/Tallinn');t0=datetime.now(T).date();E=list(d['events'])
for r in d['repeating']:
    for i in range(75):
        x=t0+timedelta(i)
        if x.isoweekday()==r['weekday'] and (not r.get('nth') or (x.day-1)//7+1 in r['nth']): E.append({**r,'id':r['id']+str(x),'date':str(x)})
q=lambda s:re.sub(r'([\\;,])',r'\\\1',s or '')
u=lambda a,b:datetime.fromisoformat(a+'T'+b).replace(tzinfo=T).astimezone(timezone.utc)
def fold(l):
    o=[];c=''
    for ch in l:
        if len((c+ch).encode())>73:o.append(c);c=' '
        c+=ch
    return '\r\n'.join(o+[c])
n=0
for e in E:
    z=e.get('end') or e['date']
    if date.fromisoformat(z)<t0: continue
    L=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//kameedia.eu//kalender//ET','BEGIN:VEVENT','UID:'+e['id']+'@kameedia.eu','DTSTAMP:'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')]
    if e.get('time'):
        s=u(e['date'],e['time']);f=u(z,e['timeEnd']) if e.get('timeEnd') else u(z,e['time'])+timedelta(hours=1)
        L+=[f'DTSTART:{s:%Y%m%dT%H%M%SZ}',f'DTEND:{f:%Y%m%dT%H%M%SZ}'];A=['-P1D','-PT2H']
    else: L+=['DTSTART;VALUE=DATE:'+e['date'].replace('-',''),'DTEND;VALUE=DATE:'+str(date.fromisoformat(z)+timedelta(1)).replace('-','')];A=['-PT15H']
    c=e.get('city','');L+=['SUMMARY:'+q(e['title']),'LOCATION:'+q(', '.join(x for x in(e.get('place'),c if c not in('Välismaa','Veebis') else '') if x)),'DESCRIPTION:'+q(e.get('url',''))]
    for a in A:L+=['BEGIN:VALARM','ACTION:DISPLAY','DESCRIPTION:'+q(e['title']),'TRIGGER:'+a,'END:VALARM']
    open(f"{out}/{e['id']}.ics",'w',newline='').write('\r\n'.join(map(fold,L+['END:VEVENT','END:VCALENDAR','']))) ;n+=1
print(n,'ics')
