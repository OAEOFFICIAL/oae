/**
 * OAE Questions: turns this Google Sheet into the question database for the OAE website.
 *
 * First time: choose "setup" at the top, press Run, and allow it.
 * Then:       Deploy > New deployment > Web app > Execute as: Me > Who has access: Anyone.
 *
 * Only questions you mark "Yes" can leave this Sheet.
 */
const EXAMS = ['JAMB', 'JAMB novel', 'WAEC', 'NECO', 'GCE', 'NABTEB', 'Post-UTME'];
const PAPERS = ['WAEC', 'NECO', 'GCE', 'NABTEB'];
const SUBJECTS = ['English', 'Mathematics', 'Physics', 'Chemistry', 'Biology', 'Economics', 'Accounting', 'Government', 'Literature', 'CRS', 'IRS', 'Geography',
  'History', 'Agricultural Science', 'Further Mathematics', 'Commerce', 'French', 'Yoruba', 'Igbo', 'Hausa', 'Music', 'Fine Arts', 'Arabic', 'Home Economics',
  'Physical Health Education', 'General Paper'];
const SCHOOLS = ['UNILAG', 'OAU', 'UI', 'UNILORIN', 'UNN', 'ABU', 'UNIBEN', 'FUNAAB', 'FUTA', 'LASU', 'UNIPORT', 'BUK', 'UNIUYO', 'UNICAL', 'FUTO', 'OOU', 'AAUA', 'EKSU',
  'DELSU', 'RSU', 'UNIABUJA', 'NDU', 'UNIOSUN', 'UNIZIK', 'MOUAU', 'KASU', 'LAUTECH', 'TASUED', 'KSU', 'UNIMAID', 'UNIJOS', 'FUTMINNA', 'ATBU'];

// The last two columns are hidden. The Sheet uses them to remember each question.
const TABS = {
  Objective: ['Approved?', 'Status', 'Exam', 'Subject', 'Year', 'Question', 'A', 'B', 'C', 'D', 'Answer', 'Explanation', 'Topic', 'School', 'Passage', 'Picture', 'Level', 'ID', 'Check'],
  Theory: ['Approved?', 'Status', 'Exam', 'Subject', 'Year', 'Question', 'Model answer', 'Marks', 'Topic', 'ID', 'Check']
};
const WIDTHS = { Status: 230, Question: 380, 'Model answer': 420, Explanation: 300, Passage: 260, Picture: 200, Subject: 150, Topic: 150, A: 150, B: 150, C: 150, D: 150 };
const ROWS = 3000;

function onOpen() {
  SpreadsheetApp.getUi().createMenu('OAE').addItem('Check all questions', 'checkAll').addToUi();
}

/* ---------- making the Sheet ---------- */
function setup() {
  const book = SpreadsheetApp.getActiveSpreadsheet();
  Object.keys(TABS).forEach(name => {
    const heads = TABS[name], sheet = book.getSheetByName(name) || book.insertSheet(name), at = h => heads.indexOf(h) + 1;
    if (sheet.getMaxColumns() < heads.length) sheet.insertColumnsAfter(sheet.getMaxColumns(), heads.length - sheet.getMaxColumns());
    if (sheet.getMaxRows() < ROWS) sheet.insertRowsAfter(sheet.getMaxRows(), ROWS - sheet.getMaxRows());
    // Plain text, so that 1/2 stays 1/2 and does not become a date
    sheet.getRange(1, 1, ROWS, heads.length).setNumberFormat('@').setWrap(true).setVerticalAlignment('top');
    sheet.getRange(1, 1, 1, heads.length).setValues([heads]).setFontWeight('bold').setBackground('#0b4a2d').setFontColor('#ffffff');
    sheet.setFrozenRows(1);
    heads.forEach((h, i) => sheet.setColumnWidth(i + 1, WIDTHS[h] || 95));
    const list = (h, values, strict) => { if (at(h)) sheet.getRange(2, at(h), ROWS - 1, 1).setDataValidation(SpreadsheetApp.newDataValidation().requireValueInList(values, true).setAllowInvalid(!strict).build()); };
    list('Approved?', ['Yes', 'No'], true); list('Exam', name === 'Theory' ? PAPERS : EXAMS, true); list('Subject', SUBJECTS, true);
    list('Answer', ['A', 'B', 'C', 'D'], true); list('Level', ['Easy', 'Medium', 'Hard'], true); list('School', SCHOOLS, true);
    sheet.getRange(2, at('Status'), ROWS - 1, 1).setFontColor('#55605a');
    sheet.hideColumns(at('ID'), 2);
    // Only the owner can approve
    sheet.getProtections(SpreadsheetApp.ProtectionType.RANGE).forEach(p => p.remove());
    ['Approved?', 'Check'].forEach(h => { const p = sheet.getRange(1, at(h), ROWS, 1).protect().setDescription('Only the owner can approve'); p.removeEditors(p.getEditors()); if (p.canDomainEdit()) p.setDomainEdit(false); });
  });
  guide(book);
  ['Sheet1', 'Sheet 1'].forEach(n => { const s = book.getSheetByName(n); if (s && s.getLastRow() === 0) book.deleteSheet(s); });
  book.setActiveSheet(book.getSheetByName('Objective'));
}

function guide(book) {
  const sheet = book.getSheetByName('How to use') || book.insertSheet('How to use'), lines = [
    ['How to add questions'],
    ['1. Use the Objective tab for questions with options. Use the Theory tab for theory questions.'],
    ['2. Type one question on each row. Fill Exam, Subject, Question, the options, Answer and Explanation.'],
    ['3. Look at the Status column. It tells you if something is missing.'],
    ['4. The owner chooses Yes under Approved. The website picks up approved questions about every hour.'],
    [''],
    ['Year: needed for WAEC, NECO, GCE and NABTEB objective questions. A year opens on the website when it has 10 objective or 3 theory questions.'],
    ['JAMB novel: choose JAMB novel under Exam. The novel test opens when there are 10 questions.'],
    ['School: only for Post-UTME.'],
    ['Passage: type the passage on the first question. On the next questions from the same passage, type the word: same'],
    ['Underlined words: underline them here the normal way. Do it before you approve.'],
    ['Picture: upload the picture to Google Drive with the OAE Gmail, copy its link and paste it here.'],
    ['Topic for English: Comprehension, Synonyms, Antonyms, Sentence interpretation, Basic grammar, Vowels, Consonants, Rhymes, Word stress or Emphatic stress.'],
    ['To correct a question: change it here. If someone else changes an approved question, the owner must choose Yes again.']];
  sheet.clear(); sheet.getRange(1, 1, lines.length, 1).setValues(lines).setWrap(true); sheet.setColumnWidth(1, 760); sheet.getRange(1, 1).setFontWeight('bold').setFontSize(14);
}

/* ---------- checking a row ---------- */
function toRow(heads, values) { const r = {}; heads.forEach((h, i) => { r[h] = String(values[i] == null ? '' : values[i]).trim(); }); return r; }
function isEmpty(r) { return !['Question', 'A', 'B', 'Model answer', 'Passage'].some(h => r[h]); }
function driveId(link) { const m = String(link).match(/(?:\/d\/|[?&]id=)([\w-]{20,})/); return m ? m[1] : ''; }

function problem(tab, r) {
  const novel = r.Exam === 'JAMB novel', options = ['A', 'B', 'C', 'D'].map(k => r[k]);
  if (!r.Exam) return 'choose the exam';
  if (!r.Subject && !novel) return 'choose the subject';
  if (!r.Question) return 'type the question';
  if (r.Year && !/^(19|20)\d\d$/.test(r.Year)) return 'write the year like 2024';
  if (tab === 'Theory') return r['Model answer'] ? '' : 'type the model answer';
  if (PAPERS.indexOf(r.Exam) >= 0 && !r.Year) return 'write the year of this ' + r.Exam + ' paper';
  if (r.Exam === 'Post-UTME' && !r.School) return 'choose the school';
  if (options.some(o => !o)) return 'fill options A, B, C and D';
  if (options.some((o, i) => options.indexOf(o) !== i)) return 'two options are the same';
  if (!/^[A-D]$/.test(r.Answer)) return 'choose the correct answer';
  if (/cloze/i.test(r.Topic)) return 'cloze passages cannot be added here yet';
  if (/^comprehension$/i.test(r.Topic) && !r.Passage) return 'add the passage, or type: same';
  if (r.Picture && !driveId(r.Picture)) return 'paste a Google Drive link for the picture';
  return '';
}
// A short fingerprint of what the owner approved
function fingerprint(tab, r) {
  const text = TABS[tab].filter(h => ['Approved?', 'Status', 'ID', 'Check'].indexOf(h) < 0).map(h => r[h]).join('\u0001');
  return Utilities.base64Encode(Utilities.computeDigest(Utilities.DigestAlgorithm.MD5, text, Utilities.Charset.UTF_8));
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
  const sheet = e.range.getSheet(), tab = sheet.getName(), heads = TABS[tab]; if (!heads) return;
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

function checkAll() {
  Object.keys(TABS).forEach(tab => { read(tab, false); });
  SpreadsheetApp.getActiveSpreadsheet().toast('All questions are checked. Look at the Status column.');
}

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
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(tab), heads = TABS[tab], count = sheet.getLastRow() - 1, out = []; if (count < 1) return out;
  const range = sheet.getRange(2, 1, count, heads.length), values = range.getDisplayValues(), at = h => heads.indexOf(h);
  const rich = {}; ['Question', 'A', 'B', 'C', 'D', 'Passage'].filter(h => at(h) >= 0).forEach(h => { rich[h] = sheet.getRange(2, at(h) + 1, count, 1).getRichTextValues(); });
  const used = {}, ids = [], status = []; let passage = '';
  values.forEach((v, i) => {
    const r = toRow(heads, v), nice = h => styled(rich[h] && rich[h][i][0], v[at(h)]);
    if (!isEmpty(r) && (!r.ID || used[r.ID])) r.ID = newId();          // a copied row gets its own ID
    used[r.ID] = 1; ids.push([r.ID]);
    let s = statusOf(tab, r), own = '';
    if (r.Passage) { if (/^same\.?$/i.test(r.Passage)) { own = passage; if (!passage && s) s = 'Fix: there is no passage above this one'; } else own = passage = nice('Passage'); }
    if (sending && s.indexOf('Approved') === 0) {
      out.push(tab === 'Theory'
        ? { id: r.ID, exam: r.Exam, subject: r.Subject, year: r.Year, topic: r.Topic, marks: r.Marks, question: v[at('Question')].trim(), answer: v[at('Model answer')].trim() }
        : { id: r.ID, exam: r.Exam, subject: r.Subject, year: r.Year, school: r.School, topic: r.Topic, level: r.Level.toLowerCase(), passage: own, question: nice('Question'),
          options: ['A', 'B', 'C', 'D'].map(nice), answer: 'ABCD'.indexOf(r.Answer), explanation: v[at('Explanation')].trim(), picture: driveId(r.Picture) });
      s = 'Approved. Sent to the website';
    }
    status.push([s]);
  });
  sheet.getRange(2, at('ID') + 1, count, 1).setValues(ids); sheet.getRange(2, at('Status') + 1, count, 1).setValues(status);
  return out;
}

function doGet(e) {
  const reply = x => ContentService.createTextOutput(JSON.stringify(x)).setMimeType(ContentService.MimeType.JSON);
  const lock = LockService.getScriptLock(); lock.waitLock(30000);
  try {
    const objective = read('Objective', true), want = e && e.parameter && e.parameter.picture;
    if (want) {                                                         // only pictures used by an approved question
      if (!objective.some(q => q.picture === want)) return reply({ ok: false, error: 'not an approved picture' });
      const blob = DriveApp.getFileById(want).getBlob();
      return /^image\//.test(blob.getContentType()) ? reply({ ok: true, type: blob.getContentType(), data: Utilities.base64Encode(blob.getBytes()) }) : reply({ ok: false, error: 'not a picture' });
    }
    return reply({ ok: true, objective: objective, theory: read('Theory', true) });
  } catch (err) { return reply({ ok: false, error: String(err) }); } finally { lock.releaseLock(); }
}
