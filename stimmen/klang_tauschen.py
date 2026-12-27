import torch,librosa,soundfile as sf,sys,time
from chatterbox.vc import ChatterboxVC
from chatterbox.models.s3gen import S3Gen
torch.set_num_threads(4); d=sys.argv[1]
g=S3Gen(); g.load_state_dict(torch.load(d+"/s3gen.pt",map_location="cpu",weights_only=True),strict=False); g.eval()
v=ChatterboxVC(g,"cpu")
for o,ref in (a.split("=") for a in sys.argv[3:]):
    t=time.time(); w=v.generate(sys.argv[2],target_voice_path=ref); sf.write(o+".wav",w.squeeze().numpy(),v.sr); print(o,round(time.time()-t),"s",flush=True)
