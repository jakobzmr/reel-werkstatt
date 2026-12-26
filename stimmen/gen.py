import sys,json,time,torch,soundfile as sf,warnings; warnings.filterwarnings("ignore")
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
m=Qwen3TTSModel.from_pretrained("vd",device_map="cpu",dtype=torch.bfloat16)
for j in json.load(open(sys.argv[1])):
    t=time.time(); torch.manual_seed(j["seed"])
    w,sr=m.generate_voice_design(text=j["t"],language="German",instruct=j["i"],max_new_tokens=j.get("max",480))
    sf.write(j["o"]+".wav",w[0],sr); print(j["o"],round(len(w[0])/sr,1),"s audio in",round(time.time()-t),flush=True)
