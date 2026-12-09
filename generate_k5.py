"""Generate missing, reusable narration files. API credentials never go into the app."""
import argparse, hashlib, json, os, pathlib, time, urllib.request

p=argparse.ArgumentParser()
p.add_argument('--max-clips',type=int,default=20,help='Maximum new clips; zero means all')
p.add_argument('--dry-run',action='store_true')
a=p.parse_args()
if a.max_clips<0:p.error('max-clips must be nonnegative')
# To change narrator, replace the default ID or provide ELEVENLABS_VOICE_ID in the workflow environment.
voice=os.environ.get('ELEVENLABS_VOICE_ID') or 'KawCxeVfqUJwiBiqmHEh'
model=os.environ.get('ELEVENLABS_MODEL_ID') or 'eleven_multilingual_v2'
# Phoneme tags are supported by the English Flash v2 model. Audit pronunciation before classroom use.
phonemes={'@phoneme:a':('æ','a'),'@phoneme:m':('m','m'),'@phoneme:s':('s','s'),'@phoneme:t':('t','t')}
root=pathlib.Path(__file__).resolve().parent
if not (root/'narration-prompts.json').exists():root=root.parent
prompts=json.loads((root/'narration-prompts.json').read_text())
assert isinstance(prompts,list) and all(isinstance(t,str) and t.strip() for t in prompts)
out=root/'audio'/'k5'/'willow'; manifest_path=out/'manifest.json'
old=json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
# Prioritize isolated sounds and corrected number clips when running a limited batch.
def priority(t):return (0 if t.startswith('@phoneme:') else 1 if t in ['One.','Two.','Three.','Four.','Five.'] else 2,t)
requested=sorted(dict.fromkeys(prompts),key=priority)
entries={};missing=[]
for prompt in requested:
    clip_model=model;spoken=prompt
    if prompt.startswith('@phoneme:'):
        ph,label=phonemes[prompt];clip_model='eleven_flash_v2'
        spoken=f'<phoneme alphabet="ipa" ph="{ph}">{label}</phoneme>'
    # Existing ordinary clips retain identical content hashes from V0.16.
    name=hashlib.sha256((voice+'\0'+clip_model+'\0'+spoken).encode()).hexdigest()[:24]+'.mp3'
    entries[prompt]=name
    if not ((out/name).exists() and (out/name).stat().st_size>100):missing.append((prompt,name,clip_model,spoken))
selected=missing if a.max_clips==0 else missing[:a.max_clips]
print(f'{len(missing)} clips missing; this run requests {len(selected)} clips / {sum(len(t) for _,_,_,t in selected)} input characters. Voice: {voice}; narration model: {model}.')
if a.dry_run:raise SystemExit(0)
key=os.environ.get('ELEVENLABS_API_KEY')
if not key:raise SystemExit('Set ELEVENLABS_API_KEY in GitHub repository secrets.')
out.mkdir(parents=True,exist_ok=True)
for i,(prompt,name,clip_model,spoken) in enumerate(selected,1):
    data=json.dumps({'text':spoken,'model_id':clip_model,'voice_settings':{'stability':0.45,'similarity_boost':0.75,'speed':0.93}}).encode()
    req=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128',data=data,headers={'xi-api-key':key,'Content-Type':'application/json','Accept':'audio/mpeg'},method='POST')
    with urllib.request.urlopen(req,timeout=120) as response:
        audio=response.read();content_type=response.headers.get('Content-Type','')
    if len(audio)<100 or not content_type.startswith('audio/'):
        raise RuntimeError(f'Unexpected audio response for clip {i}; stopping.')
    temp=out/(name+'.tmp');temp.write_bytes(audio);temp.replace(out/name);print(f'Saved {i}/{len(selected)}: {prompt}',flush=True);time.sleep(.3)
ready={t:f for t,f in entries.items() if (out/f).exists() and (out/f).stat().st_size>100}
# Avoid mixing narrators during a partial voice change. Keep existing manifest until full new bank is ready.
changed=any(t in old and old[t]!=f for t,f in entries.items())
if len(ready)<len(entries):
    print('Mrs. Willow bank is incomplete; no new manifest is published until all requested clips are ready.')
else:
    tmp=manifest_path.with_suffix('.tmp');tmp.write_text(json.dumps(ready,indent=2,ensure_ascii=False)+'\n');tmp.replace(manifest_path)
print(f'{len(ready)}/{len(entries)} requested clips ready.')
