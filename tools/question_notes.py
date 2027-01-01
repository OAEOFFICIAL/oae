"""Which finished note teaches each question, so that a student is sent to the exact page.

A question gets a note in this order:
1. IDS: matched by hand, by reading the question.
2. The Topic in the Sheet, when it is the title of a finished note. So a new question only needs the right Topic.
3. PARTS and TOPICS: kinds of question that one note covers fully.
With none of these it gets no note. A wrong note is worse than no note.
"""
import glob, html, re

def _ids(prefix, groups): return {prefix + i: slug for slug, ids in groups.items() for i in ids.split()}

IDS = {
 'mathematics': _ids('MATH-JAMB-', {
  'number-bases': '017 052 060 083 131 194 302 337',
  'fractions-and-percentages': '002 024 025 051 053 055 082 084 085 101 135 136 138 139 158 198 199 204 206 207 209 210 242 244 245 246 303 305 338 352 362 386',
  'indices-logarithms-and-surds': '009 018 027 034 038 039 050 061 086 173 176 212 307 341 342 353',
  'sets': '343',
  'factors-multiples-and-primes': '133 134 195 202 241',
  'polynomials': '004 005 010 012 015 020 028 049 063 064 067 069 072 078 079 087 089 090 091 092 093 107 109 140 149 150 170 171 172 175 178 217 218 220 223 224 250 314 315 316 318 319 321 345 347 349 350 367 368',
  'inequalities': '073 148 222 396',
  'variation': '006 019 062 108 145 216 391',
  'progression': '042 225 226 322 323 365 366',
  'mensuration': '047 070 099 125 127 184 188 232 233 325 332 369 370 375',
  'angles-polygons-and-circles': '003 013 029 097 179 227 324 327 371 372 373',
  'trigonometry': '030 046 071 076 080 095 100 180 181 229 231 328 329 330 331 374',
  'coordinate-geometry': '045 059 320', 'loci': '234 377', 'differentiation': '043', 'integration': '044',
  'charts-and-tables': '011 021 035 057 130 189 378',
  'mean-median-and-mode': '001 014 022 031 048 056 081 096 132 190 193 200 208 237 238 379 380',
  'probability': '023 041 058 077 098 124 128 191 192 239 336 381'}),
 'english': {**_ids('ENG-JAMB-', {
  'concord': '051 189 244 252 273 360',
  'tenses': '050 062 088 090 094 128 180 219 220 221 222 228 251 253 256 271 276 350 362 373',
  'conditionals': '067 087 092 129 181 182 226 247 249 272 325 326 339 361',
  'verbs-and-voice': '048 074 124 187 218 245 248 254 324 327 353 354 367',
  'prepositions': '060 063 069 070 071 072 080 081 083 085 125 126 133 134 138 139 142 147 175 177 178 184 191 193 195 196 227 237 239 240 269 281 287 288 289 290 291 292 318 319 331 334 335 336 341 357 365 366',
  'question-tags-and-reported-speech': '075 130 135 136 186 250 277 330 355 356 363',
  'nouns-pronouns-and-articles': '049 055 059 066 179 192 194 197 322 345 347 348 351 358 372 377 378',
  'adjectives-adverbs-and-conjunctions': '061 064 089 091 127 131 145 176 183 190 246 278 279 329 333 340 344 352 359',
  'comparison': '065 323 343 364 371 374 375 376', 'clauses-and-sentences': '132 238',
  'common-mistakes': '053 144 242 274 370', 'spelling-and-punctuation': '241 321 346',
  'synonyms-and-antonyms': '052 054 056 057 058 068 073 079 137 140 141 143 157 159 172 173 174 185 188 198 235 264 275 282 283 284 285 320 332'}),
 **_ids('UL-unilag-eng-', {
  'concord': '097 118 132 136 151 182 189 192 209 215 236 248 254 271',
  'conditionals': '050 116 160 177 195 279', 'verbs-and-voice': '047 098 104 127 162 172 186 239 257',
  'prepositions': '041 043 044 045 046 262', 'question-tags-and-reported-speech': '130 218',
  'nouns-pronouns-and-articles': '048 101 125 145 200 204 227', 'adjectives-adverbs-and-conjunctions': '042 168',
  'comparison': '113', 'clauses-and-sentences': '197 252', 'common-mistakes': '148',
  'spelling-and-punctuation': '092 093 100 108 120 141 158 183 212 222 223 231 245 265 276',
  'synonyms-and-antonyms': '011 012 013 014 015 016 017 018 019 020 103 122 140 150 164 174 176 203 221 230 242 256 268 301 302 303 304 305 306 307 308'})}}

PARTS = {'comprehension': 'comprehension', 'cloze': 'cloze', 'synonym': 'synonyms-and-antonyms', 'antonym': 'synonyms-and-antonyms', 'interpretation': 'sentence-interpretation',
         'vowel': 'vowels', 'consonant': 'consonants', 'stress': 'word-stress', 'rhyme': 'rhymes-and-emphatic-stress', 'emphatic': 'rhymes-and-emphatic-stress'}
TOPICS = {'literature': {'Poetry': 'poetry', 'Drama': 'drama', 'Prose': 'prose', 'Literary Appreciation': 'literary-appreciation'}}
# Finished notes that are kept in another place
ELSEWHERE = {'literature': {s: {'t': t, 'u': f'/notes/art-and-humanities/literature/{s}/'} for s, t in (('poetry', 'Poetry'), ('drama', 'Drama'), ('prose', 'Prose'), ('literary-appreciation', 'Literary appreciation'))}}
# The part of the JAMB Mathematics syllabus that each note belongs to
SECTION = {'mathematics': {s: part for part, slugs in {
  'Number & Numeration': 'number-bases fractions-and-percentages indices-logarithms-and-surds sets factors-multiples-and-primes counting-and-place-value the-four-operations',
  'Algebra': 'polynomials variation inequalities progression binary-operations matrices-and-determinants',
  'Geometry & Trigonometry': 'angles-polygons-and-circles mensuration loci coordinate-geometry trigonometry',
  'Calculus': 'differentiation uses-of-differentiation integration',
  'Statistics': 'charts-and-tables mean-median-and-mode range-variance-and-standard-deviation permutation-and-combination probability'}.items() for s in slugs.split()}}

def finished(sid):
    """The notes that are ready for a subject: {page name: {t: title, u: address}}"""
    out = dict(ELSEWHERE.get(sid, {}))
    for f in sorted(glob.glob(f'quizzes/study-notes/{sid}/*/index.html')):
        h1 = re.search(r'<h1[^>]*>(.*?)</h1>', open(f, encoding='utf-8').read(), re.S)
        if h1: out[f.split('/')[3]] = {'t': html.unescape(re.sub(r'<[^>]+>', '', h1[1])).strip(), 'u': '/' + f[:-len('index.html')]}
    return out

def match(sid, questions):
    """Writes the note of each question as q['n'], corrects its topic, and gives back the notes that were used."""
    ready = finished(sid); titles = {v['t'].lower(): k for k, v in ready.items()}; used = {}
    for q in questions:
        topic = str(q.get('topic') or '')
        slug = IDS.get(sid, {}).get(q['id']) or titles.get(topic.lower()) or PARTS.get(q.get('part')) or TOPICS.get(sid, {}).get(topic)
        q.pop('n', None)
        if slug in ready: q['n'] = slug; used[slug] = ready[slug]
        section = SECTION.get(sid, {}).get(slug)
        if section: q['topic'] = section
    return used
