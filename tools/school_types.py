"""Writes the right school type on every school guide. Run: python3 tools/school_types.py
The type comes from the group a school is in on admission/schools/index.html. TYPES below comes first:
it holds schools that are in two groups, in the wrong group, or not on that page."""
import glob, html, os, re, collections
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FU, SU, PU, FP, SP, PP = 'Federal University', 'State University', 'Private University', 'Federal Polytechnic', 'State Polytechnic', 'Private Polytechnic'
FC, SC, FI, MANY, ASK = 'Federal College', 'State College', 'Federal Institution', 'Several schools', 'Not confirmed yet'
GROUPS = {'Federal Universities': FU, 'Additional Newly Established Federal Universities': FU, 'State Universities': SU, 'Newly Established / Recently Licensed State Universities': SU, 'More State Universities': SU,
          'Private Universities': PU, 'Newly Licensed Private Universities': PU, 'Federal Polytechnics': FP, 'More Federal Polytechnics': FP, 'State Polytechnics': SP, 'Private Polytechnics': PP}
TYPES = {i: t for t, ids in {
    # Became federal: Tai Solarin in 2025, the colleges of education in the years before. AFIT and the two agriculture universities are federal universities.
    FU: 'tasued afkk unaab unam nda npl aceondo alvan fcekano fcezaria fcepankshin',
    SU: 'dou eacoed uaes lasued lasustech',
    PU: 'mio pesk ajayi alhikmah babcock bells bingham bowen covenant iuo jabuo madonna nile run',
    FP: 'aae fio auchipoly bidapoly fedpolybauchi fedpolyede fedpolyidoani fedpolyilaro fedpolymubi nekedepoly offapoly okopoly kadpoly kadunapoly',
    SP: 'aa gb gs io ti ibadanpoly rugipo abupoly adamapoly akpoly bauchipoly benupoly delpoly edopoly ekpoly enugupoly gomepoly imopoly kanopoly kwarapoly lasupoly nigerpoly ogunpoly osunpoly plaspoly rivpoly sokpoly tarpoly yobepoly',
    PP: 'bi ca lci pe re so aw de mde twa',
    FC: 'yyl yabatech fdtee naemb nazk', SC: 'ap eie gujb lafi nl oeo oio',
    'Federal Institute': 'ncue pted', 'State Institute': 'oi cru enug', 'Private Institute': 'rhi',
    'Federal College of Education': 'fceasaba fceobudu fcetakoka', 'State College of Education': 'eaebonyi kscoe mocped',
    FI: 'nasfaal mma fireacademy prisonacademy',
    SU + ' ': 'ansu baysu benue gomsu jigsu kansu kassu katsu ksu nassarau ngersu ogustate onsu rivsu soksu tarsu yobsu',
    MANY: 'business-schools cohs colmas cotech fednorth medical-colleges nursing-colleges pcoe professional-institutes scoe-states state-uni-extended statepoly techcollege tpoly vocational-centers',
    ASK: 'aptech laredopoly unipoly'}.items() for i in ids.split()}
TYPES = {i: t.strip() for i, t in TYPES.items()}

def listed():
    page = open('admission/schools/index.html', encoding='utf-8').read(); out = {}
    for sec in re.split(r'(?=<div class="school-category-section")', page)[1:]:
        m = re.search(r'<h([2-4])[^>]*>(.*?)</h\1>', sec, re.S); group = html.unescape(re.sub('<[^>]+>', '', m[2])).strip() if m else ''
        for i in re.findall(r'href="/admission/schools/([\w-]+)\.html"', sec):
            if group in GROUPS: out.setdefault(i, set()).add(GROUPS[group])
    return out
def an(t): return 'As a ' + t
CARD = re.compile(r'(<h3>\s*School Type\s*</h3>\s*<p[^>]*>)(.*?)(</p>)', re.S)
TAG = re.compile(r'(class="school-tags".*?<span[^>]*>(?:\s*<i[^>]*></i>)?\s*)([^<]*?)(\s*</span>)', re.S)
def catchment(t):
    if t.startswith('Private'): return f'{an(t)}, they usually do not use the Catchment Area policy. That policy is for federal and state schools.'
    if t in (MANY, ASK): return 'Federal and state schools often use the Catchment Area policy. Candidates from specific catchment states may have a slightly lower cut-off threshold.'
    return f'{an(t)}, they often use the Catchment Area policy. Candidates from specific catchment states may have a slightly lower cut-off threshold.'
if __name__ == '__main__':
    L = listed(); n = collections.Counter(); unsure = []; changed = 0
    for f in sorted(glob.glob('admission/schools/*.html')):
        i = os.path.basename(f)[:-5]
        t = old = open(f, encoding='utf-8', newline='').read()
        if i == 'index' or not CARD.search(t): continue
        kind = TYPES.get(i) or (next(iter(L[i])) if len(L.get(i, ())) == 1 else None)
        if not kind: unsure.append((i, L.get(i))); continue
        n[kind] += 1; t = CARD.sub(lambda m: m[1] + kind + m[3], t, count=1)
        # The small label at the top is only changed where it is vague or wrong
        t = TAG.sub(lambda m: m[1] + kind + m[3] if m[2].strip() == 'Institution' or (m[2].strip() == 'University' and 'University' not in kind) or (m[2].strip().endswith(' University') and m[2].strip() != kind) else m[0], t, count=1)
        t = re.sub(r'As an? [^<]{5,60}, they (?:often|usually do not) use the Catchment Area policy\.[^<]*', lambda m: catchment(kind), t)
        if kind.startswith('Private'): t = re.sub(r'[A-Z]+ utilizes catchment\.[^<]*', lambda m: catchment(kind), t)
        if t != old: open(f, 'w', encoding='utf-8', newline='').write(t); changed += 1
    print(changed, 'guides changed.', dict(n)); print('Type needed for:', unsure) if unsure else None
