from app.inference import generate_text

print(generate_text("Once upon a time", 40))
#import torch

#"""sd = torch.load("model/best_model_params.pt", map_location="cpu")
#print(list(sd.keys())[:20])"""

#sd = torch.load("model/best_model_params.pt", map_location="cpu")
#print(sd["transformer.wpe.weight"].shape)
