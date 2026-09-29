import sherpa_onnx, soundfile as sf, json, sys
d="sherpa-onnx-zipformer-en-2023-06-26/"
rec=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+"encoder-epoch-99-avg-1.int8.onnx",decoder=d+"decoder-epoch-99-avg-1.onnx",joiner=d+"joiner-epoch-99-avg-1.int8.onnx",tokens=d+"tokens.txt",num_threads=4,decoding_method="greedy_search")
audio,sr=sf.read(sys.argv[1],dtype="float32")
cuts=[float(x) for x in sys.argv[3].split(",")]+[len(audio)/sr]
cuts=[0.0]+cuts
out=[]
for a,b in zip(cuts,cuts[1:]):
    s=rec.create_stream(); s.accept_waveform(sr,audio[int(a*sr):int(b*sr)]); rec.decode_stream(s)
    for t,ts in zip(s.result.tokens,s.result.timestamps): out.append((t,round(ts+a,2)))
words=[]
for t,ts in out:
    if t.startswith(" ") or t.startswith("▁") or not words: words.append([ts,t.strip().replace("▁",""),ts])
    else: words[-1][1]+=t; words[-1][2]=ts
json.dump(words,open(sys.argv[2],"w"))
print(" ".join(f"{w[0]:.2f}:{w[1]}" for w in words))
