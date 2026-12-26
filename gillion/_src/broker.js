// Local MQTT-over-WebSocket broker used only by the automated tests.
const aedes = require('aedes')();
const { WebSocketServer, createWebSocketStream } = require('ws');
const wss = new WebSocketServer({ port: Number(process.argv[2] || 8766) });
wss.on('connection', socket => aedes.handle(createWebSocketStream(socket)));
console.log('broker up');
