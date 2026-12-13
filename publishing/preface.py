"""Update the preface body and contents in the current edition. Keep surrounding pages intact."""
from pathlib import Path
import fcntl,hashlib,json,os,re,shutil,subprocess,tempfile,time
from html.parser import HTMLParser
entry='read/essay/index.html'
essay='<h2 id="preface-beginning">我们为什么需要一套新的哲学？</h2>\n<p>人类从未停止过对真理的追寻。</p>\n<p>从古希腊哲学家对世界本原的追问，到东方先贤对天道、人性与治世之道的探索，从文艺复兴时期的人文思潮，到现代科学对宇宙、生命与意识的不断发现，人类始终试图回答几个最古老的问题。</p>\n<p class="rn-parallel">世界究竟是什么？它如何运行？<br/>我是谁？我为什么存在？我应该成为怎样的人？<br/>我们应该如何与他人相处、组织社会，并创造一个更美好的世界？</p>\n<p>这些问题看似彼此独立，实际上构成了人类认识世界、认识自己和改变世界的完整过程。</p>\n<p>然而，知识的积累并不必然带来智慧的增长，技术的进步也不必然带来文明的进步。</p>\n<p>我们越来越擅长改变外部世界，却未必真正理解世界的本质。我们越来越有能力创造物质财富，却未必知道如何创造自己。我们越来越能够影响他人，却未必懂得如何真正领导与成就他人。</p>\n<p>究竟什么样的世界观、生命观与领导哲学，才能帮助人类将知识转化为智慧，将能力转化为创造，将个人的成就转化为文明的进步？</p>\n<p>这正是《三道哲学》试图探索的问题。</p>\n<p>我希望建立一套独立的哲学体系，从世界的根本原理出发，理解生命的意义，探索人的自我创造，并进一步研究如何通过领导与协作，将这些认识转化为改变世界的力量。</p>\n<h2 id="preface-life">生命的意义</h2>\n<p>生命的意义究竟是什么？</p>\n<p class="essay-key">在我看来，生命的意义在于——<br/>通过体验，认识自己。<br/>通过选择，创造自己。<br/>通过创造，体验自己。</p>\n<p>我们通过真实的生命体验，逐渐认识自己是谁、相信什么、珍视什么，以及自己真正想要成为什么样的人。</p>\n<p>然而，认识自己并不是终点。</p>\n<p>生命同样是一场创造。我们通过每一次选择，决定自己想要成为谁，再通过行动，将选择逐渐转化为现实。</p>\n<p>创造产生新的体验，新的体验又带来更深的认识。认识与创造构成了生命不断展开、不断深化的过程。</p>\n<p>如果生命通过体验认识自己，那么，这种认识的根源在哪里？</p>\n<p>对生命意义的追问，也为我理解存在本身提供了一把钥匙。</p>\n<p>存在如何认识自身？意识与创造之间是什么关系？宇宙为什么会呈现出我们所体验到的世界？</p>\n<p>我希望从这些根本问题出发，逐步建立自己的理解与论证。</p>\n<h2 id="preface-three">三道 · 认识世界、创造自己、改变世界</h2>\n<p>《三道哲学》（TRIA TAO）由三个相互联系的维度构成。</p>\n<p id="preface-tian"><strong>天道，认识世界。</strong>研究世界的本质、根本规律及其运行机制，建立独立的世界观，并在实践中检验自己的认识。</p>\n<p id="preface-ren"><strong>人道，创造自己。</strong>认识人的本质，唤醒自主意识，通过选择与实践，成为自己愿意成为的人。认识自己，是为了更自由地创造自己。</p>\n<p id="preface-wang"><strong>王道，改变世界。</strong>从领导自己开始，识别人才、成就他人，建立能够持续成长的组织，让更多人发挥自己的潜能，将个人的智慧与创造力转化为共同的力量。</p>\n<h2 id="preface-philosopher">哲人王 · 智慧与行动的统一</h2>\n<p>古希腊哲学家柏拉图曾提出哲人王的理想。</p>\n<p>在他看来，治理城邦的人应当追求智慧、认识善，并以理性指导公共事务。</p>\n<p>这一理想提出了一个至今仍然重要的问题。</p>\n<p>如果一个人拥有智慧，却不愿意参与改变世界，或者一个人拥有改变世界的力量，却不追求真理，那么他是否真正具备领导文明的能力？</p>\n<p>我认为，哲学与领导不应该彼此分离。</p>\n<p>哲学让我们认识世界、追寻真理。自我创造使我们能够依照自己的选择生活。领导则让我们把智慧与创造转化为改变现实的力量。</p>\n<p class="essay-key">这三者的统一，就是我所理解的哲人王之道。</p>\n<p>在我看来，哲人王是一个人通过一生的选择、创造与实践，逐渐实现的理想人格。</p>\n<p class="rn-parallel">他追求真理，但不把自己的认识当作不可修正的教条。<br/>他拥有力量，懂得力量的意义在于创造。<br/>他追求成就，却不将个人成功视为最终目的。<br/>他能够领导自己，也愿意成就他人。<br/>他思考世界应该是什么样子，更愿意承担责任，将理想付诸实践。</p>\n<p>这是一种智慧与行动、个人创造与集体创造、理想与现实相统一的人格。</p>\n<h2 id="preface-choice">我的选择 · 创造一个哲人王</h2>\n<p>我尤其认同这样一种价值观。</p>\n<p class="body-quotation rn-credo" lang="en">To create wealth is an achievement. To use wealth to empower talent and advance civilization is a legacy.</p>\n<p class="rn-credo-cn">创造财富是一种成就，而运用财富成就人才、推动文明进步，才是一种历史遗产。</p>\n<p>这也让我更加明确自己想要创造怎样的人生。</p>\n<p>我选择用自己的一生，去创造一个哲人王。</p>\n<p class="essay-key">一个将哲学智慧、资本力量与领导能力结合起来，推动人类文明进步的人。</p>\n<p>我希望通过哲学建立对世界与生命的深刻理解，通过投资发现价值、配置资本、支持真正有创造力的人，通过领导建立优秀的团队与组织，让更多人的才华与潜能得到释放。</p>\n<p>我希望将三者统一起来，让求真的智慧指导实践，让创造财富的能力成就他人，让个人的事业为文明进步作出贡献。</p>\n<p>这是我为自己选择的方向，也是我愿意用一生去实践的道路。</p>\n<p id="preface-renewal">我希望与所有追寻真理、热爱创造、愿意改变世界的人一起，推动人类文明的<a class="rn-renewal-link" href="/read/renaissance/">第二次文艺复兴</a>。让更多人成为自己生命的创造者，也成为人类文明的共同创造者。</p>\n<h2 id="preface-invitation">一条共同创造未来的道路</h2>\n<p id="preface-inquiry">我们以追求真理为起点，以独立思考为方法，以生命体验为检验，以持续创造为方向。</p>\n<p>我们不预设真理已经被某个人或某套理论完全掌握，也不把任何哲学传统视为不可质疑的权威。</p>\n<p>东方哲学、西方哲学、现代科学，以及人类在不同领域积累的智慧，都是我们认识世界的重要资源。</p>\n<p>但我们最终要形成自己的问题、论证与判断。</p>\n<p>每一项认识都应该接受实践的检验，每一个判断都应该允许新的证据挑战，每一种理论都应该保留自我修正的可能。</p>\n<p>我不希望你只是接受我的观点，更不希望你成为某种思想的追随者。</p>\n<p>我希望你能够独立思考，亲自体验，形成自己的认识，选择自己愿意成为的人，并将自己的智慧与创造力投入现实世界。</p>\n<p>如果这套哲学能够帮助你看清世界、认识自己、创造自己，并最终成就更多的人，它就会通过你的选择与实践，继续生长。</p>\n<p>我邀请所有认同这一愿景的人加入我们。</p>\n<p class="essay-key">“如果看见真理的人不去改变世界，<br/>或者改变世界的人不去追问真理，<br/>那么人类的新时代将永远无法到来。”</p>\n<p class="rn-credo" lang="en">It is time for those who see the truth to change the world, and for those who change the world to seek truth.</p>\n<p class="rn-closing-mission" lang="en"><a class="rn-renewal-link" href="/read/renaissance/">To Advance the Second Renaissance of Human Civilization.</a></p>\n'
previous='5c431131c694f27e7dd2b334923f72f46502104932b058229e80f8fc828d87a6'
def sha(data):return hashlib.sha256(data).hexdigest()
def section(s,start,end):
    before,sep,last=s.partition(start)
    part,stop,after=last.partition(end)
    if not sep or not stop or start in last: raise ValueError('Unexpected layout')
    return before+sep,part,stop+after
def patch(src):
    s=src.decode()
    a,old,z=section(s,'<article aria-label="序言正文" class="prose essay-prose">','</article>')
    if old==essay:return src
    assert sha(old.encode())==previous,'Preface changed since review'
    assert re.findall(r'id="(preface-[a-z]+)"',old)==re.findall(r'id="(preface-[a-z]+)"',essay)
    assert old.count('href="/read/renaissance/"')==essay.count('href="/read/renaissance/"')==2
    left,toc,right=section(a,'<nav aria-label="本页小节">','</nav>')
    links=''.join('<a class="rr-toc-question" href="#'+k+'">'+v+'</a>' for k,v in re.findall('<h2 id="([a-z-]+)">(.*?)</h2>',essay))
    assert re.findall('href="(.*?)"',links)==re.findall('href="(.*?)"',toc) and links.count('<a ')==6
    return (left+links+right+essay+z).encode()
class Text(HTMLParser):
    def handle_data(self,data):self.words.append(data)
def plan(root):
    def read(key):
        p=root/key
        assert p.resolve(strict=True)==p and p.is_file()
        return p.read_bytes()
    before=read(entry)
    after=patch(before)
    if after==before: return {}
    assert patch(after)==after
    assert (root/'read/renaissance/index.html').is_file()
    conf='route-config.js'
    manifest='readable-manifest.json'
    man=json.loads(read(manifest))
    page,=[p for p in man['pages'] if p['route']=='essay']
    parser=Text()
    parser.words=[]
    parser.feed(after.decode().split('<main ',1)[1].split('>',1)[1].split('</main>',1)[0])
    text=' '.join(''.join(parser.words).split())
    digest=sha(text.encode())
    page.update(htmlHash=sha(after),textLength=len(text.encode('utf-16-le'))//2,textHash=digest)
    config=read(conf).decode()
    prefix,blob=config.split(' = ',1)
    old=json.loads(blob.strip().rstrip(';'))
    changed,n=re.subn('("essay"\\s*:\\s*\\{[^{}]*?"contentKey"\\s*:\\s*")[a-z0-9]+(")',lambda m:m[1]+digest[:16]+m[2],config)
    assert n==1
    old['essay']['contentKey']=digest[:16]
    assert old==json.loads(changed.split(' = ',1)[1].strip().rstrip(';'))
    edits={entry:after,conf:changed.encode()}
    for name,buf in edits.items():
        if name in man['sourceFiles']: man['sourceFiles'][name]=sha(buf)
    edits[manifest]=(json.dumps(man,ensure_ascii=False,indent=2)+'\n').encode()
    return edits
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
def publish(base):
    with (base/'.deploy.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        now=base/'current'
        before=now.resolve(strict=True)
        print('Baseline',before.name,flush=True)
        assert now.is_symlink() and before.parent==base/'releases'
        assert not (base/'previous').exists() or (base/'previous').is_symlink()
        edits=plan(before)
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
        release=Path(tempfile.mkdtemp(dir=before.parent,prefix=time.strftime('%Y%m%dT%H%M%SZ-preface-')))
        try:
            subprocess.run(['cp','-al',str(before)+'/.',str(release)],check=True)
            release.chmod(0o755)
            put(release,edits)
            assert all((release/k).read_bytes()==b for k,b in edits.items())
            assert not plan(release)
            assert before==now.resolve() and plan(before)==edits
            switch(base,'current',release)
            try:
                for path in [entry,'read/renaissance/index.html','read/start/index.html']:
                    assert lookup(host,path)==(release/path).read_bytes(),path
                switch(base,'previous',before)
            except BaseException:
                if now.resolve()==release:switch(base,'current',before)
                raise
        except BaseException:
            if now.resolve()==before:shutil.rmtree(release)
            raise
        print('LIVE',release.name,'origin',host,'preface updated; verified preface, start and renaissance',flush=True)
if __name__=='__main__':
    os.umask(0o022)
    publish(Path('/var/www/triatao'))
