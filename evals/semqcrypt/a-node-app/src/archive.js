// Invoices are archived for 10 years (legal requirement) and encrypted for the customer.
const crypto = require('crypto');

const { publicKey, privateKey } = crypto.generateKeyPairSync('ec', { namedCurve: 'prime256v1' });

function sealInvoice(pdfBuffer, customerPublicKey) {
  const ecdh = crypto.createECDH('prime256v1');
  ecdh.generateKeys();
  const secret = ecdh.computeSecret(customerPublicKey);
  const key = crypto.createHash('sha256').update(secret).digest();
  const iv = crypto.randomBytes(12);
  const cipher = crypto.createCipheriv('aes-256-gcm', key, iv);
  const data = Buffer.concat([cipher.update(pdfBuffer), cipher.final()]);
  return { ephemeral: ecdh.getPublicKey(), iv, tag: cipher.getAuthTag(), data };
}

function signReceipt(text) {
  return crypto.sign('sha256', Buffer.from(text), privateKey);
}

module.exports = { sealInvoice, signReceipt, publicKey };
