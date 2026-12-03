import json,os,re
W=re.compile(r'[^\W_]+')
w=W.findall
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
def n(s):return[x for x in w(s)if x!='I'and x[0].isupper()]
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for f in os.listdir(I):
 if f.endswith('.in'):
  c=json.load(open(I+'/'+f));m=c['message'];mw={x.lower()for x in w(m)if len(x)>2}
  u=[h[6:]for h in c['history']if h.startswith('user: ')]
  r=list(dict.fromkeys(x for l in u if any(len(y)>2 and y.lower()in mw for y in w(l))for x in n(l)))
  s='Oh '+c['name']+', '+M[c['mood']]
  if r:s+=', I remember '+', '.join(r)
  s+='.'
  p=[h[11:]for h in c['history']if h.startswith('companion: ')]
  if p and[x.lower()for x in w(s)]==[x.lower()for x in w(p[-1])]:s+=' Again.'
  e=list(dict.fromkeys(n(m)))
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':s,'remember':['mentioned '+x for x in e[:10]]})+'\n')
