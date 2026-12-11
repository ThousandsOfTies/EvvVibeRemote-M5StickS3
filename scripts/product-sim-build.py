"""Build the shared SDK-path simulator and package a GAR host-process artifact."""
import argparse, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--evv',action='store_true',help='Use the isolated Embedded Workbench simulation output')
    args=parser.parse_args()
    from setup_remote import prepare_dependencies, RUNTIME
    prepare_dependencies()
    command=[sys.executable,str(ROOT/'scripts/build.py')]
    if os.name=='nt':
        command+=['--wsl',os.environ.get('GAR_WSL_DISTRO','Ubuntu-26.04')]
    elif not args.evv or not shutil.which('emcc'):
        command.append('--bootstrap')
    subprocess.run(command,check=True)
    out=ROOT/('artifacts/evv/simulation' if args.evv else 'artifacts/from-codespace')
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        bundle=Path(tmp)/'bundle';host=bundle/'files/host';host.mkdir(parents=True)
        for name in ('index.html','adapter.mjs','style.css','host-server.cjs','host-controller.cjs'):
            shutil.copyfile(ROOT/'simulation'/name,host/name)
        shutil.copyfile(ROOT/'scripts/voice_receiver.cjs',host/'voice_receiver.cjs')
        shutil.copyfile(RUNTIME/'deviceBridge.cjs',host/'device_bridge.cjs')
        shutil.copyfile(ROOT/'sources/gar-tools/transports/ble-uart/host/node-byte-port.cjs',host/'sdk-byte-port.cjs')
        shutil.copyfile(ROOT/'scripts/ima_adpcm.cjs',host/'ima_adpcm.cjs')
        for name in ('speech_recognizer.cjs','speech_recognizer.py'):
            shutil.copyfile(ROOT/'scripts'/name,host/name)
        shutil.copytree(ROOT/'simulation/runtime',host/'runtime')
        shutil.copytree(ROOT/'sources/gar-tools/web-simulator/components',host/'gar-components',ignore=shutil.ignore_patterns('__pycache__'))
        runtime_args=['--voice-test'] if args.evv else ['--product-root',str(ROOT)]
        descriptor={'schema_version':1,'executable':'node','entrypoint':'host-server.cjs','args':['--port','8774',*runtime_args],'health_url':'http://127.0.0.1:8774/health','panel_url':'http://127.0.0.1:8774/'}
        (host/'host-process.json').write_text(json.dumps(descriptor))
        (bundle/'artifact.json').write_text(json.dumps({'name':'GarVibeRemote-M5StickS3','target':'esp32','entrypoint':'host-server.cjs','deploy':{'app':{'files':[{'src':'files/host','dest':'.'}]}}}))
        if out.exists():out.rename(Path(tmp)/'previous')
        bundle.rename(out)
    print(out)
