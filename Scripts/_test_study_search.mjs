import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
const require = createRequire(import.meta.url);
const S = require('../Assets/reader/search.js');
const R = require('../Assets/reader/reader-features.js');

assert.deepEqual(S.terms('time TIME "duration of activity"'), ['time','duration of activity']);
assert.throws(() => S.terms('"unfinished'), /Close the quotation/);
assert.throws(() => S.terms('x'.repeat(201)), /200/);
assert.deepEqual(S.terms(' "" '), []);
assert.deepEqual(S.match('Time is timeless; time.',S.terms('time')), [[0,4],[18,22]]);
assert.deepEqual(S.match('duration\n  of activity',S.terms('"duration of activity"')), [[0,22]]);
assert.deepEqual(S.match('jīvan and satta',S.terms('jivan satta')), [[0,5],[10,15]]);
assert.deepEqual(S.match('jīvan alone',S.terms('jivan satta')), []);
assert.deepEqual(S.match('cafe\u0301',S.terms('café')), [[0,5]]);
assert.equal(S.fold('ज्ञान जीवन शिव शव'), 'ज्ञान जीवन शिव शव');
assert.deepEqual(S.match('शिव शव',S.terms('शव')), [[4,6]]);
assert.deepEqual(S.match('ज्ञान अज्ञान',S.terms('ज्ञान')), [[0,5]]);
assert.deepEqual(S.match('x [a+b] x',S.terms('[a+b]')), [[2,7]]);
assert.deepEqual(S.match('time duration',S.terms('time "time duration"')), [[0,13]]);
assert.equal(S.search([{id:'one',text:'Time passes.'},{id:'two',text:'A duration.'}],S.terms('time duration')).length,0);
assert.match(S.excerpt('x'.repeat(400) + ' time',[[401,405]]), /^…/);
const link = new URL(S.passageURL('/Applications/A/A.html?old=1',{id:'reader-p-one',heading:'section'},'"time"','12345678901234567890'));
assert.equal(link.origin,'https://analyticmadhyasthdarshan.org');
assert.equal(link.hash,'#reader-p-one');
assert.equal(link.searchParams.get('find'),'"time"');
assert.equal(link.searchParams.get('pv'),'1234567890123456');
assert.equal(link.searchParams.get('old'),null);
for (const url of ['https://evil.example/Studies/A/A.html','//evil.example/Studies/A/A.html','javascript:alert(1)','/Studies/../private.html']) {
  assert.throws(() => S.passageURL(url,{id:'passage'}));
}
assert.equal(R.safeURL('javascript:alert(1)','https://example.org'),null);
assert.equal(R.safeURL('data:text/html,hi','https://example.org'),null);
assert.equal(R.safeURL('../source.pdf#page=7','https://example.org/Studies/A/A.html'),'https://example.org/Studies/source.pdf#page=7');
assert.equal(R.cited('MVD, pp. 3–7','MVD'),true);
assert.equal(R.cited('AMVD, p. 4','MVD'),false);
assert.equal(R.cited('(A+B, p. 4)','A+B'),true);
assert.equal(S.rankHit({title:'Time'},{section:'Introduction',heading:''},[[0,4]],S.terms('time')), 5);
assert.ok(S.rankHit({title:'Law'},{section:'Duration of activity',heading:''},[[0,8]],S.terms('"duration of activity"')) >
  S.rankHit({title:'Duration of activity'},{section:'Introduction',heading:''},[[0,8]],S.terms('"duration of activity"')));
assert.equal(S.studyGroup('/Studies/The-Ontology-of-Coexistence/Presenters-Companion-Ontology-of-Existence.html'),
  'Studies/The-Ontology-of-Coexistence');

// British and American spellings find each other, in both directions and inside phrases.
for (const [british,american] of [['realisation','realization'],['organisations','organizations'],['recognised','recognized'],
  ['analyse','analyze'],['behaviour','behavior'],['labour','labor'],['centre','center'],['centred','centered'],['defence','defense'],
  ['practising','practicing'],['modelling','modeling'],['fulfilment','fulfillment'],['fulfils','fulfills'],['judgement','judgment'],
  ['programme','program'],['catalogue','catalog'],['artefacts','artifacts'],['sceptical','skeptical'],['ageing','aging'],
  ['human behaviour','human behavior'],['self-realisation','self-realization']]) {
  assert.deepEqual(S.match(`The ${british}.`,S.terms(`"${american}"`)), [[4,4 + british.length]], `${american} should find ${british}`);
  assert.deepEqual(S.match(`The ${american}.`,S.terms(`"${british}"`)), [[4,4 + american.length]], `${british} should find ${american}`);
}
for (const [one,other] of [['four','for'],['our','or'],['hour','hor'],['fourth','forth'],['filling','filing'],['all','al'],['size','sise'],
  ['will','wil'],['here','heer'],['analysis','analyzis'],['once','onse']]) {
  assert.deepEqual(S.spellings(one), [one], `${one} has one spelling`);
  assert.deepEqual(S.match(other,S.terms(one)), []);
}
assert.equal(S.spellings('organised centre behaviour').length, 8);
assert.ok(S.spellings(Array(20).fill('realise').join(' ')).length <= 16);
assert.deepEqual(S.match('ज्ञान realisation',S.terms('ज्ञान realization')), [[0,5],[6,17]]);

// Studies are ordered by relevance, not by folder name or size.
const doc = (slug,title,kind = 'study',file = slug) => ({ url:`/Studies/${slug}/${file}.html`,title,kind });
const hit = (d,text,section = 'Introduction',groupTitle = d.title) => ({ doc:d,groupTitle,passage:{ section,heading:'',text },hits:S.match(text,S.terms('time')) });
const order = (hits,sizes) => S.rankStudies(hits,new Map(Object.entries(sizes)),S.terms('time'));
const long = doc('A-Long-Study','A Long Study'), named = doc('Nature-Of-Time','Nature of Time'), brief = doc('Brief','Brief');
assert.deepEqual(order([...Array(9).fill(hit(long,'time')),hit(named,'time')],{ 'Studies/A-Long-Study':600,'Studies/Nature-Of-Time':130 })
  .map(group => group.key), ['Studies/Nature-Of-Time','Studies/A-Long-Study']);
assert.deepEqual(order([...Array(9).fill(hit(long,'time')),...Array(8).fill(hit(brief,'time'))],{ 'Studies/A-Long-Study':600,'Studies/Brief':20 })
  .map(group => group.key), ['Studies/Brief','Studies/A-Long-Study']);
const note = doc('Nature-Of-Time','A Note on Time','companion','Note'), about = hit(note,'time','What time is','Nature of Time');
const [one] = order([hit(note,'time one','Introduction','Nature of Time'),hit(named,'time two'),hit(named,'time three'),about],{ 'Studies/Nature-Of-Time':130 });
assert.equal(one.title,'Nature of Time');
assert.deepEqual(one.hits.map(h => h.passage.text), ['time','time two','time three','time one']);
assert.deepEqual(order([hit(named,'time time','9. References'),hit(named,'time')],{ 'Studies/Nature-Of-Time':130 })[0].hits
  .map(h => h.passage.section), ['Introduction','9. References']);
assert.deepEqual(S.rankStudies([],new Map(),S.terms('time')), []);
console.log('Passage query, Unicode offsets and source URL checks passed');
