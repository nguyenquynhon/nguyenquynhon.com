// SKTT CARD SECURITY v1.0 — reference server module, Node.js 20+.
// DO NOT import this module in browser code. The private key belongs on the server.
import { createHash, createPrivateKey, createPublicKey, generateKeyPairSync, randomBytes, sign, verify, timingSafeEqual } from 'node:crypto';

const sha256 = value => createHash('sha256').update(value).digest('hex');
const KINDS = new Set(['STUDENT', 'COMPANION', 'COMMUNITY', 'COACH']);
const THEMES = new Set(['YOGA', 'YHCT', 'COMMUNITY', 'COMPANION', 'COACH']);
const PROGRESS = new Set(['IN_PROGRESS', 'GRADUATED', 'NOT_APPLICABLE']);
const TOKEN_RE = /^[A-Za-z0-9_-]{32}$/;
const DATE_RE = /^\d{4}-\d{2}-\d{2}$/;
const FIELDS = ['schemaVersion','issuer','keyId','cardId','revision','kind','theme','name',
  'programId','programName','startedOn','completedOn','validUntil','graduation','state',
  'issuedAt','tokenHash','avatarDigest'];

export function generateSigningKeys() {
  const { privateKey, publicKey } = generateKeyPairSync('ed25519');
  return {
    privateKey: privateKey.export({type:'pkcs8', format:'pem'}),
    publicKey: publicKey.export({type:'spki', format:'pem'}),
  };
}

export function makeLookupToken() { return randomBytes(24).toString('base64url'); }
export function tokenDigest(token) {
  if (typeof token !== 'string' || !TOKEN_RE.test(token)) throw new Error('Invalid lookup token');
  return sha256(token);
}

function dateOK(s) {
  if (typeof s !== 'string' || !DATE_RE.test(s)) return false;
  const date = new Date(s + 'T00:00:00Z');
  return !Number.isNaN(date.valueOf()) && date.toISOString().slice(0,10) === s;
}
function validate(c) {
  if (!c || c.schemaVersion !== 1 || c.issuer !== 'SKTT-VIET') throw new Error('Invalid issuer/schema');
  if (typeof c.keyId !== 'string' || !/^[A-Za-z0-9_-]{1,32}$/.test(c.keyId)) throw new Error('Invalid key id');
  if (typeof c.cardId !== 'string' || !/^SKTT-(HV|DH|CD|HLV)-[0-9]{6,}$/.test(c.cardId)) throw new Error('Invalid card id');
  if (!Number.isSafeInteger(c.revision) || c.revision < 1) throw new Error('Invalid revision');
  if (!KINDS.has(c.kind) || !THEMES.has(c.theme) || !PROGRESS.has(c.graduation)) throw new Error('Invalid classification');
  const requiredPrefix = {STUDENT:'HV', COMPANION:'DH', COMMUNITY:'CD', COACH:'HLV'}[c.kind];
  if (!c.cardId.startsWith('SKTT-' + requiredPrefix + '-')) throw new Error('Card id kind mismatch');
  if (typeof c.name !== 'string' || !c.name.trim() || c.name.length > 160 || c.name !== c.name.normalize('NFC')) throw new Error('Invalid name');
  for (const k of ['programId','programName']) {
    if (c[k] !== null && (typeof c[k] !== 'string' || !c[k].trim() || c[k].length > 200 || c[k] !== c[k].normalize('NFC'))) throw new Error('Invalid program');
  }
  if (c.kind === 'STUDENT' && (!c.programId || !c.programName || !c.startedOn || c.graduation === 'NOT_APPLICABLE')) throw new Error('Invalid student record');
  if (c.kind !== 'STUDENT' && c.graduation !== 'NOT_APPLICABLE') throw new Error('Non-student graduation must be N/A');
  if (!['ACTIVE','REVOKED'].includes(c.state)) throw new Error('Invalid state');
  if (typeof c.issuedAt !== 'string' || !Number.isFinite(Date.parse(c.issuedAt)) || new Date(c.issuedAt).toISOString() !== c.issuedAt) throw new Error('Invalid issue date; use ISO UTC');
  for (const k of ['startedOn','completedOn','validUntil']) if (c[k] !== null && !dateOK(c[k])) throw new Error('Invalid date: ' + k);
  if ((c.graduation === 'GRADUATED') !== (c.completedOn !== null)) throw new Error('Only confirmed graduates have completion dates');
  if (c.completedOn && (!c.startedOn || c.completedOn < c.startedOn || c.completedOn > c.issuedAt.slice(0,10))) throw new Error('Invalid completion chronology');
  if (c.validUntil && c.startedOn && c.validUntil < c.startedOn) throw new Error('Invalid validity');
  if (c.kind === 'COMPANION' && (!c.startedOn || !c.validUntil)) throw new Error('Companion validity required');
  if (typeof c.tokenHash !== 'string' || !/^[0-9a-f]{64}$/.test(c.tokenHash)) throw new Error('Invalid token digest');
  if (c.avatarDigest !== null && (typeof c.avatarDigest !== 'string' || !/^[0-9a-f]{64}$/.test(c.avatarDigest))) throw new Error('Invalid avatar digest');
  return c;
}

// Fixed field order, no floats or nested objects. Do not change this format in schema v1.
export function canonicalPayload(claims) {
  validate(claims);
  return Buffer.from(JSON.stringify(['SKTT-CARD-SIGNATURE-V1', ...FIELDS.map(k => claims[k])]), 'utf8');
}
export function signRecord(claims, privatePem) {
  const key = createPrivateKey(privatePem);
  if (key.asymmetricKeyType !== 'ed25519') throw new Error('Expected Ed25519 private key');
  return sign(null, canonicalPayload(claims), key).toString('base64url');
}
export function verifyRecord(claims, signature, trustedPublicPem) {
  try {
    if (typeof signature !== 'string' || !/^[A-Za-z0-9_-]{86}$/.test(signature)) return false;
    const key = createPublicKey(trustedPublicPem);
    if (key.asymmetricKeyType !== 'ed25519') return false;
    return verify(null, canonicalPayload(claims), key, Buffer.from(signature,'base64url'));
  } catch { return false; }
}

// This checks the latest trusted database record; callers must never accept a record from a client.
// The public key must come from a trusted key registry by keyId, never from the request.
export function checkLookup({claims, signature, token, trustedPublicPem, today = localDateVN()}) {
  try {
    const expected = tokenDigest(token);
    if (!verifyRecord(claims, signature, trustedPublicPem)) return {state:'INVALID'};
    if (!timingSafeEqual(Buffer.from(expected,'hex'),Buffer.from(claims.tokenHash,'hex'))) return {state:'INVALID'};
    if (!dateOK(today)) return {state:'INVALID'};
    if (claims.state === 'REVOKED') return {state:'REVOKED'};
    if (claims.validUntil && today > claims.validUntil) return {state:'EXPIRED'};
    return {state:'VALID', graduation:claims.graduation};
  } catch { return {state:'INVALID'}; }
}
function localDateVN() {
  const parts = new Intl.DateTimeFormat('en-CA',{timeZone:'Asia/Ho_Chi_Minh',year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date());
  const value = k => parts.find(p=>p.type===k).value;
  return value('year')+'-'+value('month')+'-'+value('day');
}

// These values are NOT secrets or evidence of authenticity. They serve only the visual identity.
export function visualMark(claims) {
  validate(claims);
  const seed = sha256('SKTT-ART-V1:' + claims.cardId + ':' + claims.revision + ':' + claims.tokenHash);
  const shortCode = seed.slice(0,12).toUpperCase().match(/.{4}/g).join('-');
  return {seed, shortCode};
}
export const digestExportBytes = bytes => sha256(bytes);
