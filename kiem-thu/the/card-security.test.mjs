import { test } from 'node:test';
import assert from 'node:assert/strict';
import { generateSigningKeys,makeLookupToken,tokenDigest,canonicalPayload,signRecord,verifyRecord,checkLookup,visualMark,digestExportBytes } from './card-security.mjs';

const keys = generateSigningKeys(); // ephemeral test keys, never production keys
const token = makeLookupToken();
const graduate = {
  schemaVersion:1, issuer:'SKTT-VIET',keyId:'test-key',cardId:'SKTT-HV-000128',revision:2,
  kind:'STUDENT',theme:'YOGA',name:'NGUYỄN MINH AN',programId:'demo-yoga-100h',
  programName:'YOGA TRỊ LIỆU 100H',startedOn:'2026-07-01',completedOn:'2026-12-26',
  validUntil:null,graduation:'GRADUATED',state:'ACTIVE',issuedAt:'2027-01-02T12:00:00.000Z',
  tokenHash:tokenDigest(token),avatarDigest:null
};
const signature = signRecord(graduate, keys.privateKey);
const check = (claims=graduate,sig=signature,tok=token)=>checkLookup({claims,signature:sig,token:tok,trustedPublicPem:keys.publicKey,today:'2027-01-02'});
test('valid signature and token resolve to graduate',()=>assert.deepEqual(check(),{state:'VALID',graduation:'GRADUATED'}));
test('changing name, program, date, avatar or theme invalidates signature',()=>{
  for(const patch of [
    {name:'NGUYỄN VĂN A'},{programName:'YOGA 200H'},{completedOn:'2026-12-25'},
    {avatarDigest:'a'.repeat(64)},{theme:'YHCT'},{revision:3},{keyId:'other'},{issuer:'OTHER'}
  ]) assert.equal(verifyRecord({...graduate,...patch},signature,keys.publicKey),false);
});
test('another lookup token is rejected',()=>assert.equal(check(graduate,signature,makeLookupToken()).state,'INVALID'));
test('untrusted key cannot validate',()=>assert.equal(verifyRecord(graduate,signature,generateSigningKeys().publicKey),false));
test('in-progress student cannot have completion date',()=>assert.throws(()=>canonicalPayload({...graduate,graduation:'IN_PROGRESS'})));
test('graduate must have a valid completion date',()=>assert.throws(()=>canonicalPayload({...graduate,completedOn:null})));
test('in-progress student returns IN_PROGRESS',()=>{
  const c={...graduate,revision:1,graduation:'IN_PROGRESS',completedOn:null};
  assert.deepEqual(check(c,signRecord(c,keys.privateKey)),{state:'VALID',graduation:'IN_PROGRESS'});
});
test('revoked latest record is not valid',()=>{
  const c={...graduate,revision:3,state:'REVOKED'};
  assert.equal(check(c,signRecord(c,keys.privateKey)).state,'REVOKED');
});
test('expired companion card is not valid',()=>{
  const c={...graduate,cardId:'SKTT-DH-000129',kind:'COMPANION',theme:'COMPANION',programId:null,programName:null,
    graduation:'NOT_APPLICABLE',completedOn:null,validUntil:'2026-12-31'};
  assert.equal(check(c,signRecord(c,keys.privateKey)).state,'EXPIRED');
});
test('visual mark stable, different between revisions',()=>{
  assert.deepEqual(visualMark(graduate),visualMark(graduate));
  assert.notEqual(visualMark(graduate).shortCode,visualMark({...graduate,revision:3}).shortCode);
});
test('exact-byte digest changes when export bytes change',()=>{
  assert.notEqual(digestExportBytes(Buffer.from('one')),digestExportBytes(Buffer.from('two')));
});
test('canonical signature independent of object property order',()=>{
  const c=Object.fromEntries(Object.entries(graduate).reverse());
  assert.equal(verifyRecord(c,signature,keys.publicKey),true);
});
