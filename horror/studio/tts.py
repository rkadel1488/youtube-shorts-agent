import soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro.onnx','voices.bin'); print([v for v in k.get_voices() if v[0] in 'h' or v.startswith(('am','bf'))])
B,T='hm_omega','hf_alpha'
L=[('help',B,.85,"Help me. Please. Open the door."),('who',B,.95,"Who's in there?"),('guard',B,.85,"It's Bikash. The night guard."),
('no',B,.95,"No. I'm Bikash."),('why',B,.85,"Then why are you out there, and I'm still in here?"),
('madam',B,1.0,"Madam, someone is locked in Room Nine. He has my voice."),
('midnight',T,.9,"Bikash, you walked into Room Nine at midnight. You never came out."),('nobody',T,.85,"And there is nobody in that corridor."),
('only',B,.9,"That's only me."),('turn',B,.85,"It's my turn to go home.")]
for n,v,s,t in L:
    p=k.tokenizer.phonemize(t.replace('Bikash','Bob'),'en-us').replace('bˈɑːb','bɪkˈɑːʃ').replace('bˈɑb','bɪkˈɑːʃ'); print(p); a,sr=k.create(p,voice=v,speed=s,is_phonemes=True); a=a/abs(a).max()*.85; sf.write(f'aud/{n}.wav',a,sr); print(n,round(len(a)/sr,2),round(float(abs(a).max()),2),flush=True)
