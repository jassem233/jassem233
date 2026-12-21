from pathlib import Path
from html import escape
import json, os, urllib.request, collections, datetime
owner='jassem233'
projects=[('BillWise','JavaScript','Public JavaScript repository'),('Greetings','HTML','HappyBday'),('AgriSynth','HTML','Farm management system'),('ai-drrm','TypeScript','Public TypeScript repository')]
langs={'HTML':66,'TypeScript':23,'JavaScript':9,'CSS':2}
stars,repos,followers,prs,current,best=0,5,0,0,1,1
days={}
stamp='REFERENCE SNAPSHOT'
if os.getenv('TOKEN'):
    owner=os.environ['GITHUB_REPOSITORY_OWNER']
    query="""query($name:String!){user(login:$name){
      followers{totalCount} pullRequests{totalCount}
      contributionsCollection{contributionCalendar{weeks{contributionDays{weekday contributionCount}}}}
      repositories(first:100,privacy:PUBLIC,ownerAffiliations:[OWNER],orderBy:{field:PUSHED_AT,direction:DESC}){
        totalCount nodes{name stargazerCount isFork primaryLanguage{name} languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}
      }
    }}"""
    req=urllib.request.Request('https://api.github.com/graphql',json.dumps(dict(query=query,variables=dict(name=owner))).encode(),{'Authorization':'Bearer '+os.environ['TOKEN'],'Content-Type':'application/json'})
    data=json.load(urllib.request.urlopen(req,timeout=45))
    if data.get('errors'): raise RuntimeError(data['errors'])
    u=data['data']['user']
    followers,prs,repos=[u[k]['totalCount'] for k in ['followers','pullRequests','repositories']]
    nodes=u['repositories']['nodes']
    stars=sum(n['stargazerCount'] for n in nodes)
    langs=collections.Counter()
    for n in nodes:
        if not n['isFork']:
            for e in n['languages']['edges']: langs[e['node']['name']]+=e['size']
    langs={k:round(v*100/sum(langs.values())) for k,v in langs.most_common(3)}
    for i,w in enumerate(u['contributionsCollection']['contributionCalendar']['weeks']):
        for d in w['contributionDays']: days[i,d['weekday']]=d['contributionCount']
    seq=list(days.values())
    current=best=0
    for n in seq if seq[-1] else seq[:-1]:
        current=current+1 if n else 0
        best=max(best,current)
    stamp=str(datetime.date.today())
C,P,M,G='#2ad8f1','#ff6186','#53e2b7','#eabf69'
F,L,B='#f4f2ff','#b2b5ce','#1b1d2c'
colors=[C,P,M,G]
def box(x,y,w,h,c):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
def txt(x,y,s,z=15,c=F,b=400,end='start'):
    return f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{b}" fill="{c}" text-anchor="{end}">{escape(str(s))}</text>'
def title(x,y,s,z,c=C):
    return '<g font-family="Verdana, sans-serif">'+txt(x+2,y+2,s,z,'#973958',900)+txt(x,y,s,z,c,900)+'</g>'
def save(name,w,h,s,c=C):
    Path('assets/'+name+'.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Consolas,monospace">'+box(0,0,w,h,'#10121c')+box(0,0,w,2,'#37394c')+box(0,h-3,w,3,c)+box(0,0,5,12,c)+s+'</svg>',encoding='utf8')
def header(n,s,right):
    return txt(20,29,'+ '+n,15,P,700)+txt(81,29,s,17,C,700)+txt(818,29,right,14,L,400,'end')+box(18,43,804,1,'#36394b')
root='https://github.com/'+owner
def img(k,alt,width=100,url=None):
    a=f'<img src="assets/{k}.svg" width="{width}%" alt="{escape(alt)}">'
    return f'<a href="{url}">{a}</a>' if url else a
s=header('01','CHARACTER PROFILE',stamp)+title(21,94,owner.upper(),39)
s+=txt(22,127,'Computer science student in the Philippines.',19)+txt(22,154,'I build web apps for readers and library staff.',19)
s+='<circle cx="737" cy="110" r="54" fill="#983959"/><circle cx="731" cy="106" r="54" fill="#24253e" stroke="#2ad8f1" stroke-width="2"/>'
for y,line in enumerate(['11.....11','211...112','.2111111.','.1222221.','.1311131.','..11211..','...111...']):
    for x,v in enumerate(line):
        if v!='.':s+=box(695+x*8,78+y*8,8,8,[B,C,P,G][int(v)])
s+=box(747,130,6,7,G)+'<g><animateTransform attributeName="transform" type="translate" values="0 0;9 8;0 0" dur="2s" repeatCount="indefinite"/>'+box(755,138,5,5,P)+'</g>'
for i,(a,b) in enumerate([('LANGUAGES','TS / JS / SQL'),('FRAMEWORK','Next.js / React'),('DATABASE','PostgreSQL'),('TOOLS','Git / GitHub / pnpm')]):
    x=18+i*202
    s+=box(x,178,195,60,B)+txt(x+9,199,a,13,colors[i],700)+txt(x+9,224,b,15)+box(x,237,195,2,colors[i])
save('profile',840,255,s,P)
save('selected',840,45,header('02','SELECTED REPOSITORIES','04 PROJECTS'),P)
md=Path('README.md').read_text(encoding='utf8').split('<!-- dashboard -->')[0]+'<!-- dashboard -->\n\n'
md+=img('profile',owner+' | CS student, Philippines | TypeScript, JavaScript, SQL, React, Next.js, PostgreSQL, Git, GitHub, pnpm',100,root)+'\n\n'+img('selected','Selected repositories',100,root+'?tab=repositories')+'\n\n'
for i,(name,lang,desc) in enumerate(projects):
    c=colors[i]
    s=box(4,3,404,172,B)+txt(18,26,f'0{i+1}  //  '+lang.upper(),14,c,700)+txt(390,27,'+ ',20,P)+box(16,38,380,1,'#36394b')
    s+=title(17,81,name,30)+txt(18,114,desc,16)+box(16,135,380,1,'#36394b')+txt(18,160,'@'+owner,14,L)+txt(393,160,'OPEN REPO  >',14,c,700,'end')
    save(name,412,178,s,c)
    md+=img(name,name+' | '+lang+' | '+desc,49,root+'/'+name)+(' ' if i%2==0 else '\n\n')
s=header('03','GITHUB STATS',stamp)
for i,(key,val) in enumerate(zip(['STARS','REPOS','FOLLOWERS','PULL REQUESTS'],[stars,repos,followers,prs])):
    x=18+i*122
    s+=box(x,60,114,72,B)+txt(x+8,82,key,13,colors[i],700)+txt(x+8,117,val,27,F,700)
s+=box(522,60,300,72,B)+txt(539,83,'STREAK / DAYS',14,P,700)+txt(539,116,str(current)+' NOW',22,F,700)+txt(681,116,str(best)+' BEST',20,G,700)
x=18
s+=box(18,152,804,9,B)
for i,(key,v) in enumerate(langs.items()):
    w=min(round(v*8.04),822-x)
    s+=box(x,152,w,9,colors[i])+txt(18+i*202,189,key[:14]+' '+str(v)+'%',15,colors[i],700)
    x+=w
save('stats',840,210,s,M)
md+=img('stats',f'{stars} stars, {repos} repositories, {followers} followers, {prs} PRs, streak {current} days, best {best} days. '+str(langs),100,root)+'\n\n'
s=header('04','CONTRIBUTION ACTIVITY',str(sum(days.values()))+' CONTRIBUTIONS' if days else 'AWAITING FIRST SYNC')
for i in range(53):
    for j in range(7):
        s+=box(24+i*15,61+j*15,12,12,[B,'#494282','#8b5cf6',C,P][min(4,days.get((i,j),0))])
s+='<g transform="translate(25 182)"><animateTransform attributeName="transform" type="translate" values="25 182;777 182;25 182" dur="16s" repeatCount="indefinite"/><path fill="#ff6186" d="M0 14L14 -10L28 14L14 8Z"/><path fill="#2ad8f1" d="M3 9L14 -13L23 9L14 3Z"/>'+box(12,-2,4,5,F)+'<g><animateTransform attributeName="transform" type="translate" from="0 0" to="0 -104" dur="1.2s" repeatCount="indefinite"/>'+box(13,-21,2,8,G)+'</g></g>'
s+=box(18,207,804,1,'#36394b')+txt(20,232,'PAST YEAR   /   @'+owner,14,L)+txt(610,232,'LESS',14,L)+txt(778,232,'MORE',14,L)
for i,c in enumerate([B,'#494282','#8b5cf6',C,P]):s+=box(660+i*21,219,14,14,c)
save('activity',840,250,s,P)
md+=img('activity',str(sum(days.values()))+' contributions this year' if days else 'View GitHub contribution activity',100,root+'?tab=overview')+'\n\n'
Path('README.md').write_text(md+'<!-- end -->\n\n'+Path('README.md').read_text(encoding='utf8').split('<!-- end -->')[-1].lstrip(),encoding='utf8')
s=header('05','QUEST LOG','PDEA E-LIBRARY')
for i,(key,line) in enumerate([('MAIN','Open approved e-books directly from request history.'),('MOBILE','Keep dashboard charts readable at 320px.'),('ACCESS','Test keyboard navigation from search to the reader.')]):
    s+=txt(22,78+i*34,key,15,colors[i],700)+txt(141,78+i*34,line,18)
save('quest',840,170,s,G)
for i,(k,label) in enumerate([('connect','@'+owner),('repos','All repositories'),('stars','Starred projects')]):
    save(k,270,50,box(16,20,9,9,colors[i])+txt(40,32,label,18,F,700)+txt(244,32,'>',17,colors[i]),colors[i])
