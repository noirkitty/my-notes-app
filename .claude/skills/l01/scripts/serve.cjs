// Node fallback for computers without Python. Run from the project folder.
const http = require('http');
const fs = require('fs');
const page = 'my-notes.html';
const port = Number(process.argv[2] ?? 8000);
const host = '127.0.0.1';

if (!Number.isInteger(port) || port < 1024 || port > 65535) throw Error('Invalid port');
if (!fs.lstatSync(page).isFile()) throw Error('Expected a regular my-notes.html');

http.createServer((req, res) => {
  if (req.headers.host !== host + ':' + port) return res.writeHead(400).end();
  if (!['GET', 'HEAD'].includes(req.method)) return res.writeHead(405).end();
  if (req.url !== '/' + page) return res.writeHead(404).end();
  let body;
  try {
    if (!fs.lstatSync(page).isFile()) return res.writeHead(404).end();
    body = fs.readFileSync(page);
  } catch {
    return res.writeHead(404).end();
  }
  res.writeHead(200, {
    'Content-Type': 'text/html; charset=utf-8',
    'Content-Length': body.length,
    'Cache-Control': 'no-store',
  });
  res.end(req.method === 'HEAD' ? undefined : body);
}).listen(port, host, () => console.log('http://' + host + ':' + port + '/' + page));
