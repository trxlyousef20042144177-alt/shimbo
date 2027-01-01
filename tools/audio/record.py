"""Build audio/index.json and record the clips that are missing."""
import json,re,os,subprocess,sys,unicodedata
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))+'/'
PHR=os.environ.get('PHRASES','/tmp/phrases.json');TR=os.environ.get('TRANSLATIONS','/tmp/translations.tsv');MODEL=os.environ.get('KOKORO','/tmp/tts')
def norm(s):
    s=re.sub(r'\bIT\b','I T',s); s=unicodedata.normalize('NFD',s); s=re.sub('[\u0300-\u036f]','',s).lower()
    s=re.sub("[’‘`´]","'",s); s=re.sub(r"[^a-z0-9+#%&']+",' ',s)
    return re.sub(r"(^|\s)'+|'+(?=\s|$)",r'\1',s).strip()
def fid(s):
    def h(x):
        for c in s: x^=ord(c); x=(x*16777619)&0xffffffff
        o='';
        while x: o='0123456789abcdefghijklmnopqrstuvwxyz'[x%36]+o; x//=36
        return o.rjust(7,'0')
    return h(2166136261)+h(84696351)[:4]
d=json.load(open(PHR))
JUNK=set('''dc zhofrph lz p qm4 e8vd x9#kq2 fdw tca iamanindian mec attackingtonight oculorhinolaryngology ovnlqbpvt hznzeuz dnuora-parw catcatcat howareyou ncbtzqarx qkjeu wecruo erdsoeerntne aivdac evlne acdtk eseaq rofoj deecu wiree tvurlf f4dcc3b th tion decrption non sym asym sqrt5 rwx aa mian cpp com js exe io xy ab cd bc cb de xyz abc bc2 dy dx dt ax+b x+yz fff ffff ff xa x200 x0a0b0c0d u+06ff s lt gt ex zebras\''''.split())
J={norm(x) for x in JUNK}|{norm(x) for x in ['th century','Data Security is the set of processes, policies, and','Break the line and','s complement','bits after the point of 1','bit word','bit unsigned','dnuora-parw','∈ ∉ ⊂ ∪ ∩','dy/dx','dy/dt','h 10 min','h 30 min','if mark','min ÷ 60, rest','Program is','ovnlqbpvt hznzeuz','General 2']}
def junk(k): return k in J or any(w in J and w not in('s','de','com','non','th','xa') for w in k.split()) or len(k)<2 or not re.search('[a-z]{2}',k.replace('i t','it'))
old=json.load(open(R+'audio/index.json')) if os.path.exists(R+'audio/index.json') else {}
new={}
if os.path.exists(TR):
    for l in open(TR,encoding='utf-8'):
        if '\t' in l: a,b=l.rstrip('\n').split('\t',1); new[norm(a)]=b
keys=[k for k in d if not junk(k)]
idx={k:new.get(k) or old.get(k,'') for k in keys}
if 'missing' in sys.argv: [print(d[k][0]) for k in keys if not idx[k] and d[k][1]!='word' and k not in old]; sys.exit()
assert len({fid(k) for k in keys})==len(keys)
json.dump(idx,open(R+'audio/index.json','w'),ensure_ascii=False,separators=(',',':'))

# how to read things that are not plain English
SAYAS={'or':'or','cin':'see in','cout':'see out','endl':'end L','std':'standard','sqrt':'square root','abs':'abs','fabs':'F abs','ceil':'seal','nan':'nan','cmath':'see math','iostream':'I O stream','getline':'get line','boolalpha':'bool alpha','namespace':'name space','sizeof':'size of','static_cast':'static cast','totalmarks':'total marks','firstname':'first name','camelcase':'camel case','firstplace':'first place','myname':'my name','maxmark':'max mark','numberofstudents':'number of students','onetwo':'one two','skipcond':'skip cond','subt':'subt','inreg':'in reg','outreg':'out reg','marie':'Marie','kib':'kibibyte','mib':'mebibyte','gib':'gibibyte','tib':'tebibyte','kb':'kilobyte','mb':'megabyte','gb':'gigabyte','tb':'terabyte','ram':'ram','led':'L E D','vcc':'V C C','iot':'I O T','ddos':'dee doss','rfid':'R F I D','iban':'eye ban','lan':'lan','ascii':'askey','jpeg':'jay peg','png':'P N G','nmap':'N map','pii':'P I I','xor':'ex or','xnor':'ex nor','nand':'nand','nor':'nor','eniac':'eeniack','gdpr':'G D P R','dikw':'D I K W','sha':'shah','vigenere':'veezh uh nair','int':'int','char':'char','bool':'bool','const':'const','temp':'temp','pow':'pow','mod':'mod','bcd':'B C D','lsb':'L S B','msb':'M S B','pi':'pie','vs':'versus','avg':'average','ids':'I D S','ips':'I P S','ipo':'I P O','ipos':'I P Os','mar':'M A R','mbr':'M B R','rip':'R I P','rax':'R A X','core':'core','hex':'hex','dne':'D N E','aes':'A E S','des':'D E S','pos':'P O S','sop':'S O P','ir':'I R','ac':'A C','ex1':'example one','ex2':'example two','wi-fi':'why fye','el-gamal':'el gahmahl','al-khwarizmi':'al quariz mee','algoritmi':'al go rit mee','mojibake':'mo jee bah keh','vlsi':'V L S I','arm':'arm','pc':'P C','id':'I D','utf-8':'U T F eight','x86-64':'x eighty six, sixty four','sha-256':'shah two fifty six','sha-1':'shah one','md5':'M D five','ieee':'I triple E','c++':'see plus plus','demorgan\'s':'De Morgan\'s','demorgan':'De Morgan','karnaugh':'car naw','int x':'int x'}
UP=set('CIA EMR LMS IP DNA DLM MFA IT RSA DSA ECC ATM OTP SK CPU ALU CU SSD HDD PSU GPU USB HDMI ISA RTN RTL AMD DIKW'.split())
def speak(s,single):
    s=s.replace('O(N²)','O of N squared').replace('O(N2)','O of N squared').replace('²',' squared').replace('vs.','vs').replace('2ⁿ − 1','two to the n, minus one').replace('2ⁿ','two to the n').replace('uⁿ','u to the n').replace('H(m) = c','H of m equals c').replace('f(x)','f of x')
    s=s.replace('ℕ','').replace('ℤ','').replace('ℚ','').replace('ℝ','').replace('↔',' to ').replace('0/0','zero over zero').replace('I/O','I O').replace('/ and %','slash and percent').replace(' / ',' and ').replace('IDS/IPS','I D S, I P S').replace('ON/OFF','on, off').replace('Input/Output','Input, Output')
    s=s.replace('0110','zero one one zero').replace('.5','point five').replace('÷',' divided by ').replace('×',' times ').replace('1s','ones').replace('UTF-8','utf-8').replace('EX-','example ').replace('754','seven fifty four').replace('1’s','ones').replace('2’s','twos').replace('255 + 1 = 0','255 plus 1 equals 0').replace('+ Jump =','plus Jump equals').replace('<','').replace('>','').replace('·',',').replace('…','').replace('–',', ').replace('&',' and ').replace('either 1, 2, 4, 8 or 16','either one, two, four, eight or sixteen')
    s=s.replace('KB versus KiB','kilobyte versus kibibyte')
    def w(m):
        x=m[0]; l=norm(x)
        if x in UP: return ' '.join(x).replace('A','§')
        if l in ('des','pos','mar','rip','ir','ac','arm','core','led') and not x.isupper() : return x
        if l in SAYAS: return re.sub(r'\bA\b','§',SAYAS[l])
        if '-' in x and any(p.lower() in SAYAS or p in UP for p in x.split('-')): return ' '.join(w(re.match('.*',p)) for p in x.split('-'))
        if x.isupper() and len(x)>2: return x.capitalize()
        return x
    s=re.sub(r"static_cast|[A-Za-zÀ-ɏ][\w’'À-ɏ]*(?:\+\+|(?:-[\w’'À-ɏ]+)*)",w,s)
    s=s.replace('"','').strip()
    return s if s[-1:] in '.?!' else s+'.'
_T=None
def phon(k):
    global _T
    if _T is None:
        from kokoro_onnx.tokenizer import Tokenizer
        _T=Tokenizer()
    s=speak(d[k][0],0)
    p=' '.join(x for part in re.split('(§)',s) for x in [('ˈeɪ' if part=='§' else _T.phonemize(part,'en-us').strip() if re.search(r'\w',part) else part.strip())] if x)
    p=re.sub(r' ([.,;:)!?])',r'\1',p)
    p=p.replace('ɛndˈɪən','ˈɛndiən').replace('kˈoʊdəmˌeɪn','kˌoʊdoʊmˈeɪn').replace('vˈiːʒ ˈʌ nˈɛɹ','vˈiːʒənˌɛɹ').replace('ˈiːnɪˌæk','ˈɛniˌæk').replace('jˈuːsᵻz','jˈuːzᵻz')
    if re.match('use ',k) or k in('use','why use const'): p=p.replace('jˈuːs','jˈuːz')
    if re.search(r'(then|be) read',k): p=p.replace('ɹˈiːd','ɹˈɛd')
    return p
if 'ph' in sys.argv:
    for k in keys:
        if re.search(sys.argv[2],k): print(d[k][0][:150],'=>',phon(k))
    sys.exit()
if 'say' in sys.argv: [print(d[k][0],'=>',speak(d[k][0],0)) for k in keys if speak(d[k][0],0)[:-1]!=d[k][0].rstrip('.?')]; sys.exit()
import numpy as np
from multiprocessing import Pool
def init():
    global K
    import onnxruntime as ort
    from kokoro_onnx import Kokoro
    o=ort.SessionOptions(); o.intra_op_num_threads=1
    K=Kokoro.from_session(ort.InferenceSession(MODEL+'/kokoro-v1.0.onnx',o,providers=['CPUExecutionProvider']),MODEL+'/voices-v1.0.bin')
# Very short clips come out with a stray sound at the start, so short phrases are
# read after a lead-in sentence and the lead-in is cut off at its pause.
LEAD='ðə nˈɛkst wˈɜːd ɪz... '
def cut(a,sr):
    h=int(sr*.01); e=np.array([np.abs(a[i:i+h]).max() for i in range(0,len(a)-h,h)]); q=e<.024*np.abs(a).max(); i=50
    while i<len(q):
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>=14 and j<len(q)-8: return a[(j-4)*h:]
        i=max(j,i+1)
def one(k):
    import lameenc
    f=R+'audio/'+fid(k)+'.mp3'
    if os.path.exists(f): return 0
    a=None
    if len(k)<=22:
        a,sr=K.create(LEAD+phon(k),is_phonemes=True,voice='af_heart',speed=.9,lang='en-us'); a=cut(a,sr)
        if a is None: print('no pause found:',k,flush=True)
    if a is None: a,sr=K.create(phon(k),is_phonemes=True,voice='af_heart',speed=.92 if len(k)>12 else .85,lang='en-us')
    a=a/max(1e-3,np.abs(a).max())*.89
    a=np.concatenate([np.zeros(int(sr*.06)),a,np.zeros(int(sr*.18))])
    e=lameenc.Encoder(); e.set_bit_rate(40); e.set_in_sample_rate(sr); e.set_channels(1); e.set_quality(2)
    b=e.encode((a*32767).astype('<i2').tobytes())+e.flush(); open(f+'.t','wb').write(b); os.rename(f+'.t',f); return len(b)
if __name__=='__main__':
    todo=[k for k in keys if not os.path.exists(R+'audio/'+fid(k)+'.mp3')]; print('to record',len(todo),flush=True)
    with Pool(4,init) as p:
        for n,_ in enumerate(p.imap_unordered(one,todo,8)):
            if n%200==0: print(n,flush=True)
    print('done',sum(os.path.getsize(R+'audio/'+fid(k)+'.mp3') for k in keys)/1e6,'MB')
