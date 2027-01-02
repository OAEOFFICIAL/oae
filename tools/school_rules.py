"""The 35 guides copied from the UNILAG guide still had UNILAG's rules. This puts JAMB's main cut-off marks and general rules on them.
When JAMB announces new marks, change MARK and run: python3 tools/school_rules.py
Marks: JAMB policy meeting, 11 May 2026. Universities 150, polytechnics 100. NCE needs 4 credits and no UTME score."""
import re
from school_places import PLACES
from school_types import CARD
MARK = {'uni': 150, 'poly': 100}
# These give NCE as well as degrees
EDU = set('aceondo alvan fcekano fcezaria fcepankshin eacoed fceasaba fceobudu fcetakoka eaebonyi kscoe mocped'.split())
U, P = MARK['uni'], MARK['poly']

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
            (r'(<strong>Medicine, Pharmacy, Law[^<]*</strong> )(.*?)(</p>)', high), (r'(<strong>Education Courses, Adult[^<]*</strong> )(.*?)(</p>)', low),
            (r"(<h4>Assess Your O'Levels Early</h4>\s*<p>)(.*?)(</p>)", "Many schools look at your O'Level grades as well as your JAMB score, so good grades can help you."),
            (r"(<li[^>]*><strong>)(Combining O'Level Results:</strong>.*?|Missing a Credit:</strong>.*?)(</li>)", f'Missing a Credit:</strong> {miss}')]

if __name__ == '__main__':
    for i in PLACES:
        f = f'admission/schools/{i}.html'; t = open(f, encoding='utf-8', newline='').read(); kind = CARD.search(t)[2].strip()
        a = re.search(r'Before applying to ([^,<]+), ensure', t)[1]
        for pat, new in words(i, a, kind):
            t, n = re.subn(pat, lambda m: m[1] + new + m[3], t, count=1, flags=re.S)
            if n != 1: raise SystemExit(f'{i}: nothing matched {pat[:60]}')
        t = re.sub(r'\s*<div class="cutoff-table">.*?(?=\s*<div style="margin-top: 20px; text-align: center;">)', '', t, count=1, flags=re.S)
        t = re.sub(r'href="/admission/aggregate-calculator/?(?:\?school=general)?"( style="display: inline-block; margin-top: 12px)', r'href="/admission/aggregate-calculator/?school=general"\1', t, count=1)
        open(f, 'w', encoding='utf-8', newline='').write(t)
    print(len(PLACES), 'guides')
