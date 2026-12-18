from pathlib import Path
import html, re, json, hashlib, shutil, os, zipfile, tempfile
from urllib.parse import quote, unquote, urlsplit, urlunsplit
import posixpath
import mistune
from xml.etree.ElementTree import Element, SubElement, tostring
p=Path(__file__).resolve().parent
out=p/'_site'
if out.exists(): shutil.rmtree(out)
out.mkdir()
md=mistune.create_markdown(escape=True, plugins=['table','task_lists','url'])
fan=(p/'agent.md').exists()
def size_images(body):
    def apply(match):
        alt=match[2]
        parsed=re.fullmatch(r'(.*?)\|(small|medium|large|[0-9]{1,4})',alt,flags=re.I)
        if not parsed:return match.group()
        label, size=parsed.groups()
        size=size.lower()
        widths={'small':'35%','medium':'65%','large':'100%'}
        if size in widths:width=widths[size]
        elif 1 <= int(size) <= 2000:width=str(int(size))+'px'
        else:return match.group()
        return '<img'+match[1]+'alt="'+label+'"'+match[3]+' style="width:'+width+';height:auto;max-width:100%;max-height:none"'+match[4]+'>'
    return re.sub(r'<img(\s[^>]*?)alt="([^"]*)"([^>]*?)(\s*/?)>',apply,body)
welcome=(p/'welcome.md').read_text(encoding='utf-8')
title=welcome.splitlines()[0].lstrip('# ').strip()
subtitle=next((s.strip('* ') for s in welcome.splitlines() if s.startswith('**')), '')
cover=re.search(r'!\[[^\]]*\]\((images/[^)\n]+)\)',welcome)
audio=re.search(r'\[Audio\]\((music/[^)\n]+\.(?:wav|mp3|ogg|m4a))\)',welcome,re.I)
def safe_file(match):
 if not match:return None
 f=(p/match[1]).resolve()
 return match[1] if f.is_relative_to(p) and f.is_file() else None
def shell(t,b,prefix=''):
 return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+html.escape(t)+'</title><link rel="stylesheet" href="'+prefix+'style.css"><link rel="alternate" type="application/rss+xml" href="'+prefix+'feed.xml"></head><body><header><a href="'+prefix+'index.html">Live Liner Notes</a></header><main class="wrap">'+b+'<footer>Open Fandom · <a href="'+prefix+'README.html">Make it yours</a> · <a href="'+prefix+'credits.html">Provenance</a></footer></main></body></html>'
nav=[('The Music','track-list'),('Live Liner Notes','liner-notes'),('Meet the Artist','artist'),('Artwork Gallery','gallery'),('Collectible Cards','cards/index'),('Backstage','backstage/index'),('Follow & Respond','follow'),('Credits & Provenance','credits'),('Make It Yours','README'),('Open Web Toolkit','toolkit')]
repo=os.environ.get('GITHUB_REPOSITORY',('example/fan-smart-bundle' if fan else 'FanVaultLive/live-liner-notes'))
owner,name=repo.split('/')
base='https://'+owner.lower()+'.github.io/'+('' if name.lower()==owner.lower()+'.github.io' else name+'/')
# SB-001: automatic playlist index on the existing My Playlist page (HTML only; Markdown untouched).
playlist_index='playlists/MyPlayList.md'
def playlist_title(f):
 text=f.read_text(encoding='utf-8')
 h=re.search(r'(?m)^#[ \t]+(.+?)[ \t#]*$',text) or re.search(r'(?m)^#{1,6}[ \t]+(.+?)[ \t#]*$',text)
 return h[1].strip() if h else re.sub(r'[-_]+',' ',f.stem).strip()
playlists=[(f.relative_to(p).with_suffix('.html').as_posix(),playlist_title(f)) for f in sorted((p/'playlists').glob('*.md'))]
def linked_pages(body,page):
 found=set()
 for href in re.findall(r'href="([^"]*)"',body):
  href=html.unescape(href)
  root=href.startswith(base)
  if root:href=href[len(base):]
  u=urlsplit(href)
  if u.scheme or u.netloc or not u.path:continue
  path=posixpath.normpath(posixpath.join('' if root else posixpath.dirname(page),unquote(u.path)))
  found.add(path[:-3]+'.html' if path.endswith('.md') else path)
 return found
def all_playlists(body,page):
 seen=linked_pages(body,page)|{page[:-3]+'.html'}
 items=''.join('<li><a href="'+html.escape(quote(posixpath.relpath(u,posixpath.dirname(page))),quote=True)+'">'+html.escape(t)+'</a></li>' for u,t in playlists if u not in seen)
 return '<section class="all-playlists"><h2>All Playlists</h2><ul>'+items+'</ul></section>' if items else ''
for f in sorted(p.rglob('*.md')):
 if any(x.startswith('.') or x=='_site' for x in f.relative_to(p).parts):continue
 rel=f.relative_to(p)
 if rel.as_posix()=='dirtree.md' or (fan and rel.as_posix() in ('agent.md','sources.md')):continue
 dest=out/rel.with_suffix('.html'); dest.parent.mkdir(parents=True,exist_ok=True)
 source=f.read_text(encoding='utf-8')
 if f.name=='welcome.md':source=re.sub(r'(?m)^\[(?:Audio|Audio label)\]\(.*\)\s*$', '', source)
 body=re.sub(r'href="([^":#]+)\.md"',r'href="\1.html"',size_images(md(source)))
 if rel.as_posix()==playlist_index:body+=all_playlists(body,rel.as_posix())
 page_title=playlist_title(f) if rel.parent.as_posix()=='playlists' else f.stem
 dest.write_text(shell(page_title,'<article class="page">'+body+'</article>','../'*(len(rel.parts)-1)),encoding='utf-8')
 # Preserve source Markdown but do not add a visible audio download link.
 shutil.copy2(f,out/rel)
for folder in (['images'] if fan else ['images','music']):
 shutil.copytree(p/folder,out/folder,dirs_exist_ok=True)
shutil.copy2(p/'style.css',out/'style.css')
if fan:
 nav=[('Discoveries','discoveries'),('My Playlist','playlists/MyPlayList'),('Follow & Respond','follow'),('Credits & Provenance','credits'),('Make It Yours','README'),('Open Web Toolkit','toolkit')]
else:
 nav.append(('Discovery Readiness','prompt'))
# Render all introductory paragraphs with the same safe Markdown engine.
intro_lines=welcome.splitlines()[1:]
intro_lines=next((intro_lines[:i] for i,line in enumerate(intro_lines) if re.match(r'^#{2,6}\s',line)),intro_lines)
intro_lines=[line for line in intro_lines if line.strip() != '**'+subtitle+'**' and not re.fullmatch(r'\s*!\[[^\]]*\]\(images/[^)]+\)\s*',line) and not re.match(r'^\s*\[(?:Audio|Audio label|JOIN DROP[^\]]*|Follow via RSS)\]\(',line)]
intro_html=size_images(md('\n'.join(intro_lines)))
intro_html=re.sub(r'href="([^":#]+)\.md"',r'href="\1.html"',intro_html)
cover_path=safe_file(cover)
audio_path=safe_file(audio)
player='<audio controls controlsList="nodownload" preload="metadata" src="'+html.escape(audio_path,quote=True)+'"></audio>'+('<p class="notice">Original demonstration sample — not an Andy Koh recording.</p>' if audio_path.endswith('01-one-little-dot.mp3') else '') if audio_path else '<audio controls controlsList="nodownload" preload="none" aria-label="Introductory audio player"></audio><p class="notice">Introductory audio coming soon.</p>'
drop=re.search(r'\[(JOIN DROP[^\]]*)\]\((https://[^)\s]+)\)',welcome)
cta='<a class="button" href="'+html.escape(drop[2],quote=True)+'">'+html.escape(drop[1])+'</a>' if drop else '<p>JOIN DROP · Coming soon</p>'
if drop and 'coming soon' in drop[1].lower():cta='<p><strong>'+html.escape(drop[1])+'</strong> · <a href="'+html.escape(drop[2],quote=True)+'">Visit FanVault Live</a></p>'
# SB-004: Open Fandom Music Player, filled from the Markdown playlists (no second playlist format).
# Link labels follow the discovery report: Audio and explicit live streams play here; Listen, Radio and
# Recording open the publisher's page; Source and Follow are research. Unlabeled links are listening links.
ast=mistune.create_markdown(renderer='ast',plugins=['table','url'])
def ast_text(n):return '\n' if n.get('type') in('softbreak','linebreak') else n['raw'] if 'raw' in n else ''.join(ast_text(c) for c in n.get('children') or [])
def ast_links(n):return [n] if n.get('type')=='link' else [l for c in n.get('children') or [] for l in ast_links(c)]
LABELS=(('live stream','Stream'),('stream','Stream'),('audio','Audio'),('listen','Listen'),('radio','Radio'),('recording','Recording'),('source','Source'),('original','Source'),('more coverage','Source'),('found via','Source'),('follow','Follow'))
def link_kind(label):
 l=label.lower().strip(' :')
 if 'live stream' in l:return 'Stream'
 return next((v for k,v in LABELS if re.match(re.escape(k)+r'\b',l)),None)
def clean(t):return re.sub(r'\s+',' ',re.sub(r'[*#]+','',t)).strip(' :·|-—–(')
def field_label(para):
 kids=[k for k in para.get('children') or [] if ast_text(k).strip()]
 if kids and kids[0].get('type')=='strong':
  t=ast_text(kids[0]).strip();after=ast_text(kids[1]).lstrip() if len(kids)>1 else ''
  if t.endswith(':') or after.startswith(':'):return t.rstrip(':').strip()
 return None
def labeled_links(para):
 out,label,kids=[],None,para.get('children') or []
 for i,k in enumerate(kids):
  t=k.get('type')
  if t in('softbreak','linebreak'):label=None;continue
  if t=='strong':
   s=ast_text(k).strip();after=ast_text(kids[i+1]).lstrip() if i+1<len(kids) else ''
   if s.endswith(':') or after.startswith(':'):label=s.rstrip(':').strip();continue
  out+=[(link_kind(label) if label else None,u,x) for _,u,x in web_links(k,None)]
 return out
def text_field(para,name):
 m=re.search(r'(?im)^\s*'+name+r'\s*:\s*(.+)$',ast_text(para));return clean(m[1]) if m else ''
def web_links(n,kind):return [(kind,l['attrs']['url'],ast_text(l).strip()) for l in ast_links(n) if re.match(r'https?://',l['attrs']['url'])]
GENERIC={'here','listen','listen here','link','website','page','source','listenbrainz','musicbrainz','youtube','soundcloud','bandcamp','spotify','rssamp'}
def generic(text,url):return not text or text==url or bool(re.match(r'https?://|[\w.-]+\.[a-z]{2,}(/\S*)?$',text)) or text.lower() in GENERIC
def own_title(para,links,label):
 strong=next((clean(ast_text(k)) for k in para.get('children') or [] if k.get('type')=='strong'),'') if not label else clean(label)
 if strong:return strong
 named=next((x for k,u,x in links if not generic(x,u)),'')
 if named:return clean(named)
 row=next((l for l in ast_text(para).split('\n') if '|' in l),'')
 return next((clean(c) for c in row.split('|') if clean(c) and not clean(c)[0].isdigit()),'')
def playlist_items(source):
 items=[];ctx={'kind':'Listen','level':0}  # V2 report sections set the default for unlabeled links
 def block(b):
  t=b['type']
  if t=='heading':
   name,level=clean(ast_text(b)),b['attrs']['level'];kind=next((v for k,v in(('other interesting','Source'),('research diagnostics','Source'),('sources worth following','Follow')) if name.lower().startswith(k)),None)
   if kind:ctx.update(kind=kind,level=level)
   elif level<=ctx['level']:ctx.update(kind='Listen',level=0)
   items.append(['head',name])
  elif t=='list':[block(i) for i in b['children']]
  elif t=='table':
   head=[ast_text(c).strip() for c in b['children'][0]['children']]
   for row in b['children'][1]['children']:
    cells=row['children'];links=[x for i,c in enumerate(cells) for x in web_links(c,(link_kind(head[i]) if i<len(head) else None) or ctx['kind'])]
    texts=[clean(ast_text(c)) for c in cells if not ast_links(c) and clean(ast_text(c))]
    if links:items.append(['row',texts[0] if texts else '',links,' · '.join(texts[1:])])
  elif t in('list_item','paragraph'):
   para=b if t=='paragraph' else next((c for c in b.get('children') or [] if c['type'] in('paragraph','block_text')),{})
   raw=ast_text(para).strip()
   links=labeled_links(para);nested=[c for c in b.get('children') or [] if c['type']=='list'] if t=='list_item' else []
   if not links and nested and own_title(para,[],None):  # titled item whose links sit in a nested list
    links=[l for c in nested for i in c['children'] for q in i.get('children') or [] if q['type'] in('paragraph','block_text') for l in labeled_links(q)];nested=[]
   for c in nested:block(c)
   if not links:
    if t=='paragraph' and raw and ([k['type'] for k in para['children'] if ast_text(k).strip()]==['strong'] or re.match(r'(\*\*|#)',raw)):items.append(['head',clean(raw)])
    elif re.match(r'(type|why)\b',(field_label(para) or '').lower()):items.append(['note',clean(raw.split(':',1)[-1])])
    elif (field_label(para) or '').lower()=='title':items.append(['title',clean(raw.split(':',1)[-1])])
    return
   known=any(k for k,_,_ in links);links=[(k or ctx['kind'],u,x) for k,u,x in links]
   items.append(['field' if known else 'loose',own_title(para,links,None if known else field_label(para)),links,re.sub(r'\s+',' ',raw),text_field(para,'title')])
 for b in ast(source):block(b)
 return items
def split_artist(t):
 t=re.sub(r'^\s*(?:#?[A-Z]?\d+[.)]?)\s*(?:[—–-]\s+)?','',clean(t)).strip()
 m=re.match(r'(.+?)\s+[—–]\s+(.+)$',t)
 return (m[1].strip(),m[2].strip()) if m else ('',t)
def make_track(title,links,note,section):
 audio=next((l for l in links if l[0] in('Audio','Stream')),None)
 artist,name=split_artist(title or section or 'Untitled')
 if any(l[0]=='Recording' for l in links):note=('Recording — authorization not verified. '+(note or '')).strip()
 tr={'title':name,'artist':artist,'note':(note or '')[:160],'links':[{'label':k,'url':u,**({'text':clean(x)} if not generic(x,u) and clean(x)!=clean(title or '') else {})} for k,u,x in links if (k,u,x)!=audio]}
 if section and clean(section)!=clean(title or ''):tr['section']=section
 if audio:tr['audio']={'url':audio[1],'kind':'stream' if audio[0]=='Stream' else 'audio',**({'authorized':True} if audio[0]=='Audio' else {})}
 u=urlsplit((audio or links[0])[1].strip())
 tr['id']='t-'+hashlib.sha256(urlunsplit((u.scheme.lower(),u.netloc.lower(),u.path or '/',u.query,'')).encode()).hexdigest()[:16]
 return tr
def playlist_tracks(source):
 tracks=[];sections=[[None]]
 for it in playlist_items(source):
  if it[0]=='head':sections.append([it[1]])
  else:sections[-1].append(it)
 for sec in sections:
  head,body=sec[0],sec[1:]
  note=' '.join(it[1] for it in body if it[0]=='note')
  merged=[it for it in body if it[0]=='field' or (it[0]=='loose' and not it[1] and head)]
  named=next((it[1] for it in body if it[0]=='title'),'') or next((it[4] for it in merged if it[0]=='field' and it[4]),'')
  if head and merged:tracks.append(make_track(clean(re.sub(r'^\s*#?[A-Z]?\d+[.)]?\s*(?:[—–-]\s+)?','',head))+' — '+named if named else head,[l for it in merged for l in it[2]],note,None))
  for it in body:
   if it[0]=='loose' and it not in merged:
    title=it[1] or clean(re.split(r'https?://',it[3])[0])[:80] or 'Untitled'
    note=re.sub(r'\s+',' ',re.sub(r'https?://\S+|[*#]+','',it[3]).replace(title,'',1)).strip(' :·|-—–') if it[1] else ''
    tracks.append(make_track(title,it[2],note,head))
   elif it[0]=='row':tracks.append(make_track(it[1] or head,it[2],it[3],head))
 seen=set();return [t for t in tracks if not (t['id'] in seen or seen.add(t['id']))]
player_lists=sorted(((p/u).with_suffix('.md') for u,_ in playlists),key=lambda f:f.relative_to(p).as_posix()!=playlist_index)
player_data={'bundle':{'id':repo.lower(),'title':title,'join_drop':{'text':drop[1],'url':drop[2]} if drop else None},
 'playlists':[{'id':f.relative_to(p).with_suffix('').as_posix(),'rev':hashlib.sha256(f.read_bytes()).hexdigest(),'title':playlist_title(f),'tracks':playlist_tracks(f.read_text(encoding='utf-8'))} for f in player_lists]}
has_player=bool(player_data['playlists'])
if has_player:
 blob=json.dumps(player_data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
 template=(p/'player-template.html').read_text(encoding='utf-8')
 assert template.count('/*OFMP_DATA*/')==1
 (out/'player.html').write_text(template.replace('/*OFMP_DATA*/',blob),encoding='utf-8')
player_tile='<a class="tile" href="player.html"><h3>Music Player</h3></a>' if has_player else ''
hero='<section class="hero">'+('<img alt="Album artwork" src="'+html.escape(cover_path,quote=True)+'">' if cover_path else '')+'<div><div class="kicker">Live Liner Notes</div><h1>'+html.escape(title)+'</h1><p class="lead">'+html.escape(subtitle)+'</p>'+intro_html+player+cta+'<p><a href="feed.xml">Follow via RSS</a></p></div></section>'
details=re.sub(r'(?m)^!\[.*\]\(.*\)\s*$|^\[(?:Audio|Audio label)\]\(.*\)\s*$|^\[JOIN DROP.*\]\(.*\)\s*$|^\[Follow via RSS\]\(.*\)\s*$','',welcome)
details=details.split('## ',1)
tiles=''.join('<a class="tile" href="'+u+'.html"><h3>'+html.escape(t)+'</h3></a>' for t,u in nav)
(out/'index.html').write_text(shell(title,hero+('<article class="page">'+size_images(md('## '+details[1]))+'</article>' if len(details)>1 else '')+'<h2>Inside the album</h2><div class="tiles">'+tiles+'</div><h2>Open Web Tools</h2><nav class="tiles">'+player_tile+'<a class="tile" href="dirtree.html">DirTree</a><a class="tile" href="smart-bundle.zip" download>Download Smart Bundle</a><a class="tile" href="toolkit.html">Open Web Toolkit</a></nav>'),encoding='utf-8')
if fan:
 (out/'index.html').write_text(shell(title,'<h1>'+html.escape(title)+'</h1>'+intro_html+'<div class="tiles">'+player_tile+tiles+'</div><p><a href="feed.xml">RSS</a> · <a href="dirtree.html">DirTree</a></p><a class="tile" href="smart-bundle.zip" download>Download Smart Bundle</a>'),encoding='utf-8')
rss=Element('rss',version='2.0'); ch=SubElement(rss,'channel')
for k,v in [('title',title+' — Live Liner Notes'),('link',base),('description',subtitle)]:SubElement(ch,k).text=v
for slug in (['discoveries']+[f.relative_to(p).with_suffix('').as_posix() for f in sorted((p/'playlists').glob('*.md'))] if fan else ['liner-notes','track-list','backstage/index']):
 source=(p/(slug+'.md')).read_text(encoding='utf-8')
 item=SubElement(ch,'item')
 for k,v in [('title',source.splitlines()[0].lstrip('# ')),('link',base+slug+'.html'),('guid',base+slug+'.html'),('description',source)]:SubElement(item,k).text=v
(out/'feed.xml').write_bytes(tostring(rss,encoding='utf-8',xml_declaration=True))
collection=[{'title':t,'url':base+u+'.html','markdown':base+u+'.md'} for t,u in nav]
(out/'collection.json').write_text(json.dumps(collection,indent=2),encoding='utf-8')
op=Element('opml',version='2.0');SubElement(SubElement(op,'head'),'title').text=title;body=SubElement(op,'body')
for e in collection:SubElement(body,'outline',text=e['title'],type='link',url=e['url'])
(out/'collection.opml').write_bytes(tostring(op,encoding='utf-8',xml_declaration=True))
# Generate a public file index with relative paths and canonical URLs.
def write_indexes(root, offline=False):
    names=[f.relative_to(root).as_posix() for f in sorted(root.rglob('*')) if f.is_file() and not any(part.startswith('.') for part in f.relative_to(root).parts) and f.name not in ('dirtree.html','dirtree.md','dirtree.json','provenance.json','smart-bundle.zip')]
    if offline:
        names=[n for n in names if not n.endswith('.py') and n != 'bundle-policy.json']
    names += ['dirtree.html','dirtree.md','dirtree.json','provenance.json']
    if not offline:names.append('smart-bundle.zip')
    entries=[{'path':n,'href':quote(n,safe='/'),'url':base+quote(n,safe='/')} for n in sorted(set(names))]
    (root/'dirtree.json').write_text(json.dumps({'title':title,'files':entries},indent=2),encoding='utf-8')
    markdown='# DirTree — '+title+'\n\n'+''.join('- ['+e['path'].replace('[','\\[').replace(']','\\]')+']('+ (e['href'] if offline else e['url']) +')\n' for e in entries)
    (root/'dirtree.md').write_text(markdown,encoding='utf-8')
    links=''.join('<li><a href="'+html.escape(e['href'],quote=True)+'">'+html.escape(e['path'])+'</a></li>' for e in entries)
    (root/'dirtree.html').write_text(shell('DirTree','<article class="page"><h1>DirTree</h1><p>Open collection files directly. <a href="dirtree.md">Markdown DirTree for BonBon</a></p><ul>'+links+'</ul></article>'),encoding='utf-8')
def write_manifest(root):
    records={f.relative_to(root).as_posix():hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(root.rglob('*')) if f.is_file() and f.name not in ('provenance.json','smart-bundle.zip')}
    data={'note':'File integrity only; not independent rights verification. Manifest and enclosing archive excluded.','files':records}
    (root/'provenance.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
(out/'llms.txt').write_text('# '+title+'\n\n'+''.join('- ['+t+']('+base+u+'.md)\n' for t,u in nav),encoding='utf-8')
write_indexes(out)
policy=json.loads((p/'bundle-policy.json').read_text(encoding='utf-8'))
with tempfile.TemporaryDirectory() as tmp:
    offline=Path(tmp)/'bundle'
    shutil.copytree(out,offline)
    # Do not distribute recordings unless the publisher explicitly opts in.
    if not fan and not policy.get('include_audio_in_zip',False):
        for f in (offline/'music').rglob('*'):
            if f.is_file() and f.suffix.lower() not in ('.md','.txt','.html'):
                f.unlink()
        home=(offline/'index.html').read_text(encoding='utf-8')
        home=re.sub(r'<audio\b[^>]*>.*?</audio>', '<p>Audio is available on the published website when authorized.</p>',home,flags=re.S)
        (offline/'index.html').write_text(home,encoding='utf-8')
    # The extracted copy is already the bundle; no recursive ZIP link.
    home=(offline/'index.html').read_text(encoding='utf-8').replace('<a class="tile" href="smart-bundle.zip" download>Download Smart Bundle</a>','<a class="tile" href="README.html">Make It Yours</a>')
    (offline/'index.html').write_text(home,encoding='utf-8')
    for name in ('build-html.py','localize-images.py','bundle-policy.json','.gitignore')+(('player-template.html',) if has_player else ()):
        shutil.copy2(p/name,offline/name)
    shutil.copytree(p/'.github',offline/'.github')
    if fan:
        (offline/'agent.md').write_text('# My musical interests\n\nDescribe your interests here.\n',encoding='utf-8')
        (offline/'sources.md').write_text('# Discovery sources\n\n- [x] RSSAmp\n- [ ] MusicBrainz\n- [ ] ListenBrainz\n- [ ] Known RSS feeds\n',encoding='utf-8')
    write_indexes(offline,offline=True)
    write_manifest(offline)
    with zipfile.ZipFile(out/'smart-bundle.zip','w',zipfile.ZIP_DEFLATED) as z:
        for f in sorted(offline.rglob('*')):
            if f.is_file():z.write(f,f.relative_to(offline).as_posix())
    with zipfile.ZipFile(out/'smart-bundle.zip') as z:
        assert z.testzip() is None
        assert {'index.html','README.md','dirtree.json','dirtree.md','toolkit.md','provenance.json','build-html.py','.github/workflows/publish.yml'}|({'player.html','player-template.html'} if has_player else set()) <= set(z.namelist())
write_manifest(out)
shutil.copy2(out/'provenance.json',p/'provenance.json')
