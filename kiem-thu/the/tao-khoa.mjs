// Sinh giá trị cho Secret THE_KHOA (khóa ký thẻ). Chạy trên máy riêng, dán thẳng vào Cloudflare, KHÔNG lưu vào kho mã, không gửi trong chat.
// node kiem-thu/the/tao-khoa.mjs sktt-2027-01      (mã khóa bắt đầu bằng "thu-" là khóa thử, thẻ tự ghi MẪU)
import { generateKeyPairSync, randomBytes } from 'node:crypto';
import { fileURLToPath } from 'node:url';
export function taoKhoa(ma) {
  if (!/^[A-Za-z0-9_-]{1,32}$/.test(ma || '')) throw new Error('Xin ghi mã khóa, ví dụ sktt-2027-01');
  const { x, d } = generateKeyPairSync('ed25519').privateKey.export({ format: 'jwk' });
  return { hien: ma, ma: randomBytes(32).toString('base64url'), ds: { [ma]: { x, d } } };
}
if (process.argv[1] === fileURLToPath(import.meta.url)) console.log(JSON.stringify(taoKhoa(process.argv[2])));
