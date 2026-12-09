"""Generate missing static K5 Soft clips. No credentials are written to disk."""
import argparse, hashlib, json, os, pathlib, time, urllib.request

p=argparse.ArgumentParser()
p.add_argument('--max-clips',type=int,default=20,help='Maximum new clips; zero means all')
p.add_argument('--dry-run',action='store_true')
a=p.parse_args()
if a.max_clips<0: p.error('max-clips must be nonnegative')
voice='Je3Z8Ghzq25jdLnruaWg'
model=os.environ.get('ELEVENLABS_MODEL_ID') or 'eleven_multilingual_v2'
root=pathlib.Path(__file__).resolve().parents[1]
prompts=json.loads((root/'narration-prompts.json').read_text())
assert isinstance(prompts,list) and all(isinstance(t,str) and t.strip() for t in prompts)
out=root/'audio'/'k5'; manifest_path=out/'manifest.json'
manifest=json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
missing=[]
for prompt in dict.fromkeys(prompts):
    name=hashlib.sha256((voice+'\0'+model+'\0'+prompt).encode()).hexdigest()[:24]+'.mp3'
    if (out/name).exists() and (out/name).stat().st_size>100:
        manifest[prompt]=name
    else: missing.append((prompt,name))
selected=missing if a.max_clips==0 else missing[:a.max_clips]
print(f'{len(missing)} clips missing; this run requests {len(selected)} clips / {sum(len(t) for t,_ in selected)} text characters. Model: {model}.')
if a.dry_run: raise SystemExit(0)
key=os.environ.get('ELEVENLABS_API_KEY')
if not key: raise SystemExit('Set ELEVENLABS_API_KEY in GitHub repository secrets.')
out.mkdir(parents=True,exist_ok=True)
def save_manifest():
    tmp=manifest_path.with_suffix('.tmp'); tmp.write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n'); tmp.replace(manifest_path)
for i,(prompt,name) in enumerate(selected,1):
    data=json.dumps({'text':prompt,'model_id':model,'voice_settings':{'stability':0.45,'similarity_boost':0.75,'speed':0.93}}).encode()
    req=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128',data=data,headers={'xi-api-key':key,'Content-Type':'application/json','Accept':'audio/mpeg'},method='POST')
    # Avoid automatic retries to prevent accidental duplicate paid requests.
    with urllib.request.urlopen(req,timeout=120) as response:
        audio=response.read(); content_type=response.headers.get('Content-Type','')
    if len(audio)<100 or not content_type.startswith('audio/'):
        raise RuntimeError(f'Unexpected audio response for clip {i}; stopping.')
    temp=out/(name+'.tmp');temp.write_bytes(audio);temp.replace(out/name)
    manifest[prompt]=name;save_manifest();print(f'Saved {i}/{len(selected)}',flush=True)
    time.sleep(.3)
save_manifest()
