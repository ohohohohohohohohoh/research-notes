"""Original three-track sound experiment. Needs only NumPy. Writes a listening
file plus exact mono stems and a clean three-band mix for each of two phrases.
The decoder takes just the 16-bit mixed WAV and the public pilot constants.
Any pair of source tracks has the same multiset of 25 aligned grains per beat.
This is a data-sonification exercise, not a confidentiality mechanism.
"""
import hashlib,math,random,json,wave
from pathlib import Path
from itertools import combinations,product
from collections import Counter
import numpy as np
root=Path(__file__).resolve().parents[1]
D=root/'data'; O=root/'output'/'sound'
fs=48000; N=1152; L=N*25
notes={'A':[0,1,2,4,3,2,1,0], 'B':[3,1,0,2,1,3,2,4]}
keys=[62,66,69,71,74]
slots=[6,17,28]
phase=[0.0,0.71,2.02]
amp=.145
def write(path,x):
    if x.dtype==np.int16:
        y=x
    else:
        assert np.max(np.abs(x))<.99
        y=np.rint(x*32767).astype('<i2')
    with wave.open(str(path),'wb') as f:
        f.setnchannels(1);f.setsampwidth(2);f.setframerate(fs);f.writeframes(y.tobytes())
def read(path):
    with wave.open(str(path),'rb') as f:
        assert f.getframerate()==fs and f.getnchannels()==1 and f.getsampwidth()==2
        return np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').astype('f8')/32767
def make(notes,seed):
    r=random.Random(seed)
    orders=[]
    for s in notes:
        words=[(a,b,(s-a-b)%5) for a,b in product(range(5),repeat=2)]
        r.shuffle(words);orders.extend(words)
    idx=np.array(orders).T
    t=np.arange(N)*2*np.pi/N
    tone=[amp*(1-np.cos(t))/2*np.sin(np.outer(slots[j]+2*row,t)+phase[j]) for j,row in enumerate(idx)]
    return np.stack(tone).reshape(3,-1)
def decode(path):
    sig=read(path)
    assert len(sig)%L==0
    spec=np.abs(np.fft.rfft(sig.reshape(-1,N),axis=1))
    g=np.stack([spec[:,s:s+10:2] for s in slots],axis=1)
    v=np.sort(g,axis=-1)
    gap=float((v[:,:,-1]-v[:,:,-2]).min())
    assert gap>amp*N/4-.1
    words=g.argmax(2).reshape(-1,25,3)
    rec=[]
    for beat in words:
        sums=beat.sum(axis=1)%5
        assert np.ptp(sums)==0
        rec.append(int(sums[0]))
        for ia,ib in combinations(range(3),2):
            assert sorted((int(u[ia]),int(u[ib])) for u in beat)==list(product(range(5),repeat=2))
    return rec,gap,words
def sonify(labels):
    # Reed-like tones with short mallet attack and a very quiet tail. The pitch
    # comes only from the recovered label. All other envelope choices are fixed.
    output=np.zeros(L*len(labels));t=np.arange(L)/fs
    for i,k in enumerate(labels):
        f=440*2**((keys[k]-69)/12)
        wavephase=2*np.pi*f*t+.018*np.sin(2*np.pi*4.8*t)
        timbre=.65*np.sin(wavephase)+.205*np.sin(2*wavephase+.45)*np.exp(-3*t)+.105*np.sin(3*wavephase-.28)*np.exp(-7*t)+.05*np.sin(5*wavephase)*np.exp(-9*t)
        gate=(1-np.exp(-280*t))*(.73*np.exp(-4*t)+.27*np.exp(-1.2*t))*np.minimum(1,(L/fs-t)*13)
        output[i*L:(i+1)*L]=timbre*gate
    # A small delayed copy softens the ends, without changing any notes.
    take=output.copy()
    for dt,f in ((.082,.08),(.161,.056),(.245,.035)):
        n=round(fs*dt);output[n:]+=f*take[:-n]
    output[-1440:]*=np.linspace(1,0,1440)
    return output*.61
def main():
    if not __debug__:raise RuntimeError("Do not turn off assertions.")
    O.mkdir(parents=True,exist_ok=True)
    info=dict(sample_rate=fs,grain_length=N,bins=slots,step=2,midi=keys,phrases={})
    mixes=[];recovered=[]
    for z,(name,score) in enumerate(notes.items()):
        x=make(score,72677+z)
        paths=[O/(name+str(j+1)+'.wav') for j in range(3)]
        for path,a in zip(paths,x):write(path,a)
        raw=np.stack([np.rint(read(path)*32767).astype('i4') for path in paths])
        joined=raw.sum(axis=0);assert np.max(np.abs(joined))<32767
        path=O/(name+'_mix.wav')
        write(path,joined.astype('<i2'))
        restored,gap,ids=decode(path)
        assert restored==score
        assert sum(int(np.ptp(b.sum(axis=1)%5)==0) for b in ids)==len(score)
        # Validate entire paired PCM blocks as well, not only decoded pitches.
        pairs=[]
        for i,j in combinations(range(3),2):
            tr=raw[[i,j]].reshape(2,len(score),25,N).transpose(1,2,0,3).astype('<i2')
            checks=[sorted(hashlib.sha256(u.tobytes()).hexdigest() for u in beat) for beat in tr]
            assert all(q==checks[0] and len(set(q))==25 for q in checks)
            pairs.append(hashlib.sha256(''.join(checks[0]).encode()).hexdigest())
        info['phrases'][name]=dict(recovered=restored,margin=gap,pair_pcm_hashes=pairs)
        mix=read(path);mixes.append(mix)
        y=sonify(restored);write(O/(name+'_notes.wav'),y);recovered.append(y)
    assert info['phrases']['A']['pair_pcm_hashes']==info['phrases']['B']['pair_pcm_hashes']
    # A 20.8s listening score. Unmodified mix intervals are independently decodable.
    sil=lambda t:np.zeros(round(fs*t))
    demo=np.concatenate((mixes[0],sil(.4),recovered[0],sil(.8),mixes[1],sil(.4),recovered[1]))
    write(O/'three_voices.wav',demo)
    assert len(demo)==round(20.8*fs)
    waveback=read(O/'three_voices.wav')
    for j,t in enumerate((0,10.8)):
        start=round(fs*t);assert np.array_equal(waveback[start:start+8*L],mixes[j])
    info['listening_seconds']=[0,4.8,5.2,10.0,10.8,15.6,16,20.8]
    (D/'music.json').write_text(json.dumps(info,indent=2)+'\n',encoding='utf8')
    print('16 notes recovered exactly from two mixed WAVs. All 48 pair/beat PCM histograms verified.')
    print(notes,'20.8 seconds, peak',np.abs(demo).max())
if __name__=='__main__':main()
