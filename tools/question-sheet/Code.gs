/**
 * OAE Questions: turns this Google Sheet into the question database for the OAE website.
 *
 * First time: choose "setup" at the top, press Run, and allow it. Run it again until it says FINISHED.
 * Then:       Deploy > Manage deployments > pencil > Version: New version > Deploy.
 *
 * Only questions you mark "Yes" can leave this Sheet.
 */
const SITE = 'https://official-oae.vercel.app';
const EXAMS = ['JAMB', 'JAMB novel', 'JAMB + Post-UTME', 'Post-UTME', 'WAEC', 'NECO', 'GCE', 'NABTEB'];
const PAPERS = ['WAEC', 'NECO', 'GCE', 'NABTEB'];
const SUBJECTS = ['English', 'Mathematics', 'Physics', 'Chemistry', 'Biology', 'Economics', 'Accounting', 'Government', 'Literature', 'CRS', 'IRS', 'Geography',
  'History', 'Agricultural Science', 'Further Mathematics', 'Commerce', 'French', 'Yoruba', 'Igbo', 'Hausa', 'Music', 'Fine Arts', 'Arabic', 'Home Economics',
  'Physical Health Education', 'General Paper'];
const SCHOOLS = ['UNILAG', 'OAU', 'UI', 'UNILORIN', 'UNN', 'ABU', 'UNIBEN', 'FUNAAB', 'FUTA', 'LASU', 'UNIPORT', 'BUK', 'UNIUYO', 'UNICAL', 'FUTO', 'OOU', 'AAUA', 'EKSU',
  'DELSU', 'RSU', 'UNIABUJA', 'NDU', 'UNIOSUN', 'UNIZIK', 'MOUAU', 'KASU', 'LAUTECH', 'TASUED', 'KSU', 'UNIMAID', 'UNIJOS', 'FUTMINNA', 'ATBU'];
const ENGLISH_TOPICS = ['Comprehension', 'Cloze passage', 'Synonyms', 'Antonyms', 'Sentence interpretation', 'Basic grammar', 'Vowels', 'Consonants', 'Rhymes', 'Word stress', 'Emphatic stress'];

// One tab for each subject, then Theory and Passages. The last two columns are hidden.
const QUESTION_HEADS = ['Approved?', 'Status', 'Exam', 'Year', 'Question', 'A', 'B', 'C', 'D', 'E', 'Answer', 'Explanation', 'Topic', 'Passage', 'Instruction', 'School', 'Department', 'Picture', 'Level', 'Notes', 'ID', 'Check'];
const TABS = {
  Theory: ['Approved?', 'Status', 'Exam', 'Subject', 'Year', 'Question', 'Model answer', 'Marks', 'Topic', 'ID', 'Check'],
  Passages: ['Code', 'Title', 'Passage']
};
SUBJECTS.forEach(s => { TABS[s] = QUESTION_HEADS; });
const STYLED = ['Question', 'A', 'B', 'C', 'D', 'E', 'Explanation', 'Instruction', 'Title', 'Passage'];
const WIDTHS = { Status: 220, Question: 380, 'Model answer': 420, Explanation: 320, Title: 220, Subject: 150, Topic: 160, Exam: 130, A: 150, B: 150, C: 150, D: 150, E: 110, Picture: 160, Instruction: 200, Notes: 260 };

function onOpen() {
  SpreadsheetApp.getUi().createMenu('OAE').addItem('Check this tab', 'checkThis').addItem('Check all tabs', 'checkAll').addSeparator().addItem('Apply corrections', 'correct').addToUi();
}

/* ---------- making the tabs and bringing the questions in ---------- */
// It works for about 4 minutes at a time. Run it again until it says FINISHED. Tabs that are done are never touched again.
function setup() {
  const began = Date.now(), book = SpreadsheetApp.getActiveSpreadsheet(), done = PropertiesService.getDocumentProperties(), order = SUBJECTS.concat(['Theory', 'Passages']);
  for (let i = 0; i < order.length; i++) {
    if (done.getProperty('moved ' + order[i])) continue;
    if (Date.now() - began > 240000) return say(book, 'NOT FINISHED YET: ' + i + ' of ' + order.length + ' tabs are ready. Press Run again.');
    const count = buildTab(book, order[i]); done.setProperty('moved ' + order[i], '1'); console.log(order[i] + ': ' + count + ' rows');
  }
  guide(book);
  ['Objective', 'Sheet1', 'Sheet 1'].forEach(n => { const s = book.getSheetByName(n); if (s) book.deleteSheet(s); });
  book.setActiveSheet(book.getSheetByName('English')); say(book, 'FINISHED. All ' + order.length + ' tabs are ready.');
}
function say(book, text) { console.log(text); book.toast(text, 'OAE', 20); }

function buildTab(book, name) {
  const heads = TABS[name], file = name.toLowerCase().replace(/[^a-z]+/g, '-');
  const come = JSON.parse(UrlFetchApp.fetch(SITE + '/quizzes/data/move/' + file + '.json').getContentText('UTF-8'));
  const rows = come.rows.map(v => { const r = {}; heads.forEach(h => { r[h] = ''; }); come.columns.forEach((c, i) => { r[c] = v[i]; }); return r; });
  // Keep anything already typed by hand
  const has = {}; rows.forEach(r => { has[r.ID || r.Code] = 1; });
  typed(book, name).concat(name === 'Theory' || name === 'Passages' ? [] : typed(book, 'Objective').filter(r => (r.Exam === 'JAMB novel' ? 'English' : r.Subject) === name)).forEach(r => {
    if (has[r.ID || r.Code]) return; if (!r.ID && heads.indexOf('ID') >= 0) r.ID = newId();
    if (String(r.Passage || '').length > 12 && name !== 'Passages') { r.Notes = 'Move this passage to the Passages tab: ' + r.Passage; r.Passage = ''; } rows.push(r);
  });

  const sheet = book.getSheetByName(name) || book.insertSheet(name, book.getNumSheets()), size = Math.max(500, rows.length + 300), at = h => heads.indexOf(h) + 1;
  if (sheet.getFilter()) sheet.getFilter().remove();
  sheet.clear(); sheet.getRange(1, 1, sheet.getMaxRows(), sheet.getMaxColumns()).clearDataValidations(); sheet.getProtections(SpreadsheetApp.ProtectionType.RANGE).forEach(p => p.remove());
  if (sheet.getMaxColumns() < heads.length) sheet.insertColumnsAfter(sheet.getMaxColumns(), heads.length - sheet.getMaxColumns());
  if (sheet.getMaxRows() < size + 1) sheet.insertRowsAfter(sheet.getMaxRows(), size + 1 - sheet.getMaxRows());
  if (sheet.getMaxRows() > size + 1) sheet.deleteRows(size + 2, sheet.getMaxRows() - size - 1);
  if (sheet.getMaxColumns() > heads.length) sheet.deleteColumns(heads.length + 1, sheet.getMaxColumns() - heads.length);
  // Plain text, so that 1/2 stays 1/2 and does not become a date
  sheet.getRange(1, 1, size + 1, heads.length).setNumberFormat('@').setVerticalAlignment('top').setWrapStrategy(SpreadsheetApp.WrapStrategy.CLIP);
  sheet.getRange(1, 1, 1, heads.length).setValues([heads]).setFontWeight('bold').setBackground('#0b4a2d').setFontColor('#ffffff'); sheet.setFrozenRows(1);

  if (rows.length) {
    rows.forEach(r => { STYLED.forEach(h => { if (r[h]) r[h] = String(r[h]); }); });
    if (at('Check')) rows.forEach(r => { const p = plainRow(r); if (r['Approved?'] === 'Yes' && !problem(name, p)) r.Check = p.Check = fingerprint(name, p); r.Status = statusOf(name, p); });
    sheet.getRange(2, 1, rows.length, heads.length).setRichTextValues(rows.map(r => heads.map(h => rich(r[h], STYLED.indexOf(h) >= 0))));
  }
  heads.forEach((h, i) => sheet.setColumnWidth(i + 1, WIDTHS[h] || (name === 'Passages' && h === 'Passage' ? 700 : 95)));
  ['Question', 'Explanation', 'Model answer', 'Status', 'Notes'].concat(name === 'Passages' ? ['Passage'] : []).forEach(h => { if (at(h)) sheet.getRange(2, at(h), size, 1).setWrap(true); });
  const list = (h, values, strict) => { if (at(h)) sheet.getRange(2, at(h), size, 1).setDataValidation(SpreadsheetApp.newDataValidation().requireValueInList(values, true).setAllowInvalid(!strict).build()); };
  if (name !== 'Passages') {
    list('Approved?', ['Yes', 'No'], true); list('Exam', name === 'Theory' ? PAPERS : EXAMS, true); list('Subject', SUBJECTS, true); list('Answer', ['A', 'B', 'C', 'D', 'E'], true);
    list('Level', ['Easy', 'Medium', 'Hard'], true); list('School', SCHOOLS, true); list('Department', ['General', 'Science', 'Arts', 'Commercial'], true); if (name === 'English') list('Topic', ENGLISH_TOPICS, true);
    sheet.getRange(2, at('Status'), size, 1).setFontColor('#55605a'); sheet.hideColumns(at('ID'), 2);
  }
  // Only the owner can approve a question or change a passage
  (name === 'Passages' ? [[1, heads.length]] : [[at('Approved?'), 1], [at('Check'), 1]]).forEach(c => { const p = sheet.getRange(1, c[0], size + 1, c[1]).protect().setDescription('Only the owner can change this'); p.removeEditors(p.getEditors()); if (p.canDomainEdit()) p.setDomainEdit(false); });
  sheet.getRange(1, 1, size + 1, heads.length).createFilter();
  SpreadsheetApp.flush(); return rows.length;
}
// Puts back the first ' or + that Sheets removed when the questions came in. It touches no other cell.
function repair() {
  const began = Date.now(), book = SpreadsheetApp.getActiveSpreadsheet(), done = PropertiesService.getDocumentProperties(), order = SUBJECTS.concat(['Theory', 'Passages']); let left = 0;
  for (let i = 0; i < order.length; i++) {
    const name = order[i], heads = TABS[name], sheet = book.getSheetByName(name); if (done.getProperty('repaired ' + name)) continue;
    if (Date.now() - began > 240000) return say(book, 'NOT FINISHED YET: ' + i + ' of ' + order.length + ' tabs are checked. Press Run again.');
    const come = JSON.parse(UrlFetchApp.fetch(SITE + '/quizzes/data/move/' + name.toLowerCase().replace(/[^a-z]+/g, '-') + '.json').getContentText('UTF-8')), key = heads.indexOf(name === 'Passages' ? 'Code' : 'ID'), want = {};
    come.rows.forEach(v => { const x = {}; come.columns.forEach((c, n) => { x[c] = v[n]; }); want[x.ID || x.Code] = x; });
    const now = () => sheet.getRange(2, 1, sheet.getLastRow() - 1, heads.length).getDisplayValues();
    const wrong = () => { const out = []; now().forEach((v, n) => { const x = want[v[key].trim()]; if (x) heads.forEach((h, c) => { const good = plainRow({ [h]: x[h] })[h]; if (/^['+]/.test(good) && v[c].trim() === good.slice(1).trim()) out.push([n + 2, c + 1, x[h], STYLED.indexOf(h) >= 0]); }); }); return out; };
    const cells = wrong(); cells.forEach(c => sheet.getRange(c[0], c[1]).setRichTextValue(rich(c[2], c[3]))); SpreadsheetApp.flush();
    const still = cells.length ? wrong().length : 0; if (cells.length && name !== 'Passages') read(name, false);
    console.log(name + ': ' + cells.length + ' cells corrected' + (still ? ', ' + still + ' STILL WRONG' : '')); if (still) left += still; else done.setProperty('repaired ' + name, '1');
  }
  say(book, left ? 'REPAIR STOPPED: ' + left + ' cells are still wrong. Send Claude a picture of this.' : 'REPAIR FINISHED. All tabs are correct.');
}
// Applies the corrections that were prepared for some questions (quizzes/data/fix/corrections.json on the website).
// It changes a cell only when it still holds the old text, so it never touches what you edited yourself. It is safe to run it again.
function correct() {
  const book = SpreadsheetApp.getActiveSpreadsheet(), list = JSON.parse(UrlFetchApp.fetch(SITE + '/quizzes/data/fix/corrections.json?' + Date.now()).getContentText('UTF-8')).rows, tabs = {}; let changed = 0, before = 0; const skipped = [];
  list.forEach(c => { (tabs[c.tab] = tabs[c.tab] || []).push(c); });
  Object.keys(tabs).forEach(tab => {
    const heads = TABS[tab], sheet = book.getSheetByName(tab), at = h => heads.indexOf(h) + 1, same = t => String(t == null ? '' : t).replace(/\s+/g, ' ').trim();
    const values = sheet.getRange(2, 1, sheet.getLastRow() - 1, heads.length).getDisplayValues(), rowOf = {}; values.forEach((v, i) => { rowOf[v[at('ID') - 1].trim()] = i; });
    tabs[tab].forEach(c => {
      const i = rowOf[c.id]; if (i === undefined) { skipped.push(c.id + ' (not found)'); return; }
      const r = toRow(heads, values[i]), set = Object.keys(c.set), was = c.was || {};
      if (set.every(h => h === 'Notes' || same(r[h]) === same(c.set[h]))) { before++; return; }
      if (Object.keys(was).some(h => same(r[h]) !== same(was[h]))) { skipped.push(c.id + ' (you edited it)'); return; }
      const wasApproved = r['Approved?'] === 'Yes' && r.Check === fingerprint(tab, r);
      set.forEach(h => { sheet.getRange(i + 2, at(h)).setRichTextValue(rich(c.set[h], STYLED.indexOf(h) >= 0)); }); SpreadsheetApp.flush();
      const now = toRow(heads, sheet.getRange(i + 2, 1, 1, heads.length).getDisplayValues()[0]);
      if (set.some(h => same(now[h]) !== same(c.set[h]))) { skipped.push(c.id + ' (the Sheet did not keep the new text)'); return; }
      if (wasApproved && now['Approved?'] === 'Yes' && !problem(tab, now)) { now.Check = fingerprint(tab, now); sheet.getRange(i + 2, at('Check')).setValue(now.Check); }
      sheet.getRange(i + 2, at('Status')).setValue(statusOf(tab, now)); changed++; console.log(c.id + ': ' + c.why);
    });
  });
  skipped.forEach(t => console.log('LEFT ALONE: ' + t));
  say(book, 'CORRECTIONS FINISHED. ' + changed + ' questions corrected' + (before ? ', ' + before + ' were already correct' : '') + (skipped.length ? ', ' + skipped.length + ' left alone' : '') + '.');
}
function typed(book, name) {
  const sheet = book.getSheetByName(name); if (!sheet || sheet.getLastRow() < 2) return [];
  const all = sheet.getRange(1, 1, sheet.getLastRow(), sheet.getLastColumn()).getDisplayValues(), heads = all.shift(); return all.map(v => toRow(heads, v)).filter(r => !isEmpty(r));
}
// <u>, <b> and <i> become real underline, bold and italic in the cell
function rich(value, styledCell) {
  // Sheets removes a ' or + at the start of a cell, unless one more ' stands before it
  const make = SpreadsheetApp.newRichTextValue(), s = String(value == null ? '' : value).replace(/^((?:<[ubi]>)*)(['+])/, "$1'$2"); if (!styledCell || !/<\/?[ubi]>/.test(s)) return make.setText(s).build();
  const on = { u: 0, b: 0, i: 0 }, runs = []; let plain = '';
  s.split(/(<\/?[ubi]>)/).forEach(t => { const m = t.match(/^<(\/?)([ubi])>$/); if (m) { on[m[2]] = m[1] ? 0 : 1; return; } if (t && (on.u || on.b || on.i)) runs.push([plain.length, plain.length + t.length, on.u, on.b, on.i]); plain += t; });
  make.setText(plain); runs.forEach(r => { const st = SpreadsheetApp.newTextStyle(); if (r[2]) st.setUnderline(true); if (r[3]) st.setBold(true); if (r[4]) st.setItalic(true); make.setTextStyle(r[0], r[1], st.build()); }); return make.build();
}
function plainRow(r) { const p = {}; Object.keys(r).forEach(h => { p[h] = String(r[h] == null ? '' : r[h]).replace(STYLED.indexOf(h) >= 0 ? /<\/?[ubi]>/g : /$^/, '').trim(); }); return p; }

function guide(book) {
  const sheet = book.getSheetByName('How to use') || book.insertSheet('How to use'), lines = [
    ['How to add questions'],
    ['1. Open the tab of the subject. Go to the first empty row at the bottom (Ctrl or Cmd + down arrow).'],
    ['2. Fill Exam, Question, the options, Answer and Explanation.'],
    ['3. Choose Yes under Approved. Look at the Status column. It tells you if something is missing.'],
    ['4. The website picks up approved questions about every hour.'],
    [''],
    ['To see one exam only: click the filter button on Exam and choose it.'],
    ['Year: needed for WAEC, NECO, GCE and NABTEB. A year opens on the website when it has 10 objective or 3 theory questions.'],
    ['JAMB novel: use the English tab and choose JAMB novel under Exam. The novel test opens when there are 10 questions.'],
    ['Post-UTME: choose the School too. For General Paper, Department says who gets the question.'],
    ['Passage: save the passage in the Passages tab with a new code, like P100. Then write that code in the Passage column of each question.'],
    ['Cloze passage: in the passage, write each gap like this: (1) ______. Each gap is one question. Write Gap 1, Gap 2 under Question.'],
    ['Underlined words: underline them here the normal way.'],
    ['Powers and small numbers: write x^2 for a power and x_{1} for a small number below. In Chemistry and Biology, H2SO4 is changed for you.'],
    ['Picture: upload the picture to Google Drive with the OAE Gmail, copy its link and paste it here.'],
    ['Questions marked Removed under Notes had a problem. Correct them, then choose Yes.'],
    ['To take a question off the website: choose No under Approved.']];
  sheet.clear(); sheet.getRange(1, 1, lines.length, 1).setValues(lines).setWrap(true); sheet.setColumnWidth(1, 760); sheet.getRange(1, 1).setFontWeight('bold').setFontSize(14);
}

/* ---------- checking a row ---------- */
function toRow(heads, values) { const r = {}; heads.forEach((h, i) => { r[h] = String(values[i] == null ? '' : values[i]).trim(); }); return r; }
function isEmpty(r) { return !['Question', 'A', 'B', 'Model answer', 'Passage', 'Code'].some(h => r[h]); }
function driveId(link) { const m = String(link).match(/(?:\/d\/|[?&]id=)([\w-]{20,})/); return m ? m[1] : ''; }

function problem(tab, r) {
  if (!r.Exam) return 'choose the exam';
  if (!r.Question) return 'type the question';
  if (r.Year && !/^(19|20)\d\d$/.test(r.Year)) return 'write the year like 2024';
  if (tab === 'Theory') return !r.Subject ? 'choose the subject' : r['Model answer'] ? '' : 'type the model answer';
  const options = ['A', 'B', 'C', 'D', 'E'].map(k => r[k]), used = options.filter(String);
  if (r.Exam === 'JAMB novel' && tab !== 'English') return 'put novel questions in the English tab';
  if (PAPERS.indexOf(r.Exam) >= 0 && !r.Year) return 'write the year of this ' + r.Exam + ' paper';
  if (/Post-UTME/.test(r.Exam) && !r.School) return 'choose the school';
  if (!options[0] || !options[1] || !options[2]) return 'fill options A, B and C at least';
  if (options[4] && !options[3]) return 'fill option D before E';
  if (used.some((o, i) => used.indexOf(o) !== i)) return 'two options are the same';
  if (!/^[A-E]$/.test(r.Answer)) return 'choose the correct answer';
  if (!r[r.Answer]) return 'the correct answer is an empty option';
  if (tab === 'English' && /^JAMB( \+|$)/.test(r.Exam) && ENGLISH_TOPICS.indexOf(r.Topic) < 0) return 'choose the topic';
  if (/^(Comprehension|Cloze passage)$/.test(r.Topic) && !r.Passage) return 'write the code of the passage';
  if (r.Topic === 'Cloze passage' && !/^Gap \d+$/i.test(r.Question)) return 'write the question like: Gap 1';
  if (r.Picture && !/^\/Assets\//.test(r.Picture) && !driveId(r.Picture)) return 'paste a Google Drive link for the picture';
  return '';
}
// A short fingerprint of what the owner approved
function fingerprint(tab, r) {
  const text = TABS[tab].filter(h => ['Approved?', 'Status', 'Notes', 'ID', 'Check'].indexOf(h) < 0).map(h => r[h]).join('\u0001');
  return Utilities.computeDigest(Utilities.DigestAlgorithm.MD5, text, Utilities.Charset.UTF_8).map(b => ('0' + (b & 255).toString(16)).slice(-2)).join('');
}
function statusOf(tab, r) {
  if (isEmpty(r)) return '';
  const p = problem(tab, r);
  if (p) return 'Fix: ' + p;
  if (r['Approved?'] !== 'Yes') return 'Complete. Waiting for approval';
  if (r.Check !== fingerprint(tab, r)) return 'Changed after approval. Owner, choose Yes again';
  return 'Approved. Goes to the website at the next check';
}

function onEdit(e) {
  const sheet = e.range.getSheet(), tab = sheet.getName(), heads = TABS[tab]; if (!heads || tab === 'Passages') return;
  const from = Math.max(2, e.range.getRow()), to = e.range.getLastRow(); if (to < from) return;
  const at = h => heads.indexOf(h) + 1, first = e.range.getColumn(), last = e.range.getLastColumn();
  if (first >= at('ID') || (first === at('Status') && last === first)) return;
  sheet.getRange(from, 1, to - from + 1, heads.length).getDisplayValues().forEach((v, i) => {
    const r = toRow(heads, v), n = from + i;
    if (!r.ID && !isEmpty(r)) sheet.getRange(n, at('ID')).setValue(newId());
    // This only works for the owner, because the Check column is protected
    if (r['Approved?'] === 'Yes' && !problem(tab, r)) { try { const f = fingerprint(tab, r); sheet.getRange(n, at('Check')).setValue(f); SpreadsheetApp.flush(); r.Check = f; } catch (err) { /* not the owner: the approval no longer fits */ } }
    sheet.getRange(n, at('Status')).setValue(statusOf(tab, r));
  });
}
function newId() { return Utilities.getUuid().replace(/-/g, '').slice(0, 10); }

function checkThis() {
  const book = SpreadsheetApp.getActiveSpreadsheet(), tab = book.getActiveSheet().getName(); if (TABS[tab] && tab !== 'Passages') read(tab, false); book.toast('Checked. Look at the Status column.');
}
function checkAll() { Object.keys(TABS).forEach(tab => { if (tab !== 'Passages') read(tab, false); }); SpreadsheetApp.getActiveSpreadsheet().toast('All tabs are checked. Look at the Status column.'); }

/* ---------- what the website reads ---------- */
// Keeps underline, bold and italic from the cell
function styled(rich, plain) {
  if (!rich || rich.getText() !== plain) return plain.trim();
  return rich.getRuns().map(run => {
    const s = run.getTextStyle(); let t = run.getText(); if (!t.trim()) return t;
    if (s.isItalic()) t = '<i>' + t + '</i>'; if (s.isBold()) t = '<b>' + t + '</b>'; if (s.isUnderline()) t = '<u>' + t + '</u>'; return t;
  }).join('').trim();
}

function read(tab, sending) {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(tab), heads = TABS[tab]; if (!sheet) throw new Error('There is no tab called ' + tab);
  const count = sheet.getLastRow() - 1, out = []; if (count < 1) return out;
  const values = sheet.getRange(2, 1, count, heads.length).getDisplayValues(), at = h => heads.indexOf(h), textOf = {};
  if (sending) STYLED.filter(h => at(h) >= 0).forEach(h => { textOf[h] = sheet.getRange(2, at(h) + 1, count, 1).getRichTextValues(); });
  const nice = (h, i) => styled(textOf[h][i][0], values[i][at(h)]);
  if (tab === 'Passages') { values.forEach((v, i) => { if (v[0].trim() && v[2].trim()) out.push({ code: v[0].trim(), title: nice('Title', i), text: nice('Passage', i) }); }); return out; }
  const used = {}, ids = [], status = []; let changedId = false, changedStatus = false;
  values.forEach((v, i) => {
    const r = toRow(heads, v), oldId = r.ID;
    if (!isEmpty(r) && (!r.ID || used[r.ID])) r.ID = newId();          // a copied row gets its own ID
    used[r.ID] = 1; ids.push([r.ID]); if (r.ID !== oldId) changedId = true;
    let s = statusOf(tab, r);
    if (s.indexOf('Approved') === 0) {
      if (sending) {
        out.push(tab === 'Theory'
          ? { id: r.ID, exam: r.Exam, subject: r.Subject, year: r.Year, topic: r.Topic, marks: r.Marks, question: v[at('Question')].trim(), answer: v[at('Model answer')].trim() }
          : { id: r.ID, exam: r.Exam, year: r.Year, school: r.School, department: r.Department, topic: r.Topic, level: r.Level.toLowerCase(), passage: r.Passage, instruction: nice('Instruction', i),
            question: nice('Question', i), options: ['A', 'B', 'C', 'D', 'E'].filter(k => r[k]).map(k => nice(k, i)), answer: 'ABCDE'.indexOf(r.Answer), explanation: nice('Explanation', i), picture: driveId(r.Picture) || r.Picture });
        s = 'Approved. Sent to the website';
      } else if (/^Approved/.test(r.Status)) s = r.Status;
    }
    status.push([s]); if (s !== r.Status) changedStatus = true;
  });
  // Written only when something changed, so that it does not disturb you while you type
  if (changedId) sheet.getRange(2, at('ID') + 1, count, 1).setValues(ids);
  if (changedStatus) sheet.getRange(2, at('Status') + 1, count, 1).setValues(status);
  return out;
}

// The website asks for one tab at a time
function doGet(e) {
  const reply = x => ContentService.createTextOutput(JSON.stringify(x)).setMimeType(ContentService.MimeType.JSON), ask = (e && e.parameter) || {};
  const lock = LockService.getScriptLock(); lock.waitLock(30000);
  try {
    if (!ask.tab) return reply({ ok: true, version: 2, ready: Object.keys(TABS).every(t => PropertiesService.getDocumentProperties().getProperty('moved ' + t)), tabs: Object.keys(TABS) });
    if (!TABS[ask.tab]) return reply({ ok: false, error: 'no such tab' });
    const rows = read(ask.tab, true); if (!ask.picture) return reply({ ok: true, rows: rows });
    if (!rows.some(q => q.picture === ask.picture)) return reply({ ok: false, error: 'not an approved picture' });          // only pictures used by an approved question
    const blob = DriveApp.getFileById(ask.picture).getBlob();
    return /^image\//.test(blob.getContentType()) ? reply({ ok: true, type: blob.getContentType(), data: Utilities.base64Encode(blob.getBytes()) }) : reply({ ok: false, error: 'not a picture' });
  } catch (err) { return reply({ ok: false, error: String(err) }); } finally { lock.releaseLock(); }
}
