'use strict';
const assert = require('node:assert/strict');
const { performance } = require('node:perf_hooks');
const { Worker } = require('node:worker_threads');
const http = require('node:http');

function busy(ms) {
  const end = performance.now() + ms;
  while (performance.now() < end) { /* bounded synthetic CPU work */ }
}
function offload(ms) {
  return new Promise((resolve, reject) => {
    const worker = new Worker(`const {parentPort,workerData}=require('node:worker_threads'); const {performance}=require('node:perf_hooks'); const end=performance.now()+workerData; while(performance.now()<end){}; parentPort.postMessage('done');`, {eval:true, workerData:ms});
    const timer = setTimeout(() => { worker.terminate(); reject(Error('worker timeout')); }, 5000);
    worker.once('message', value => { clearTimeout(timer); resolve(value); });
    worker.once('error', error => { clearTimeout(timer); reject(error); });
    worker.once('exit', code => { clearTimeout(timer); if (code !== 0) reject(Error('worker exit ' + code)); });
  });
}
async function main() {
  let mode = 'blocking';
  let started;
  const server = http.createServer(async (req, res) => {
    if (req.url !== '/work') { res.writeHead(404).end(); return; }
    started();
    try {
      if (mode === 'blocking') busy(100); else await offload(100);
      res.end('done');
    } catch { res.writeHead(500).end('failed'); }
  });
  await new Promise((resolve,reject)=> { server.once('error',reject); server.listen(0,'127.0.0.1',resolve); });
  try {
    const url = `http://127.0.0.1:${server.address().port}/work`;
    const measure = async next => {
      mode = next;
      const seen = new Promise(resolve => { started = resolve; });
      const request = fetch(url, {signal:AbortSignal.timeout(5000)});
      await seen;
      // The timer is armed before dispatch work using the server start callback below.
      const response = await request;
      assert.equal(response.status,200);
      assert.equal(await response.text(),'done');
    };
    // Compare same bounded work through actual HTTP handler. Record main-loop timer
    // gaps, not a throughput guarantee. Never assert a speedup from noisy timing.
    const samples = {};
    for (const variant of ['blocking','worker']) {
      let gaps = [], last = performance.now();
      const timer = setInterval(() => {const now=performance.now(); gaps.push(now-last); last=now;},5);
      try { await measure(variant); await new Promise(resolve=>setTimeout(resolve,25)); }
      finally { clearInterval(timer); }
      assert.ok(gaps.length > 0);
      samples[variant] = {max_timer_gap_ms:Math.max(...gaps), samples:gaps.length};
    }
    console.log('R04_TARGET '+JSON.stringify({case:'BE-08',node:process.version,work_ms:100,actual_http:true,samples,scope:'single bounded synthetic request per mode, timer-gap observations only; no throughput claim'}));
  } finally { await new Promise(resolve=>server.close(resolve)); }
}
main().catch(error=>{console.error(error);process.exitCode=1;});
