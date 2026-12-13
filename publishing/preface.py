"""Update the preface body and contents in the current edition. Keep surrounding pages intact."""
from pathlib import Path
import fcntl,hashlib,json,os,re,shutil,subprocess,tempfile,time
from html.parser import HTMLParser
entry='read/essay/index.html'
essay='<h2 id="preface-beginning">我们为什么需要一套新的哲学？</h2>\n<p>人类在认识世界的过程中，逐渐获得了改变世界的力量。今天，这种力量已经深刻地改变了人类自身的命运。</p>\n<p>然而，我们越有能力决定未来将会怎样，就越需要回答一个更根本的问题。</p>\n<p class="essay-key">我们究竟希望创造一个怎样的世界？</p>\n<p>要回答这个问题，我们首先需要理解人。我们怎样看待人的本质，怎样理解生命的意义，就会怎样判断什么值得追求，怎样运用我们所拥有的知识、财富与权力。</p>\n<p>而要理解人，又必须回到人所处的宇宙。生命从何而来？意识与创造有怎样的关系？在一个有其内在规律的世界里，人的自由何以可能？</p>\n<p>追问文明的方向，最终把我们带回了哲学最古老的问题。沿着相反的方向思考，我又发现，我们对这些根本问题的回答，正通过每个人的选择，参与塑造人类文明的未来。</p>\n<p>这使我越来越确信，世界观、生命观与领导哲学之间，有着必须贯通的内在联系。</p>\n<p>我们需要从对世界本质与规律的认识中获得智慧，从对生命意义的理解中确立创造的方向，再通过人的自主选择、领导与协作，使我们所向往的世界逐渐成为现实。</p>\n<p>建立这样一套哲学，是我写作《三道哲学》的初衷。</p>\n<h2 id="preface-life">从存在的本源，到生命的意义</h2>\n<p>我最初的追问是，这个世界究竟是如何运作的？</p>\n<p>从纷繁的现象追溯到现象背后的规律，再从规律追问万物共同的本源，我逐渐意识到，任何关于世界的完整理解，都必须把那个正在认识世界的“我”也包含在内。</p>\n<p>人是宇宙的一部分。人的意识、意志与创造力，同样属于这个世界。既然宇宙之中产生了能够认识自身、并且有意识地参与创造的生命，那么，认识与创造在存在本身之中，究竟具有怎样的意义？</p>\n<p>这使我开始从一个新的角度理解“道”。</p>\n<p>在《三道哲学》中，道是万物共同的源头，具有觉知与创造性。我认为，道本自具足。也正因如此，我曾反复追问，既然本自具足，创造的意愿从何而来？</p>\n<p>我对这个问题的理解，始于对“认识”本身的思考。</p>\n<p>知道自己具有怎样的可能，与亲身体验自己成为怎样的存在，是两种不同的认识。前者可以存在于意识之中，后者需要有具体的存在形式，需要差异与参照，需要在与其他存在的关系中，体验自身的选择与创造。</p>\n<p>由此，创造有了源于丰盈的动因。源头愿意将自身内在的可能表达出来，在万物的生成、相互作用与持续变化之中，从无数不同的角度认识和体验自身。</p>\n<p>这是我在《天道》中尝试论证的本体论主张。这一认识也改变了我对生命的理解。</p>\n<p>我们既是生命的体验者，也是生命的创造者。对于生命的意义，我愿用三句话来表达。</p>\n<p class="essay-key">通过体验，认识自己。<br/>通过选择，创造自己。<br/>通过创造，体验自己。</p>\n<p>通过已经发生的体验，我逐渐认识自己。可无论我对过去的自己了解得多么深入，过去都无法替我回答一个面向未来的问题。</p>\n<p class="essay-key">我选择成为谁？</p>\n<p>在“我已经成为谁”与“我选择成为谁”之间，我看见了人的自由。</p>\n<p>选择使生命有了方向。我们把选择付诸行动，使内在的意愿取得现实的形式，也由此亲身体验成为自己所选择的那个人，究竟意味着什么。新的体验又使我们对自身有了更深的认识，得以重新审视自己的选择，发现尚未实现的可能。</p>\n<p>生命就在认识与创造的往复之中，不断超越它已经呈现出来的样子。</p>\n<h2 id="preface-three">三道如何贯通</h2>\n<p>从世界的本源追问到人的自主创造，再从个体生命走向人类共同的命运，《三道哲学》由此展开。</p>\n<h3 id="preface-tian">天道 · 认识世界</h3>\n<p class="rn-way-name" lang="en">THE WAY OF THE UNIVERSE</p>\n<p>天道研究世界的本质、根本规律及其运行机制。沿着本源、创造与变化，我们追问万物何以可能，可能如何成为现实，现实又如何持续生成与变化。</p>\n<p>我希望由此建立起一套独立的世界观。独立，意味着对自己所相信的每一个重要判断，都能说清它从何而来，依据何在，在什么条件下成立，又会因为什么新的认识而改变。</p>\n<p>我们对规律理解得越深，就越能分辨，哪些条件必须尊重，哪些条件可以改变，哪些尚未实现的可能值得我们去创造。</p>\n<h3 id="preface-ren">人道 · 创造自己</h3>\n<p class="rn-way-name" lang="en">THE WAY OF BECOMING</p>\n<p>然而，对世界的认识能够帮助我判断什么可以实现，却无法替我决定什么值得用一生去实现。</p>\n<p>人道从认识自己开始，探索人的本质、意识的活动与自我创造的机制。我们既要认识自己的身体、所承担的角色与内在意识，也要看清自己的信念、情绪、欲望与习惯，如何在不知不觉中影响着选择。</p>\n<p>一个更深的自由问题由此出现。即使我有能力得到自己想要的一切，我是否真正有能力选择自己想要什么？</p>\n<p>从觉察、接纳到选择，我们逐渐从惯性的反应中醒来。由此，人的创造力开始有了自主的方向。我们可以有意识地选择自己愿意成为的人，并通过持续的创造，活出这一选择。</p>\n<h3 id="preface-wang">王道 · 改变世界</h3>\n<p class="rn-way-name" lang="en">THE WAY OF LEADERSHIP</p>\n<p>每个人都在创造自己的人生，而我们创造人生所需要的条件，很大程度上来自他人的创造。与此同时，我们所作的选择，也在改变他人的处境，扩大或限制他们能够拥有的可能。</p>\n<p>正是这种相互依存，使个人的自由与人类共同的命运联系在一起。</p>\n<p>王道研究人如何领导自己，如何洞察形势、选择方向、汇聚人才、运用资源，如何将众人的智慧与能力转化为共同创造的力量。</p>\n<p>其中最值得我深究的，是如何让一项共同的事业，在实现其目标的过程中，也使参与其中的人越来越有能力独立判断、自主创造，进而成就更多人。</p>\n<p>至此，三道重新汇合。我们对世界的认识引导自己的选择，我们所成为的人决定自己如何运用力量，而运用力量所产生的真实后果，又反过来检验我们对世界与自身的认识。</p>\n<h2 id="preface-philosopher">哲人王之道</h2>\n<p>追寻真理、创造自己、领导世界。当这三种追求在一个人的生命中融为一体，便构成了我所理解的“哲人王之道”。</p>\n<p>哲人一生追寻真理。王从领导自己开始，承担创造与改变世界的责任。</p>\n<p>这两种追求之间，存在着一种深刻的张力。</p>\n<p>求真要求我承认自己的认识始终有限，随时准备依据新的事实修正判断。领导则要求我在认识尚不完备、未来尚不确定的时候作出决断，并为这个决断给自己和他人带来的后果负责。</p>\n<p>我不能等到穷尽真理之后才开始行动。可我一旦采取行动，付出越多，影响越大，承认自己可能错了就越困难。</p>\n<p class="essay-key">一个人越有力量使自己的判断成为现实，就越有责任让现实有机会纠正自己的判断。</p>\n<p>这就是为什么，追求智慧的人需要走进现实，而拥有现实力量的人，需要终其一生追寻真理。</p>\n<p>然而，即使智慧与力量能够在一个人身上统一，还有一个更根本的问题。</p>\n<p>如果每一代人都必须等待一位贤明的领导者来决定自己的命运，人的自主又从何谈起？</p>\n<p>我若珍视自己选择人生的自由，就必须承认，另一个人的生命具有同样的尊严。他有权形成自己的认识，确立自己的志向，走向一个我未曾设想、也未必赞同的未来。</p>\n<p>当我拥有了力量，我是否愿意用这份力量，为他的自主创造提供条件？</p>\n<p>这是《三道哲学》赋予哲人王理想的更深一层含义。</p>\n<p class="essay-key">真正的哲人王，不是领导最多人的人，而是创造出最多王的人。</p>\n<p>每个人都可以成为自己生命的主人。当一个人有能力领导自己，又有智慧和意愿成就他人，他所获得的自由，便能够成为更多人获得自由的条件。</p>\n<h2 id="preface-choice">我的选择</h2>\n<p>写到这里，我也必须回答这本书向每一个人提出的问题。</p>\n<p>我选择成为谁？我愿意用这一生创造什么？</p>\n<p class="essay-key">我希望用自己的一生，创造一个哲人王。</p>\n<p>这是我为自己选择的理想人格。究竟能在多大程度上成为这样的人，要由我往后的每一次选择来回答。</p>\n<p>我希望将哲学智慧、资本力量与领导能力，贯通于自己的一生。</p>\n<p>通过哲学，追问世界的本质与生命的意义，建立自己的独立判断。通过投资，将我对世界运行规律的认识置于现实的检验之中，也将资本投向我愿意为之努力的未来。</p>\n<p>投资之所以对我具有如此重要的意义，在于它同时要求我回答两个问题。</p>\n<p class="essay-key">我相信怎样的未来最有可能到来？<br/>我愿意用自己的资本，帮助怎样的未来成为现实？</p>\n<p>前一个问题考验我的判断，后一个问题关乎我的志向。两个答案未必一致。它们发生分歧的地方，最能让我看清自己。</p>\n<p>我相信，创造财富是一种成就。而财富能够在人类文明中留下多么深远的影响，取决于它成就了怎样的人，释放了怎样的创造力，又为后来者开辟了怎样的可能。</p>\n<p>这也是我对领导的期许。我希望与志同道合的人共同建立一项事业，使今天汇聚起来的智慧、人才与资本，能够持续地支持新的创造。这项事业最深远的价值，在于后来者有能力选择自己的方向，开创超越我们想象的未来。</p>\n<p id="preface-renewal">我希望通过这本书和一生的实践，与所有追寻真理、热爱生命、渴望创造的人，共同推动人类文明的<a class="rn-renewal-link" href="/read/renaissance/">第二次文艺复兴</a>。愿更多人拥有自主选择的自由，也拥有实现选择的能力与条件，成为自己生命的创造者，也成为人类文明的共同创造者。</p>\n<h2 id="preface-invitation">写给同行者</h2>\n<p id="preface-inquiry">《三道哲学》始于我对世界的追问。写下这些思考，也意味着我愿意把自己目前的认识，连同它们的依据、推论与局限，一同交给你审视。</p>\n<p>东方哲学、西方哲学与现代科学，给了我理解世界的不同途径。沿着这些思想继续往前走，我们终究需要提出自己的问题，形成自己的论证与判断，并以一生的实践检验它们。</p>\n<p>我期待这本书在你心中唤起的，是独立追寻真理的意愿，自主创造生命的勇气，以及成就他人的愿望。</p>\n<p>每当我们对世界有了更深的认识，也就需要再次面对自己的选择。我们愿意在多大程度上依照这样的认识改变自己，又愿意为自己所向往的世界承担怎样的责任？</p>\n<p class="essay-key">让看见真理的人走出来改变世界，<br/>让改变世界的人不断追寻真理。</p>\n<p class="rn-credo" lang="en">It is time for those who see the truth to change the world, and for those who change the world to seek truth.</p>\n<p class="rn-closing-mission" lang="en"><a class="rn-renewal-link" href="/read/renaissance/">To Advance the Second Renaissance of Human Civilization.</a></p>\n'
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
