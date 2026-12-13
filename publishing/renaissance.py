"""Publish just the new static reading page and its entry against the active edition."""
from pathlib import Path
from html.parser import HTMLParser
import os,hashlib,re,json,tempfile,shutil,fcntl,subprocess,sys,time
from concurrent.futures import ThreadPoolExecutor
def sha(b):return hashlib.sha256(b).hexdigest()
SHA={'index.html': '845fbe86a3687d172d315ecb9ff095885652a19d6ecc47c74cea9b15edc47389', 'sky.webp': '35f10c69ef4cab965111490b67eba6805e194cd838857ea5d078464903cc957d', 'inquiry.webp': '88592fb35fb13122681ec73730c32b2368594f22fe7f90cb9661261006b99f3e', 'galaxy.webp': '4ccbd1a8a750b8e9b554feeaca31da94bb0d7605cda619143bf051e6d2995c5e', 'classroom.webp': '2dd9ad2611f376352e8b9092746a477d630742cd3ee64160734c94865f3dae93'}
link='/read/renaissance/'
entry='read/start/index.html'
page='read/renaissance/index.html'
title='第二次文艺复兴 — 三道哲学'
url='https://www.triatao.com'+link
description='让更多人成为自己生命的创造者，也成为人类文明的共同创造者。'
def fetch(rev,key):
    file='dist/read/renaissance/'+key
    paths=['https://raw.githubusercontent.com/solarflare2027/triatao-philosophy/'+rev+'/'+file,
        'https://api.github.com/repos/solarflare2027/triatao-philosophy/contents/'+file+'?ref='+rev,
        'https://cdn.jsdelivr.net/gh/solarflare2027/triatao-philosophy@'+rev+'/'+file]
    for uri in paths:
        req=subprocess.run(['curl','-H','Accept: application/vnd.github.raw+json','--connect-timeout','6','--max-time','25','-fsSL',uri],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        if req.returncode==0 and sha(req.stdout)==SHA[key]:return req.stdout
    raise ValueError('Could not verify '+key)
def download(rev):
    assert re.fullmatch('[0-9a-f]{40}',rev)
    with ThreadPoolExecutor(max_workers=5) as pool:
        return dict(zip(SHA,pool.map(lambda k: fetch(rev,k),SHA)))
class Copy(HTMLParser):
    def __init__(self):
        super().__init__()
        self.data=[]
        self.reading=False
    def handle_starttag(self,t,a):
        if t=='main':self.reading=True
    def handle_endtag(self,t):
        if t=='main':self.reading=False
    def handle_data(self,d):
        if self.reading:self.data.append(d)
def meta(b):
    p=Copy()
    p.feed(b.decode())
    t=' '.join(''.join(p.data).split())
    return dict(textHash=sha(t.encode()),textLength=len(t.encode('utf-16-le'))//2,htmlHash=sha(b))
def entry_patch(b):
    t=b.decode()
    a,sep,rest=t.partition('<div class="wl-mission-copy">')
    body,end,z=rest.partition('</div></section>')
    assert sep and end and 'wl-horizon-heading' in a and '第二次文艺复兴' in a
    if link in body:
        assert '阅读《第二次文艺复兴》' in body and '/read/practice/' not in body
        return b
    old='<p>哲人王是一种在选择与实践中创造的人格。求真的智慧、创造的能力与成就他人的意愿，在这里汇合；更多人独立思考、自主创造，思想、艺术、科学与现实事业由此共同生长。</p>'
    new='<p>我们相信，一场新的文艺复兴正在展开。它以人的自主觉醒为起点，以创造力的普遍释放为目标，以社会结构的进化为条件。</p><p>'+description+'</p>'
    target='<a class="wl-text-link" href="/read/practice/">让认识进入实践'
    assert body.count(old)==body.count(target)==1
    changed=body.replace(old,new).replace(target,'<a class="wl-text-link" href="'+link+'">阅读《第二次文艺复兴》')
    assert 'A Philosophy for the Second Renaissance' in changed
    return (a+sep+changed+end+z).encode()

essay='read/essay/index.html'
intro='<h2 id="preface-beginning">为什么写这本书？</h2>\n<p>如果有一天，我拥有了足以改变世界的力量，我怎么知道，自己正把世界带向一个更好的方向？</p>\n<p>这个问题让我回到三个更根本的问题。</p>\n<p class="rn-parallel">世界是什么？它如何运行？<br/>我是谁？我选择成为怎样的人？<br/>我如何与他人一起，创造一个我们愿意生活其中的世界？</p>\n<p>在现实中，这三个问题常常出现在同一个选择里。</p>\n<p>以投资为例。面对一项新技术，我要判断它能否实现、会给社会带来什么变化。我还要问自己，为什么愿意把时间和资本交给这群人？如果他们成功了，谁会因此获得怎样的机会？</p>\n<p>我对世界的认识，决定了我能看见哪些可能。我想成为怎样的人，影响着我愿意支持哪一种未来。而每一次选择，都在让其中一种未来更接近现实。</p>\n<p>我写《三道哲学》，希望把这三个问题放在一起，追究到底。</p>\n<h2 id="preface-life">生命的意义</h2>\n<p>其中，最切身的一个问题是，我想怎样度过这一生？</p>\n<p class="essay-key">通过体验，认识自己。<br/>通过选择，创造自己。<br/>通过创造，体验自己。</p>\n<p>这三句话，是我对生命意义的理解。</p>\n<p>一个人可以一直相信自己珍视真理。直到有一天，新的证据推翻了他公开坚持多年的判断，他才知道，自己有多在意别人的眼光。</p>\n<p>这时，他仍然可以选择。他可以承认错误，把改变自己判断的证据也公之于众。做出这个选择，他就亲身体验了，坚持求真究竟意味着什么。</p>\n<p>每一次这样的体验，都让我们更了解自己。下一次选择，又给了我们重新创造自己的自由。</p>\n<h2 id="preface-three">天道、人道与王道</h2>\n<p>要理解人如何创造自己，我还想追问，生命从何而来？意识与创造有怎样的关系？我们所体验的世界，又是如何形成的？这也决定了这本书从哪里开始。</p>\n<h3 id="preface-tian">天道 · 认识世界</h3>\n<p class="rn-way-name" lang="en">THE WAY OF THE UNIVERSE</p>\n<p>从万物的本源出发，探索事物如何生成、如何变化。我们要弄清一种现象为什么发生，在什么条件下会改变，进而形成自己的世界观。</p>\n<h3 id="preface-ren">人道 · 创造自己</h3>\n<p class="rn-way-name" lang="en">THE WAY OF BECOMING</p>\n<p>向内观察，认识自己的信念、情绪和行为如何相互影响。当我们能觉察并接纳内心的反应，便有了重新选择的余地。日复一日的选择，逐渐塑造了我们的人生。</p>\n<h3 id="preface-wang">王道 · 改变世界</h3>\n<p class="rn-way-name" lang="en">THE WAY OF LEADERSHIP</p>\n<p>从领导自己开始，学会看清形势、选择方向、汇聚人才、运用资源。领导者还要为他人创造条件，让每个人都能施展所长，也让一项事业在自己离开后依然能够成长。</p>\n<h2 id="preface-philosopher">我所理解的哲人王</h2>\n<p>柏拉图曾把哲学家的智慧与治理城邦的责任联系起来。今天，我更关心这个理想与每个人的关系。</p>\n<p>当我的判断只影响自己，犯错的代价主要由我承担。当我开始领导一个团队、管理一笔资本，我的判断也会影响许多人的生活。我拥有的力量越大，就越有责任追问，我凭什么相信自己是对的？谁能指出我的错误？</p>\n<p>在我看来，哲人王是一种在选择与实践中逐渐形成的人格。一个人追寻真理，依照自己的认识行动，愿意为后果负责，也愿意在事实面前修正自己。</p>\n<p>而衡量他如何运用力量，我尤其看重一点。</p>\n<p class="essay-key">有多少人因为他的存在，获得了独立判断、自主选择和开创事业的能力？</p>\n<h2 id="preface-choice">我的选择</h2>\n<p>我很敬仰文艺复兴时期的洛伦佐·德·美第奇。他对诗人、学者和艺术家的支持，让我看到，财富可以给一个有才华的人争取到时间，让他有机会完成一件也许要用一生才能完成的作品。</p>\n<p class="rn-credo-cn">创造财富是一种成就，而运用财富成就人才、推动文明进步，才是一种历史遗产。</p>\n<p>成为这样的哲人王，是我为自己选择的人生方向。我希望以哲学追寻真理，以投资发现并支持有创造力的人，以领导汇聚志同道合的伙伴，让更多人有条件去做他们认定值得做的事。</p>\n<p id="preface-renewal">我希望与大家共同推动「<a class="rn-renewal-link" href="/read/renaissance/">第二次文艺复兴</a>」。当更多人能自主选择人生的方向，也有时间、知识和资源去实现自己的选择，他们便能成为自己生命的创造者，也成为人类文明的共同创造者。</p>\n<h2 id="preface-invitation">写给读者</h2>\n<p id="preface-inquiry">读这本书时，我希望你也问一句，作者凭什么相信自己是对的？</p>\n<p>你可以从自己最关心的问题读起，检验书中的论证，拿它与你的经验对照。如果你发现了我忽略的事实，或者找到了更好的解释，我希望有机会听到。</p>\n<p>如果一项认识经得起检验，下一次面临选择时，我们又会因此做出什么改变？</p>\n<p class="essay-key">让看见真理的人走出来改变世界，<br/>让改变世界的人不断追寻真理。</p>\n<p class="rn-credo" lang="en">It is time for those who see the truth to change the world, and for those who change the world to seek truth.</p>\n<p class="rn-closing-mission" lang="en"><a class="rn-renewal-link" href="/read/renaissance/">To Advance the Second Renaissance of Human Civilization.</a></p>\n'
def essay_patch(b):
    data=b.decode()
    art,=re.findall(r'<article [^>]*>(.*?)</article>',data,re.S)
    if art==intro:
        assert '/read/renaissance/' in data and 'rn-renewal-link' in data
        return b
    words=re.sub(r'\s+','',re.sub('<[^>]+>','',art))
    assert sha(words.encode())=='50db0b3efea8343db9d2cf7b1dbab7e5e281ebb051edb76ec7e4edaaf3464d94','Preface has changed'
    links,=re.findall('<nav aria-label="本页小节">(.*?)</nav>',data,re.S)
    nav=''.join('<a class="rr-toc-question" href="#'+i+'">'+label+'</a>' for i,label in re.findall('<h2 id="([a-z-]+)">(.*?)</h2>',intro))
    assert nav.count('<a ')==6
    assert set(re.findall('id="(preface-[^"]+)"',art))==set(re.findall('id="(preface-[^"]+)"',intro))
    style='<style>.rn-preface .essay-prose a.rn-renewal-link{color:var(--essay-accent);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:.23em;text-decoration-color:#b5a37e}.rn-preface .essay-prose a.rn-renewal-link:hover{color:var(--essay-ink);text-decoration-color:currentColor}#preface-renewal,#preface-inquiry{scroll-margin-top:150px}</style>'
    return data.replace(art,intro,1).replace(links,nav,1).replace('</head>',style+'</head>',1).encode()

def plan(root,payload):
    assert root==root.resolve(strict=True)
    def orig(name):
        p=root/name
        assert p==p.resolve(strict=True) and p.is_file()
        return p.read_bytes()
    assert set(SHA)==set(payload)
    for k,data in payload.items():assert sha(data)==SHA[k],k
    for req in ['site-runtime.js','page-styles/5f6235fc924fc9d2.css','reading-state.css','renaissance-entries.css','canonical-routes.js']:
        assert (root/req).is_file(),req
    edits={link[1:]+k:val for k,val in payload.items()}
    if (root/link[1:]).exists():
        assert (root/link[1:]).resolve()==root/link[1:]
        assert all(orig(k)==v for k,v in edits.items()),'A different page already exists'
    edits[entry]=entry_patch(orig(entry))
    edits[essay]=essay_patch(orig(essay))
    man='readable-manifest.json'
    m=json.loads(orig(man))
    cur,=[p for p in m['pages'] if p['route']=='start']
    cur.update(meta(edits[entry]))
    preface,=[p for p in m['pages'] if p['route']=='essay']
    preface.update(meta(edits[essay]))
    stats=meta(edits[page])
    existing=[p for p in m['pages'] if p['route']=='renaissance']
    if not existing:m['pages'].append(dict(route='renaissance',url=url,title=title,**stats))
    else:assert existing[0]['htmlHash']==stats['htmlHash']
    row=dict(href='renaissance',name='第二次文艺复兴',summary=description,group='三道')
    for name in ('reading-catalog.js','search-catalog.js','route-config.js'):
        data=orig(name).decode()
        prefix,sp,body=data.partition(' = ')
        assert sp and body.strip().endswith(';')
        obj=json.loads(body.strip()[:-1])
        if name=='route-config.js':
            obj['essay']['contentKey']=preface['textHash'][:16]
            obj['start']['contentKey']=cur['textHash'][:16]
            obj['renaissance']=dict(section='start',contentKey=stats['textHash'][:16],standalone=False)
        else:
            if any(r['href']=='renaissance' for r in obj):continue
            pos=next(i for i,r in enumerate(obj) if r['href']=='start')
            item=dict(row)
            if name=='search-catalog.js':
                item.update(kind='reading',stage='current',keywords='哲人王之道 自主觉醒 创造力 社会结构 我们的使命 复兴宣言 The Second Renaissance',section='start')
            obj.insert(pos+1,item)
        edits[name]=(prefix+sp+json.dumps(obj,ensure_ascii=False,separators=(',',':'))+';\n').encode()
    sm=orig('sitemap.xml').decode()
    if url not in sm:
        assert sm.count('</urlset>')==1
        edits['sitemap.xml']=sm.replace('</urlset>','  <url><loc>'+url+'</loc></url>\n</urlset>').encode()
    for key,b in edits.items():
        if key in m['sourceFiles']:m['sourceFiles'][key]=sha(b)
    edits[man]=(json.dumps(m,ensure_ascii=False,indent=2)+'\n').encode()
    return {k:b for k,b in edits.items() if not (root/k).exists() or orig(k)!=b}
def put(root,changes):
    for name,data in changes.items():
        path=root/name
        path.parent.mkdir(mode=0o755,exist_ok=True)
        assert path.parent.resolve()==path.parent
        with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as out:
            out.write(data)
            os.fchmod(out.fileno(),0o644)
        os.replace(out.name,path)
        for ext in ['.br','.gz']:
            cache=Path(str(path)+ext)
            if cache.is_file():cache.unlink()
def lookup(host,rel):
    protocol,port=('http','80') if host.startswith('http:') else ('https','443')
    host=host.split(':')[-1]
    u=protocol+'://'+host+'/'+re.sub('index[.]html$','',rel)
    return subprocess.check_output(['curl','-fsS','--max-time','8','--noproxy','*','--resolve',host+':'+port+':127.0.0.1',u],stderr=subprocess.PIPE)
def switch(base,name,target):
    with tempfile.TemporaryDirectory(dir=base) as d:
        path=Path(d)/name
        path.symlink_to(target)
        os.replace(path,base/name)
def publish(base,payload):
    with (base/'.deploy.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        now=base/'current'
        before=now.resolve(strict=True)
        print('Baseline',before.name,flush=True)
        assert now.is_symlink() and before.parent==base/'releases'
        assert not (base/'previous').exists() or (base/'previous').is_symlink()
        edits=plan(before,payload)
        if not edits:
            print('Already live')
            return
        v=os.statvfs(base)
        print('Free MiB',v.f_bavail*v.f_frsize//1048576,'changes',sorted(edits),flush=True)
        assert v.f_bavail*v.f_frsize>1024**3+sum(map(len,edits.values())) and v.f_favail>3000
        host=None
        for h in ['philosophy.triatao.com','triatao.com','www.triatao.com','http:www.triatao.com','http:triatao.com']:
            try:
                if lookup(h,entry)==(before/entry).read_bytes():
                    host=h
                    break
            except subprocess.CalledProcessError:pass
        assert host,'No matching HTTPS origin'
        release=Path(tempfile.mkdtemp(dir=before.parent,prefix=time.strftime('%Y%m%dT%H%M%SZ-renaissance-')))
        try:
            subprocess.run(['cp','-al',str(before)+'/.',str(release)],check=True)
            release.chmod(0o755)
            put(release,edits)
            assert all((release/k).read_bytes()==b for k,b in edits.items())
            assert not plan(release,payload)
            assert before==now.resolve() and plan(before,payload)==edits
            switch(base,'current',release)
            try:
                for path in [entry,essay,page]+[link[1:]+k for k in SHA if not k.endswith('.html')]:
                    assert lookup(host,path)==(release/path).read_bytes(),path
                switch(base,'previous',before)
            except BaseException:
                if now.resolve()==release:switch(base,'current',before)
                raise
        except BaseException:
            if now.resolve()==before:shutil.rmtree(release)
            raise
        print('LIVE',release.name,'origin',host,'checked entry, preface, article, four pictures',flush=True)
if __name__=='__main__':
    os.umask(0o022)
    publish(Path('/var/www/triatao'),download(sys.argv[1]))
