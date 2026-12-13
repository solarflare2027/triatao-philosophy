"""Update the preface body and contents in the current edition. Keep surrounding pages intact."""
from pathlib import Path
import fcntl,hashlib,json,os,re,shutil,subprocess,tempfile,time
from html.parser import HTMLParser
entry='read/essay/index.html'
essay='<h2 id="preface-beginning">我们为什么需要一套新的哲学？</h2>\n<p>我们每个人，都生活在前人对一些哲学问题的回答里。</p>\n<p>人性究竟如何？一个人有没有能力决定自己的命运？知识、财富与权力，最终应当服务于什么？</p>\n<p>教育家对人性的理解，体现在他创办的学校里。企业家对人的信任有多深，体现在他愿意把多大的决定权交给别人。</p>\n<p>一个孩子也许从未读过一部哲学著作。可当他第一次在课堂上对老师的结论提出质疑时，他就已经在亲身体验，这所学校究竟相信什么。</p>\n<p>假如一所学校认定孩子缺乏独立判断的能力，事事替他们作主，多年以后，面对一群习惯等待答案的学生，教育者很可能更加确信自己当初的判断。我们有时就这样，把亲手造就的结果，当成了人性本来的面目。</p>\n<p>一种观念，经过人的选择和行动，成为一所学校、一家企业乃至一个社会的制度。它塑造了人的生活，又从它所塑造的生活中，找到了支持自己的证据。</p>\n<p>今天，科学、技术与资本赋予了人类前所未有的创造能力。越是如此，我越关心两个问题。</p>\n<p class="essay-key">我们对世界的认识，能否配得上我们改变世界的力量？<br/>我们所创造的世界，又将造就怎样的人？</p>\n<p>我希望建立一套贯通世界、生命与领导的哲学。从世界的本源出发，探索人何以能够认识世界、创造自己，进而追问，当人有了改变世界的力量，应当用它来成就什么？</p>\n<p>这便是我写《三道哲学》的初衷。</p>\n<h2 id="preface-life">从世界的本源，到生命的意义</h2>\n<p>我最初想弄明白的，是一个再朴素不过的问题。</p>\n<p class="essay-key">这个世界究竟是如何运作的？</p>\n<p>从现象追到规律，从规律追到使规律得以成立的条件，我的追问渐渐走向了存在本身。万物从何而来？世界为什么始终处在生成与变化之中？在这样一个宇宙里，为什么会出现能够觉察自身、追问自身意义的生命？</p>\n<p>追问至此，我发现自己也在问题之中。</p>\n<p>那个试图认识宇宙的“我”，本身就是宇宙的一部分。于是，仰望星空这件再平常不过的事，有了另一层意味。透过一个人的眼睛，宇宙也在回望自身。</p>\n<p>我由此生出一个更深的疑问。人通过生命的种种经历认识自己，万物共同的源头，是否也在通过万物认识和体验它自己？</p>\n<p>《三道哲学》把万物的源头称为“道”。在我的理解中，道具有觉知与创造性。可道既然本自具足，为什么还要创造？</p>\n<p>我逐渐意识到，知道自己拥有怎样的可能，和亲身体验它，有着很深的分别。</p>\n<p>一个人可以确信自己深爱着孩子。可当孩子长大，选择了一条与他期望截然不同的道路，他才发现，自己曾多么希望孩子替他实现未竟的理想。也正是在这一刻，他有机会亲身体验，心中依然充满担忧，却愿意尊重另一个生命的自由，需要怎样的爱。</p>\n<p>从这里，我开始理解一种源于丰盈的创造。生命愿意将自身具备的可能表达出来，在真实的关系中体验它，也在体验中获得对自身更深的认识。</p>\n<p>我在《天道》中尝试论证的，正是这样一种对存在的理解。万物的生成与变化，是源头在万物之中持续地表达、创造并体验自己。</p>\n<p>回到我们各自的一生，我愿用三句话表达我对生命意义的理解。</p>\n<p class="essay-key">通过体验，认识自己。<br/>通过选择，创造自己。<br/>通过创造，体验自己。</p>\n<p>我们通常回顾过去，寻找“我是谁”的答案。可当我看清过去的经历如何塑造了今天的我，眼前便出现了一个过去无法替我回答的问题。</p>\n<p>从这一刻起，我选择成为谁？</p>\n<p>在“我已经成为谁”与“我选择成为谁”之间，我看见了人的自由。</p>\n<p>当我依照这一选择去爱一个人，去开创一项事业，去承担此前从未承担过的责任，我才开始体验，成为这样一个人究竟意味着什么。由此获得的认识，又会改变我下一次的选择。</p>\n<h2 id="preface-three">一条贯通世界、生命与事业的道路</h2>\n<p>沿着这番追问，三道逐渐在我心中清晰起来。</p>\n<h3 id="preface-tian">天道 · 认识世界</h3>\n<p class="rn-way-name" lang="en">THE WAY OF THE UNIVERSE</p>\n<p>天道探索世界的本质、根本规律及其运行机制。沿着本源、创造与变化，我们追问万物何以可能，一种可能如何成为现实，已经形成的现实又如何发生改变。</p>\n<p>我希望由此建立起独立的世界观。古今中外的思想传统与现代科学，都为我们提供了理解世界的途径。可一项认识，无论出自谁，都值得追问。它依据什么而成立？能解释哪些现象？在什么条件下，我们需要修正它？</p>\n<p>一个人对规律理解得越深，越能分辨，眼前哪些限制必须尊重，哪些条件可以亲手改变。</p>\n<h3 id="preface-ren">人道 · 创造自己</h3>\n<p class="rn-way-name" lang="en">THE WAY OF BECOMING</p>\n<p>然而，即使看清了外部世界，我们也未必能做自己生命的主人。</p>\n<p>一个人可以极有远见、极有能力，用几十年的努力实现一个目标，却从未认真追问，自己为什么如此渴望它。直到真正拥有了这一切，他才发现，自己用一生追逐的，或许只是某个人的一句肯定。</p>\n<p>人道由此向内追问，那个在我心中说“我想要”的，究竟是谁？我们学习觉察自己的信念、情绪与习惯，接纳此刻真实的自己，从熟悉的反应里醒来，重新选择把有限的一生交给什么。</p>\n<h3 id="preface-wang">王道 · 改变世界</h3>\n<p class="rn-way-name" lang="en">THE WAY OF LEADERSHIP</p>\n<p>我想创造自己的人生。和我一起生活、一起做事的每一个人，也都如此。</p>\n<p>我们可能彼此需要，却有不同的志向。我们愿意共同做成一件事，却对应该走哪条路有不同的判断。怎样才能使一群各有意志、各有所长的人，在共同创造中成就彼此？</p>\n<p>王道从领导自己开始，进而研究如何洞察形势、选择方向、汇聚人才、运用资源，建立能够持续成长的组织。它最终要回答的是，当我有能力改变他人的处境时，我将怎样运用这份力量？</p>\n<p class="essay-key">天道让我看见世界如何运行。<br/>人道让我选择成为怎样的人。<br/>王道让我为自己参与创造的世界承担责任。</p>\n<h2 id="preface-philosopher">哲人王之道</h2>\n<p>古希腊哲学家柏拉图曾提出哲人王的理想，期望对智慧与善的追求，能够引领城邦的治理。</p>\n<p>这一理想最打动我的地方，是它把两种时常分离的人生追求，放在了同一个人身上。</p>\n<p>一个人可以用一生追寻真理。可当他看清一种不合理的秩序如何形成，也看到了改变它的可能，他愿意走进现实，承担改变它的代价吗？</p>\n<p>另一个人有勇气开创事业，有能力调动巨大的资源。可当新的事实开始动摇他赖以成功的信念，当追问下去可能使他失去已经拥有的财富与地位，他还愿意知道真相吗？</p>\n<p>求真需要我们随时准备修正自己的认识。领导却常常要求我们在认识尚不完备时作出决断，让许多人将自己的时间、才华与希望，投入一个尚无把握的未来。</p>\n<p>我所理解的哲人王之道，就在这两种要求相遇的地方。</p>\n<p>作决定时，我要尽我所能看清事实，作出选择，承担后果。作出决定以后，我尤其需要保护那些有可能证明我错了的人。因为我越有力量让一个决定得到贯彻，就越有力量让反对它的声音消失。</p>\n<p>然而，让一个有智慧的人掌握力量，仍然留下了一个问题。假如每一代人都必须等待一位贤明的领导者来决定自己的命运，人的自主又从何谈起？</p>\n<p>如果我珍视自己选择人生的自由，我就必须承认，另一个人的生命也有同样的尊严。他有权形成自己的判断，选择自己的道路，甚至走向一个我从未设想、也未必赞同的未来。</p>\n<p>当我有了力量，我是否愿意为他创造这样的条件？</p>\n<p class="essay-key">真正的哲人王，不是领导最多人的人，而是创造出最多王的人。</p>\n<p>这里的“王”，首先是自己生命的主人。他能够独立思考，自主选择，为自己的创造承担责任。等到他也拥有了力量，他依然愿意成就更多这样的人。</p>\n<h2 id="preface-choice">我的选择</h2>\n<p>那么，我自己呢？在这一生中，我最想创造什么？</p>\n<p class="essay-key">我希望用这一生，创造一个哲人王。</p>\n<p>这是我为自己选择的理想人格。究竟能在多大程度上成为这样的人，要由我往后的每一次选择来回答。</p>\n<p>我很敬仰文艺复兴时期的洛伦佐·德·美第奇。他对诗人、学者与艺术家的支持，使我常常思考，一个人所创造的财富，在他离开这个世界很久以后，还能以怎样的形式存在？</p>\n<p>它可以成为一位学者得以潜心思考的十年，可以成为一位年轻艺术家自由探索的机会，也可以成为一项在当时几乎无人理解的事业最初的资本。</p>\n<p>而他们最终创造出来的思想、作品与事业，很可能远远超出当初提供支持的人所能想象的范围。</p>\n<p class="rn-credo-cn">创造财富是一种成就，而运用财富成就人才、推动文明进步，才是一种历史遗产。</p>\n<p>这使我逐渐看清，哲学、投资与领导，如何在我的一生中汇合。</p>\n<p>哲学使我追问世界运行的根本规律，思考生命的意义与创造的方向。</p>\n<p>对我而言，投资是检验这些认识最重要的方式。面对一项事业，我要回答两个问题。</p>\n<p class="essay-key">我相信怎样的未来最有可能到来？<br/>我愿意用自己的资本，帮助怎样的未来成为现实？</p>\n<p>前一个问题考验我的判断，后一个问题关乎我的志向。两个答案未必一致。它们发生分歧的地方，最能让我看清自己。</p>\n<p>而在与伙伴共同开创的事业里，我希望我们珍视的自由、信任与责任，能体现在谁有权作出决定，谁能分享创造的成果，以及当一个人提出不同意见时，他将受到怎样的对待。</p>\n<p>世界会用这些选择的后果，反过来检验我的哲学。</p>\n<p id="preface-renewal">我希望通过这本书与我的事业，和志同道合的人一起推动人类文明的<a class="rn-renewal-link" href="/read/renaissance/">第二次文艺复兴</a>。愿更多人都有选择人生方向的自由，也有实现自己选择的条件，成为自己生命的创造者，也成为人类文明的共同创造者。</p>\n<h2 id="preface-invitation">写给同行者</h2>\n<p id="preface-inquiry">写到这里，我又想起了开头那个在课堂上提出质疑的孩子。</p>\n<p>我想象着有一天，他也读到了这本书。他沿着我曾经追问的问题走得更远，发现了我论证中的错误，给出了一个更接近真实的答案。</p>\n<p>我希望那时我还在，能坐在教室的最后一排，听他把道理讲完，第一个为他鼓掌。</p>\n<p>我愿与这样的读者结伴同行。走出教室以后，我还想邀请你和我一起回答一个问题。</p>\n<p>既然我们已经看得更清楚了，接下来，我们愿意为这个世界做些什么？</p>\n<p class="essay-key">让看见真理的人走出来改变世界，<br/>让改变世界的人不断追寻真理。</p>\n<p class="rn-credo" lang="en">It is time for those who see the truth to change the world, and for those who change the world to seek truth.</p>\n<p class="rn-closing-mission" lang="en"><a class="rn-renewal-link" href="/read/renaissance/">To Advance the Second Renaissance of Human Civilization.</a></p>\n'
previous='71f70836b33e51eb2bcab728ae4f96d60077baf0ce28e922e0a8b6271f2156f3'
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
