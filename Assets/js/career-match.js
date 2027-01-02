/* The thinking behind the career advisor: the questions, and how courses are scored.
   Course facts live in /Assets/data/career-courses.json. JAMB subjects come from /Assets/data/course-subjects.json,
   the same list the subject checker uses, so the two pages always agree. Nothing here touches the page. */
(function (root, make) { if (typeof module === 'object') module.exports = make(require('./admission.js')); else root.CAREER = make(root.OAE); })(this, function (A) {
  'use strict';

  /* The thirteen areas. act = what the student is asked, like = how we say it back, s = subjects that point to it */
  var AREAS = {
    health: { name: 'Health care', act: 'Helping a sick or injured person get better', like: 'helping sick or injured people', s: ['BIO', 'CHE'] },
    life: { name: 'Life sciences and chemistry', act: 'Doing experiments and looking at things under a microscope', like: 'experiments and lab work', s: ['BIO', 'CHE'] },
    agri: { name: 'Farming and food', act: 'Growing crops, raising animals or making food products', like: 'farming and food', s: ['AGR', 'BIO', 'HEC'] },
    engine: { name: 'Engineering', act: 'Opening up a machine or gadget to see how it works', like: 'machines and how they work', s: ['PHY', 'MAT'] },
    build: { name: 'Buildings and land', act: 'Planning how a house, an estate or a town should look', like: 'planning houses and towns', s: ['ART', 'GEO', 'PHY'] },
    tech: { name: 'Computing', act: 'Making an app or website, or fixing a computer problem', like: 'computers and apps', s: ['CMP', 'MAT'] },
    maths: { name: 'Numbers and physics', act: 'Solving a hard Mathematics or Physics question until you get it', like: 'solving hard number problems', s: ['MAT', 'PHY'] },
    earth: { name: 'The earth and environment', act: 'Studying rocks, weather, rivers or pollution', like: 'the earth and the environment', s: ['GEO', 'CHE'] },
    money: { name: 'Business and finance', act: 'Running a business or planning how money is used', like: 'business and money', s: ['ECO', 'COM', 'ACC'] },
    people: { name: 'Teaching and supporting people', act: 'Teaching someone, or listening to their problems', like: 'teaching and supporting people', s: [] },
    society: { name: 'Law and society', act: 'Arguing about laws, politics or how the country is run', like: 'law, politics and society', s: ['GOV', 'HIS'] },
    words: { name: 'Media, languages and ideas', act: 'Writing stories, reading books or learning a language', like: 'writing, reading and languages', s: ['LIT', 'CRS', 'IRS', 'YOR', 'IGB', 'HAU', 'FRE', 'ARA'] },
    arts: { name: 'Creative arts', act: 'Acting, singing, drawing or making videos', like: 'creative work', s: ['ART', 'MUS'] }
  };
  var ORDER = ['health', 'engine', 'money', 'words', 'tech', 'agri', 'society', 'arts', 'maths', 'people', 'build', 'life', 'earth'];

  /* Two follow-up questions for each area. Each answer is a tag, and courses carry the same tags. */
  var MORE = {
    health: [
      { q: 'Which part of health care would you enjoy most?', o: { treat: 'Finding out what is wrong and treating it', care: 'Caring for sick people every day', drug: 'Understanding medicines', test: 'Testing and scanning to find the problem', rehab: 'Helping people move again after an injury', prevent: 'Stopping sickness before it starts', bodyw: 'Studying how the body works' } },
      { q: 'Who or what would you like to work with?', o: { ward: 'Patients in a hospital', lab: 'Samples in a laboratory', machine: 'Hospital machines and equipment', onepart: 'One part of the body, such as eyes or teeth', commun: 'People in the community', animal: 'Animals' } }],
    life: [
      { q: 'What would you like to study up close?', o: { plants: 'Plants', wild: 'Animals and insects', waterl: 'Life in rivers and the sea', germs: 'Germs', cells: 'Cells, blood and DNA', react: 'Chemicals and how they react' } },
      { q: 'What should your work lead to?', o: { cure: 'New medicines and better health', foodf: 'Safe food and clean water', factory: 'Products made in a factory', protect: 'Protecting nature', crime: 'Solving crimes', discover: 'New discoveries' } }],
    agri: [
      { q: 'What would you most like to work with?', o: { crops: 'Crops', livest: 'Poultry, goats and cattle', fish: 'Fish', trees: 'Forests and wild animals', soil: 'Soil', foodp: 'Food after it leaves the farm' } },
      { q: 'What would you like to do with it?', o: { run: 'Run my own farm', improve: 'Find better ways to grow or breed', advise: 'Teach farmers better methods', agmoney: 'Handle prices, loans and sales', reserve: 'Protect and manage it', pack: 'Package it in a factory', kitchen: 'Cook, sew or run a home business' } }],
    engine: [
      { q: 'What would you most like to build?', o: { mech: 'Engines and machines', elec: 'Power and electronics', civ: 'Roads, bridges and water supply', chemf: 'Fuel, cement and chemicals', robot: 'Robots and smart devices', craft: 'Aircraft or ships', metal: 'Metals, minerals and materials', device: 'Medical machines' } },
      { q: 'Where would you like to work?', o: { plant: 'In a factory or power plant', site: 'On a construction site', office: 'In a design office', oil: 'At an oil field or mine', water: 'Near water, such as a port or dam', hospital: 'In a hospital', farm: 'On a farm' } }],
    build: [
      { q: 'Which job sounds most like you?', o: { design: 'Designing how a building looks', construct: 'Making sure it is built well', cost: 'Working out what it will cost', property: 'Selling and managing houses and land', town: 'Planning a whole town', land: 'Measuring land and making maps' } },
      { q: 'How would you like to spend most days?', o: { drawb: 'Drawing and designing', siteb: 'Outside, on site', numb: 'Working with figures and contracts', clients: 'Meeting clients' } }],
    tech: [
      { q: 'Which would you most like to do?', o: { apps: 'Build apps and websites', guard: 'Protect systems from hackers', data: 'Use data and teach computers to predict', hard: 'Build the computer itself', nets: 'Set up networks and office systems', theory: 'Understand deeply how computers work' } },
      { q: 'What sounds like a good day at work?', o: { code: 'Writing code until it works', break: 'Finding a weak point before a hacker does', pattern: 'Finding a pattern in thousands of records', assemble: 'Putting parts together and testing them', helpdesk: 'Helping people when their systems fail' } }],
    maths: [
      { q: 'Which kind of problem do you enjoy?', o: { puzzle: 'Pure Mathematics puzzles', chance: 'Chance, surveys and data', phys: 'Motion, light and electricity', riskm: 'Money and risk', indm: 'Saving time and cost in a company' } },
      { q: 'Where should it take you?', o: { teachr: 'Teaching or research', bankm: 'A bank or insurance company', labm: 'A laboratory or technology company', plan: 'Planning for government or a company' } }],
    earth: [
      { q: 'What would you most like to understand?', o: { rocks: 'Rocks and minerals', under: 'What is hidden under the ground', weather: 'Weather and climate', pollu: 'Pollution and waste', places: 'Places, cities and people' } },
      { q: 'How would you like to work?', o: { trip: 'Outside, on field trips', labe: 'Testing samples in a lab', mapse: 'With maps and computers', policy: 'Making and checking rules' } }],
    money: [
      { q: 'Which part of business do you like most?', o: { books: 'Keeping accounts and checking figures', invest: 'Banks, savings and investments', economy: 'Why prices and jobs go up and down', sell: 'Advertising and selling', runb: 'Leading and running things', staff: 'Managing workers', cover: 'Protecting people from loss', travel: 'Hotels, events and travel' } },
      { q: 'Where would you like to work?', o: { corp: 'In a big company', bankf: 'In a bank or insurance company', ownb: 'In my own business', gov: 'In government or research', taxoff: 'In a tax office', hotel: 'In a hotel or events company', coop: 'With community savings groups' } }],
    people: [
      { q: 'How would you most like to help people?', o: { teach: 'Teaching a school subject', listen: 'Listening and giving advice', support: 'Helping families in hard times', special: 'Helping people with disabilities', adult: 'Training adults', sport: 'Sport and fitness', info: 'Helping people find information', headsch: 'Running a school' } },
      { q: 'Where would you like to do it?', o: { school: 'In a school', hospp: 'In a hospital or clinic', commp: 'In the community', desk: 'In an office' }, when: 'teach', alt: { q: 'What would you like to teach?', o: { tsci: 'Science', tmath: 'Mathematics or computing', tlang: 'English or languages', tsoc: 'History, Government or Geography', tbiz: 'Economics, Commerce or Accounts', tprac: 'Practical skills, sport or health' } } }],
    society: [
      { q: 'What would you most like to work on?', o: { lawq: 'Laws and people\u2019s rights', polit: 'Politics and elections', pubq: 'Running government offices', world: 'Relations between countries', crimeq: 'Crime and safety', peaceq: 'Settling conflict', commq: 'How communities live', pastq: 'History' } },
      { q: 'What would you be best at?', o: { argue: 'Arguing a case', researchs: 'Research and writing', manage: 'Organising people and offices', diplo: 'Dealing with people from other countries', fields: 'Working with people on the ground' } }],
    words: [
      { q: 'What interests you most?', o: { news: 'News, radio and TV', books_: 'Stories, poems and books', niger: 'A Nigerian language', foreign: 'A foreign language', howlang: 'How language works', belief: 'Religion and big questions about life' } },
      { q: 'What would you like to do with it?', o: { air: 'Speak on radio, TV or online', write: 'Write and edit', transl: 'Translate', study: 'Teach or research', faith: 'Serve a faith community' } }],
    arts: [
      { q: 'Which kind of creative work is yours?', o: { act: 'Acting, dancing or directing', filmq: 'Making films and videos', musicq: 'Music', draw: 'Drawing and design', clothes: 'Fashion and textiles' } },
      { q: 'Where would people see your work?', o: { stage: 'On a stage', screen: 'On a screen', studio: 'In a studio, shop or gallery' } }]
  };

  /* Only asked when the student's areas make them matter */
  var REAL = {
    maths: { q: 'Would you be okay with a lot of Mathematics at university?', on: ['engine', 'tech', 'maths', 'earth', 'build'], less: 15, good: 'you are fine with a lot of Mathematics', bad: 'It has a lot of Mathematics, which you said you would rather avoid.' },
    blood: { q: 'Would you be okay seeing blood and wounds?', on: ['health', 'life'], less: 15, good: 'you are fine with blood and wounds', bad: 'You will see blood or wounds, which you said you would rather avoid.' },
    long: { q: 'Would you be okay with a course that takes 6 years?', on: ['health'], less: 15, good: 'you are ready for a long course', bad: 'It usually takes 6 years, which you said you would rather avoid.' },
    field: { q: 'Would you be okay working outside in the sun?', on: ['agri', 'engine', 'build', 'earth', 'life'], less: 11, good: 'you are fine with outdoor work', bad: 'It has a lot of outdoor work, which you said you would rather avoid.' },
    read: { q: 'Would you be okay reading long books and notes every week?', on: ['society', 'words', 'health', 'people'], less: 11, good: 'you are fine with a lot of reading', bad: 'It has a lot of reading, which you said you would rather avoid.' },
    speak: { q: 'Would you be okay speaking in front of people?', on: ['people', 'words', 'arts', 'society', 'money', 'agri'], less: 11, good: 'you are fine speaking to a group', bad: 'You will often speak to groups, which you said you would rather avoid.' }
  };

  /* O'Level credits. t = what we say, r = subjects we can check (| means either one) */
  var ARTS = ' Federal rules from October 2025 no longer demand a Mathematics credit for Arts courses, but a school can still ask for it.', SOME = ' Many schools want a Mathematics credit. A few accept a pass.';
  var OL = {
    H: { t: 'English Language, Mathematics, Biology, Chemistry and Physics.', r: ['MAT', 'BIO', 'CHE', 'PHY'] },
    L: { t: 'English Language, Mathematics, Biology, Chemistry and one other science, most often Physics.', r: ['MAT', 'BIO', 'CHE'] },
    P2: { t: 'English Language, Mathematics, Chemistry, Physics and one other science, most often Biology.', r: ['MAT', 'CHE', 'PHY'] },
    E: { t: 'English Language, Mathematics, Physics, Chemistry and one other science. Some schools, such as UNILAG, want Further Mathematics as the fifth.', r: ['MAT', 'PHY', 'CHE'] },
    X: { t: 'English Language, Mathematics, Physics, Chemistry and Biology.', r: ['MAT', 'PHY', 'CHE', 'BIO'] },
    A: { t: 'English Language, Mathematics, Chemistry, Biology or Agricultural Science, and one more, such as Physics, Geography or Economics.', r: ['MAT', 'CHE', 'BIO|AGR'] },
    F: { t: 'English Language, Mathematics, Chemistry, Physics, and Biology or Agricultural Science.', r: ['MAT', 'CHE', 'PHY', 'BIO|AGR'] },
    V: { t: 'English Language, Mathematics, Physics and two more, such as Chemistry, Geography, Economics, Fine Art or Technical Drawing.', r: ['MAT', 'PHY'] },
    V3: { t: 'English Language, Mathematics, Economics and two more, such as Geography, Physics or Chemistry.', r: ['MAT', 'ECO'] },
    V4: { t: 'English Language, Mathematics, Geography and two more, such as Economics or Physics.', r: ['MAT', 'GEO'] },
    C: { t: 'English Language, Mathematics, Physics and two other sciences. Many schools want Chemistry as one of them.', r: ['MAT', 'PHY'] },
    P: { t: 'English Language, Mathematics and three more from Physics, Chemistry, Economics, Biology and Geography. Many schools insist on Physics.', r: ['MAT'] },
    P1: { t: 'English Language, Mathematics, Physics, Chemistry and one other science.', r: ['MAT', 'PHY', 'CHE'] },
    G1: { t: 'English Language, Mathematics and three sciences, such as Physics, Chemistry, Biology or Geography.', r: ['MAT'] },
    G2: { t: 'English Language, Geography and three more that fit your faculty.' + SOME, r: ['GEO'] },
    M1: { t: 'English Language, Mathematics, Physics, Chemistry or Geography, and one other science.', r: ['MAT', 'PHY'] },
    B: { t: 'English Language, Mathematics, Economics and two more, such as Accounts, Commerce, Government or Geography.', r: ['MAT', 'ECO'] },
    S: { t: 'English Language, Government or History, and three more Arts or Social Science subjects.' + SOME, r: ['GOV|HIS'] },
    S2: { t: 'English Language, Government, Economics and two more.' + SOME, r: ['GOV', 'ECO'] },
    S3: { t: 'English Language and four more Arts or Social Science subjects. Many schools want Government or History.' + SOME, r: [] },
    HI: { t: 'English Language, History or Government, and three more.' + ARTS, r: ['HIS|GOV'] },
    MC: { t: 'English Language and four more Arts or Social Science subjects. Most schools want Literature in English.' + SOME, r: [] },
    W: { t: 'English Language, Literature in English, Mathematics and two more Arts or Social Science subjects. A few schools accept a pass in Mathematics.', r: ['LIT'] },
    Y: { t: 'English Language, Mathematics and three more that fit the course.', r: ['MAT'] },
    YA: { t: 'English Language and four more, mostly Arts subjects.' + ARTS, r: [] }
  };
  OL.B2 = OL.HR = OL.B; OL.IR = OL.S;
  function olevel(c) {
    if (c.o === 'Y' && c.a[0] === 'words') return OL.YA;
    if (OL[c.o]) return OL[c.o];
    var k = c.o.split('-'), n = A.SUBJECTS[k[1]];
    if (k[0] === 'K') return { t: 'English Language, ' + n + ' and three more.' + ARTS, r: [k[1]] };
    return { t: 'English Language, Mathematics, ' + (n ? n + ' and two more' : 'the subjects you want to teach, and others to make five') + '.' + (n ? ' Your school may name the other two.' : ''), r: n ? ['MAT', k[1]] : ['MAT'] };
  }

  /* Put the JAMB subjects from the subject checker onto each course */
  function join(courses, subjects) {
    var by = {}; subjects.forEach(function (x) { by[x[0]] = x.slice(1); });
    return courses.map(function (c) { var r = {}; for (var k in c) r[k] = c[k]; r.listed = !c.s && (c.c || c.n); r.s = c.s || by[r.listed]; return r; }).filter(function (c) { return c.s; });
  }

  /* p = { subj: [], best: [], like: {area: 2|1|0}, pick: [areas], more: {'health0': 'treat'}, real: {maths: 2|1|0} } */
  function ranked(p) {
    var best = p.best || [], like = p.like || {};
    return ORDER.slice().sort(function (a, b) {
      var s = function (x) { return (like[x] || 0) * 10 + best.filter(function (y) { return AREAS[x].s.indexOf(y) > -1; }).length; };
      return s(b) - s(a) || ORDER.indexOf(a) - ORDER.indexOf(b);
    });
  }
  function liked(p) { return ORDER.filter(function (a) { return (p.like || {})[a] === 2; }); }
  /* The two areas we follow up. The student chooses when they liked more than two. */
  function top(p) {
    var l = liked(p), got = (p.pick || []).filter(function (a) { return l.indexOf(a) > -1; });
    if (l.length > 2 && got.length) return got.slice(0, 2);
    var r = ranked(p).filter(function (a) { return (p.like || {})[a] > 0; });
    if (!r.length) r = ranked(p);
    return r.slice(0, 2);
  }
  function question(area, i, p) { var q = MORE[area][i]; return q.when && (p.more || {})[area + '0'] === q.when ? q.alt : q; }
  function real(p) {
    var t = top(p); return Object.keys(REAL).map(function (k) { return [k, REAL[k].on.indexOf(t[0]) > -1 ? 2 : REAL[k].on.indexOf(t[1]) > -1 ? 1 : 0]; })
      .filter(function (x) { return x[1]; }).sort(function (a, b) { return b[1] - a[1]; }).slice(0, 4).map(function (x) { return x[0]; });
  }

  function missing(c, subj) {
    var f = A.fit([0].concat(c.s), subj), out = [], n = 0;
    c.s.forEach(function (x, i) { if (!f.put[i]) { n++; out.push(A.slotName(x)); } });
    olevel(c).r.forEach(function (x) { var o = x.split('|'); if (!o.some(function (y) { return subj.indexOf(y) > -1; })) { var t = A.slotName(x); if (out.indexOf(t) < 0 && !c.s.some(function (s, i) { return !f.put[i] && s.split('|').some(function (z) { return o.indexOf(z) > -1; }); })) { n++; out.push(t); } } });
    return { n: n, names: out, put: f.put };
  }

  function score(c, p) {
    var t = top(p), tags = [], i, s = 0, why = { tags: [], best: [], real: [], bad: [] };
    var st = function (a) { return t[0] === a || t[1] === a ? 3 : p.like[a] === 2 ? 2 : p.like[a] === 1 ? 1 : 0; };
    s += 45 * (.75 * st(c.a[0]) + .25 * st(c.a[1])) / 3;
    t.forEach(function (a) { for (i = 0; i < 2; i++) { var k = (p.more || {})[a + i]; if (k && c.t.indexOf(k) > -1) { s += (i ? 10 : 15) * (c.a[0] === a ? 1 : .6); tags.push([a, i, k]); } } });
    var named = c.s.filter(function (x) { return !/[@*]/.test(x); }).join('|').split('|'), b = 0;
    (p.best || []).forEach(function (x) { if (c.s[0] === x) { b += 7; why.best.push(x); } else if (named.indexOf(x) > -1) { b += 5; why.best.push(x); } else if (c.s.some(function (y) { return A.allowed(y).indexOf(x) > -1; })) b += 1; });
    s += Math.min(15, b);
    real(p).forEach(function (k) { if (c.f.indexOf(k) < 0) return; var v = (p.real || {})[k]; if (v === 0) { s -= REAL[k].less; why.bad.push(REAL[k].bad); } else if (v === 1) s -= REAL[k].less / 4; else if (v === 2) { s += 2; why.real.push(REAL[k].good); } });
    var m = missing(c, p.subj || []);
    why.tags = tags.map(function (x) { return question(x[0], x[1], p).o[x[2]]; });
    return { c: c, s: Math.round(s * 10) / 10, why: why, miss: m, area: t.indexOf(c.a[0]) > -1 ? c.a[0] : t.indexOf(c.a[1]) > -1 ? c.a[1] : null };
  }
  /* five = courses the student's subjects already allow. more = up to two that suit them better but need another subject.
     Not more than three teaching courses, so the list stays useful. */
  function match(list, p) {
    var teach = 0, all = list.map(function (c) { return score(c, p); }).sort(function (a, b) { return b.s - a.s || a.miss.n - b.miss.n || (a.c.n < b.c.n ? -1 : 1); });
    var five = all.filter(function (r) { return !r.miss.n && (!/^T-/.test(r.c.o) || ++teach <= 3); }).slice(0, 5);
    five.forEach(function (r) { r.level = r.s >= 66 && !r.why.bad.length ? 'Strong match' : r.s >= 45 ? 'Good match' : 'Worth a look'; });
    var bar = five.length ? Math.max(55, five[0].s) : 0, more = all.filter(function (r) { return r.miss.n && r.s >= bar; }).slice(0, five.length ? 2 : 3);
    return { five: five, more: more };
  }
  return { AREAS: AREAS, ORDER: ORDER, MORE: MORE, REAL: REAL, olevel: olevel, join: join, liked: liked, top: top, question: question, real: real, missing: missing, score: score, match: match };
});
