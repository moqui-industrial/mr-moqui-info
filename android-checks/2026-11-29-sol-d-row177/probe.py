import json, sys, urllib.request
import websocket

port = int(sys.argv[1])
pages = json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json/list'))
page = next(p for p in pages if p['type'] == 'page')
socket = websocket.create_connection(page['webSocketDebuggerUrl'], suppress_origin=True, timeout=12)
expression = r"""
(async () => {
    async function gather(options, kind) {
        const pc = new RTCPeerConnection(options);
        const events = [];
        const states = [];
        const finished = new Promise(resolve => {
            pc.onicecandidate = event => {
                const c = event.candidate;
                events.push(c ? {type: c.type, protocol: c.protocol, mdns: (c.address || '').endsWith('.local')} : null);
                if (!c) resolve();
            };
        });
        pc.onicegatheringstatechange = () => states.push(pc.iceGatheringState);
        pc.onicecandidateerror = event => events.push({code: event.errorCode, text: event.errorText});
        try {
            if (kind === 'data') pc.createDataChannel('probe');
            else pc.addTransceiver('audio');
            await pc.setLocalDescription(await pc.createOffer());
            await Promise.race([finished, new Promise(resolve => setTimeout(resolve, 7000))]);
            return {options, kind, state: pc.iceGatheringState, events, states};
        } catch (error) {
            return {options, kind, error: String(error)};
        } finally {
            pc.close();
        }
    }
    const probes = await Promise.all([
        gather({iceServers: []}, 'audio'),
        gather({iceServers: [], iceCandidatePoolSize: 1}, 'audio'),
        gather({iceServers: []}, 'data')
    ]);
    return {host: location.hostname, userAgent: navigator.userAgent, secure: isSecureContext,
        transform: typeof RTCRtpScriptTransform, probes};
})()
"""
socket.send(json.dumps(dict(id=1, method='Runtime.evaluate',
                            params=dict(expression=expression, awaitPromise=True, returnByValue=True))))
while True:
    response = json.loads(socket.recv())
    if response.get('id') == 1:
        print(json.dumps(response, indent=2))
        break
