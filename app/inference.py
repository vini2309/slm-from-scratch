import torch
import tiktoken
from app.model import GPT
from app.config import GPTConfig

# ------------------------
# Device
# ------------------------
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ------------------------
# Tokenizer
# ------------------------
enc = tiktoken.get_encoding("gpt2")

# ------------------------
# Load config (MUST match training)
# ------------------------
config = GPTConfig(
    vocab_size=50257,
    block_size=128,
    n_layer=6,
    n_head=6,
    n_embd=384
)

# ------------------------
# Load model
# ------------------------
model = GPT(config).to(device)

state_dict = torch.load("model/best_model_params.pt", map_location=device)
model.load_state_dict(state_dict)
model.eval()

# ------------------------
# Text generation
# ------------------------
@torch.no_grad()
def generate_text(prompt: str, max_tokens: int = 50):
    input_ids = torch.tensor(
        enc.encode(prompt),
        dtype=torch.long
    ).unsqueeze(0).to(device)

    output_ids = model.generate(
        input_ids,
        max_new_tokens=max_tokens,
        temperature=0.8,
        top_k=40
    )

    return enc.decode(output_ids[0].tolist())
