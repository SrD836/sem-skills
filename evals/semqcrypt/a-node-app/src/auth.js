const jwt = require('jsonwebtoken');
const fs = require('fs');

const privateKey = fs.readFileSync(process.env.JWT_KEY_PATH);
const publicKey = fs.readFileSync(process.env.JWT_PUB_PATH);

function issueToken(user) {
  return jwt.sign({ sub: user.id, role: user.role }, privateKey, { algorithm: 'RS256', expiresIn: '15m' });
}

function verifyToken(token) {
  return jwt.verify(token, publicKey, { algorithms: ['RS256'] });
}

module.exports = { issueToken, verifyToken };
