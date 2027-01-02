"""Puts JAMB's main cut-off marks on every older school guide, in place of marks nobody could check.
The 35 guides copied from the UNILAG guide (words) get JAMB's general rules too. All the others (marks) only get the lines that hold a mark.
Schools with a mark of their own are in OWN_MARK. Pages made by build_schools.py are not touched.
When JAMB announces new marks, change MARK and run: python3 tools/school_rules.py
Marks: JAMB policy meeting, 11 May 2026. Universities and nursing colleges 150, polytechnics and monotechnics 100. NCE needs 4 credits and no UTME score. ND in agriculture courses that are not technology: no UTME score."""
import glob, os, re
from school_places import PLACES
from school_types import CARD
MARK = {'uni': 150, 'poly': 100, 'nursing': 150}
# These give NCE as well as degrees
EDU = set('aceondo alvan fcekano fcezaria fcepankshin eacoed fceasaba fceobudu fcetakoka eaebonyi kscoe mocped'.split())
U, P = MARK['uni'], MARK['poly']

HIGH = r'(Highly Competitive[^<]*</h4>\s*<p><strong>[^<]*</strong> )(.*?)(</p>)'
LOW = r'(Less Competitive[^<]*</h4>\s*<p><strong>[^<]*</strong> )(.*?)(</p>)'

def words(i, a, kind):
    """Each part of the guide: (pattern, new words)"""
    edu, poly = i in EDU, 'Polytechnic' in kind; m = P if poly else U; group = 'polytechnics' if poly else 'universities'
    if edu:
        card, jamb = f'Degree: {U}. NCE: no UTME score', f"For a degree, JAMB's main cut-off mark is {U}. For NCE, you don't need a UTME score if you have at least 4 credits in the right subjects, but you must still register with JAMB."
        olevel = 'For a degree, you need 5 credits, including English and Mathematics. For NCE, you need at least 4 credits in the subjects your course asks for.'
        main = f"JAMB's main cut-off mark for a degree is {U}. You don't need a UTME score for NCE if you have at least 4 credits in the right subjects. {a} can ask for more than this for some courses."
        high, low = f'For a degree, aim for a JAMB score well above {U} and good O\'Level grades.', 'Courses with generally lower applicant ratios, providing a safer path to entry.'
        miss = "Check that you have a credit in every subject your course needs: 5 credits with English and Mathematics for a degree, or 4 for NCE."
    else:
        card, jamb = f'{m} (main JAMB mark)', f"JAMB's main cut-off mark for {group} is {m}, so you need at least {m}. Courses that many people apply for often ask for more."
        olevel = 'You need 5 credits, including English and Mathematics.'
        main = f"JAMB's main cut-off mark for {group} is {m}. {a} can ask for more than this, mostly for courses that many people apply for."
        high, low = f"Aim for a JAMB score well above {m} and good O'Level grades.", f"Courses with generally lower applicant ratios, providing a safer path to entry if you've reached {m}."
        miss = 'Check that you have a credit in English, Mathematics and every other subject your course needs.'
    return [(r'(<h3>\s*Est\. Cut-off\s*</h3>\s*<p[^>]*>)(.*?)(</p>)', card), (r'(<li><strong>JAMB Expectation:</strong> )(.*?)(</li>)', jamb),
            (r"(<strong>O'Level Results:</strong> )(.*?)(\s*<a href)", olevel), (r'(<li><strong>First Choice:</strong> )(.*?)(</li>)', f'Choosing {a} as your first choice gives you a better chance.'),
            (r'(</i> )(Departmental Cut-Off Insights|Main Cut-Off Mark)(</h2>)', 'Main Cut-Off Mark'), (r'(Main Cut-Off Mark</h2>\s*<p[^>]*>)(.*?)(</p>)', main),
            (r'(</i> Aggregate Calculation</h4>\s*<p>)(.*?)(</p>)', f"We don't have {a}'s own formula yet. You can use our general one, which counts JAMB and Post-UTME half and half."),
            (r'(</i> )(Calculate your [^<]* aggregate score|Work out a general aggregate)(</a>)', 'Work out a general aggregate'),
            (HIGH, high), (LOW, low),
            (r"(<h4>Assess Your O'Levels Early</h4>\s*<p>)(.*?)(</p>)", "Many schools look at your O'Level grades as well as your JAMB score, so good grades can help you."),
            (r"(<li[^>]*><strong>)(Combining O'Level Results:</strong>.*?|Missing a Credit:</strong>.*?)(</li>)", f'Missing a Credit:</strong> {miss}')]

# A school's own mark, the same as general_jamb in Assets/js/cutoffs-db.js
OWN_MARK = {'unilag': 200, 'ui': 200, 'oau': 200, 'uniben': 200, 'abu': 180}
GROUP = {i: g for g, ids in {
    'open': 'noun moaf ioss wmoio amoa uool aoao',
    'agric': 'gujb lafi eie nl oio',
    'nce': 'scoe-states pcoe tpoly',
    'nursing': 'nursing-colleges', 'uni': 'state-uni-extended',
    'poly': 'statepoly techcollege cotech fednorth ap yyl yabatech enug oi oeo cru pted unipoly',
    'ask': 'medical-colleges business-schools professional-institutes vocational-centers cohs colmas naemb rhi laredopoly nasfaal ncue fdtee fireacademy prisonacademy aptech nazk mma'}.items() for i in ids.split()}

def group_of(i, kind): return GROUP.get(i) or ('poly' if 'Polytechnic' in kind else 'nce' if 'Education' in kind else 'uni' if 'University' in kind else None)

# Courses to name on guides for schools that don't run university courses: (many applicants, in between, fewer, smart alternatives)
POLY = ('Computer Science, Accountancy, Electrical Engineering, Mass Communication.', 'Business Administration, Civil Engineering, Science Laboratory Technology, Public Administration.', 'Statistics, Agricultural Technology, Office Technology and Management.',
        'If your score is low for Computer Science, consider Statistics. If it is low for Accountancy, consider Business Administration. First check that the school runs the course and that your subjects fit it.')
NCE = ('English, Economics, Computer Science Education, Primary Education.', 'Mathematics, Biology, Social Studies, Business Education.', 'Agricultural Science Education, Home Economics, French, Fine and Applied Arts.',
       'If the course you want is full, ask about another teaching subject that you have credits in. First check that the school runs it.')
NO_COURSES = ('ask', 'nursing')  # we can't name courses for these, so the course part is left out

def courses(i, t):
    """Takes out the Competition box and the promise of admission, and names courses the school type really runs"""
    kind = CARD.search(t)[2].strip(); g = 'nce' if i in EDU else group_of(i, kind)
    t = re.sub(r'\s*<div class="fact-card">\s*<i[^>]*></i>\s*<h3>\s*Competition\s*</h3>\s*<p[^>]*>[^<]*</p>\s*</div>', '', t, count=1)
    t = re.sub(r'(</strong> )Solid JAMB scores and a (?:good|strong) POST-UTME performance will guarantee admission here\.', r'\1A good JAMB score and a good Post-UTME give you a better chance, but no score can promise you admission.', t)
    if g in NO_COURSES:
        t = re.sub(r'\s*<!-- PHASE 6: POPULAR COURSES -->.*?(?=\s*<!-- PHASE 7)', '\n', t, count=1, flags=re.S)
        return re.sub(r'\s*<div class="tip-card">\s*<i[^>]*></i>\s*<h4>Smart Alternatives</h4>\s*<p>[^<]*</p>\s*</div>', '', t, count=1)
    L = {'poly': POLY, 'agric': POLY, 'nce': NCE}.get(g)
    if not L: return t
    for head, new in zip(('Highly Competitive', 'Moderately Competitive', 'Less Competitive'), L):
        t, n = re.subn(r'(' + head + r'[^<]*</h4>\s*<p><strong>)([^<]*)(</strong>)', lambda m: m[1] + new + m[3], t, count=1)
        if n != 1: raise SystemExit(f'{i}: no {head}')
    t, n = re.subn(r'(<h4>Smart Alternatives</h4>\s*<p>)([^<]*)(</p>)', lambda m: m[1] + L[3] + m[3], t, count=1)
    if g != 'nce': t = t.replace('These courses attract thousands of applicants for very limited slots. You need an outstanding aggregate to qualify.', "Many people often apply for these courses, so aim for a strong JAMB score and good O'Level grades.")
    else: t = t.replace('These courses attract thousands of applicants for very limited slots. You need an outstanding aggregate to qualify.', "Many people often apply for these courses, so good O'Level grades help you.").replace('A good JAMB score and a good Post-UTME give you a better chance, but no score can promise you admission.', "Good O'Level grades give you a better chance, but nothing can promise you admission.")
    return t

def marks(i, a, kind):
    """The lines that hold a mark: (card, JAMB line, cut-off paragraph, should you apply, less competitive courses)"""
    g = group_of(i, kind)
    if not g: raise SystemExit(f'{i}: no rule for {kind}')
    many = 'colleges' in a.lower() or kind == 'Several schools'; who = 'Each school' if many else a; less = 'These courses usually have fewer applicants, so they can be easier to get.'
    if i in OWN_MARK:
        m = OWN_MARK[i]
        return (f'{m} ({a} mark)', f'{a} asks for at least {m} in JAMB before you can write its Post-UTME. Meeting {m} does not mean you have admission.',
                f'{m} only lets you write the Post-UTME. Each course then has its own cut-off mark, which is higher for courses that many people apply for. Use the list below to see past marks for your course.',
                f'If you scored {m} or more and have the right subjects and credits, you can. Check past cut-off marks for your course first, and change your course early if your score is far below them.', less)
    if g in ('uni', 'poly', 'nursing'):
        m = {'uni': U, 'poly': P, 'nursing': MARK['nursing']}[g]; group = {'uni': 'universities', 'poly': 'polytechnics', 'nursing': 'colleges of nursing'}[g]
        return (f'{m} (main JAMB mark)', f"JAMB's main cut-off mark for {group} is {m}, so you need at least {m}. {who} can ask for more.",
                f"JAMB's main cut-off mark for {group} is {m}. {who} can set a higher mark, and courses that many people apply for often need more. Check the school's own notice for the mark for your course.",
                f'If you scored {m} or more and have the right subjects and credits, you can. First check the mark the school set for your course this year.', less)
    if g == 'nce':
        return ('No UTME score for NCE', "For NCE, you don't need a UTME score if you have at least 4 credits in the right subjects, but you must still register with JAMB.",
                f"There is no JAMB cut-off mark for NCE if you have at least 4 credits in the right subjects. For a degree, JAMB's main cut-off mark is {U}.", 'If you have at least 4 credits in the subjects your course asks for, you can apply for NCE. You must still register with JAMB.', less)
    if g == 'agric':
        return (f'ND: {P}. Some agriculture courses: no UTME score', f"JAMB's main cut-off mark for ND is {P}. For ND in agriculture courses that are not technology courses, you don't need a UTME score, but you must still register with JAMB.",
                f"JAMB's main cut-off mark for ND is {P}. You don't need a UTME score for ND in agriculture courses that are not technology courses. Ask {a} which rule covers your course.",
                'If you have the right subjects and credits, you can. First ask the school if your course needs a UTME score.', less)
    if g == 'open':
        return ('Usually no UTME score', "Open universities usually admit students with their O'Level results and don't ask for a UTME score. Confirm with the school before you apply.",
                f"Open universities usually don't use a JAMB cut-off mark. Ask {a} what your course needs.", "If you have 5 credits that fit your course, you can. Open universities suit people who want to study online or while working.", less)
    return ('Ask the school', f"We don't have a confirmed JAMB mark for {'these schools' if many else a}. Ask the school if your course needs a UTME score.",
            f"We don't have a confirmed cut-off mark for {'these schools' if many else a}. Ask the school what your course needs before you pay for a form.", 'First ask the school what your course needs. Apply if you have the right subjects and credits.', less)

def fix(i, t):
    kind = CARD.search(t)[2].strip(); a = re.search(r'Before applying to (.+?), ensure you', t)[1]
    card, jamb, main, apply, less = marks(i, a, kind)
    for pat, new in [(r'(<h3>\s*Est\. Cut-off\s*</h3>\s*<p[^>]*>)(.*?)(</p>)', card), (r'(<li><strong>JAMB Expectation:</strong> )(.*?)(</li>)', jamb),
                     (r'(</i> )(Departmental Cut-Off Insights|Main Cut-Off Mark)(</h2>)', 'Main Cut-Off Mark'), (r'(Main Cut-Off Mark</h2>\s*<p[^>]*>)(.*?)(</p>)', main),
                     (r'(<h4>Should You Apply\?</h4>\s*<p>)(.*?)(</p>)', apply), (LOW, less)]:
        t, n = re.subn(pat, lambda m: m[1] + new + m[3], t, count=1, flags=re.S)
        if n != 1 and not (i in ('ui', 'unilag') and 'Should You' in pat) and not (pat == LOW and group_of(i, kind) in NO_COURSES): raise SystemExit(f'{i}: nothing matched {pat[:60]}')
    t = re.sub(r'(<strong>Medicine, Pharmacy, Law[^<]*</strong> )([^<]*(?:75%|280)[^<]*)(</p>)', r"\1Many people apply for these courses and places are few. You need a strong aggregate and good O'Level grades.\3", t)
    return re.sub(r'\s*<div class="cutoff-table">.*?(?=\s*<div style="margin-top: 20px; text-align: center;">)', '', t, count=1, flags=re.S)

if __name__ == '__main__':
    for i in PLACES:
        f = f'admission/schools/{i}.html'; t = open(f, encoding='utf-8', newline='').read(); kind = CARD.search(t)[2].strip()
        a = re.search(r'Before applying to ([^,<]+), ensure', t)[1]
        for pat, new in words(i, a, kind):
            t, n = re.subn(pat, lambda m: m[1] + new + m[3], t, count=1, flags=re.S)
            if n != 1: raise SystemExit(f'{i}: nothing matched {pat[:60]}')
        t = re.sub(r'\s*<div class="cutoff-table">.*?(?=\s*<div style="margin-top: 20px; text-align: center;">)', '', t, count=1, flags=re.S)
        t = re.sub(r'href="/admission/aggregate-calculator/?(?:\?school=general)?"( style="display: inline-block; margin-top: 12px)', r'href="/admission/aggregate-calculator/?school=general"\1', t, count=1)
        t = courses(i, t)
        open(f, 'w', encoding='utf-8', newline='').write(t)
    done = 0
    for f in sorted(glob.glob('admission/schools/*.html')):
        i = os.path.basename(f)[:-5]; t = open(f, encoding='utf-8', newline='').read()
        if i in PLACES or 'JAMB Expectation:' not in t: continue
        t = courses(i, fix(i, t))  # work it out first, so a mistake can never empty the page
        open(f, 'w', encoding='utf-8', newline='').write(t); done += 1
    print(len(PLACES), 'guides with the full rules,', done, 'with the right marks')
