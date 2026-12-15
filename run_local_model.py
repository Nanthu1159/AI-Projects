from pathlib import Path
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# Point this either to a local folder (e.g., Path("D:/GenAI_Architect/models/Qwen2.5-3B-Instruct"))
# or to a Hugging Face repo ID (e.g., "Qwen/Qwen2.5-3B-Instruct")
MODEL_SOURCE = Path("./models/Qwen3-0.6B")


def resolve_model_source(source: str | Path) -> str:
    path = Path(source)
    return str(path.resolve()) if path.exists() else str(source)


def load_model_and_tokenizer(model_source: str | Path):
    resolved_source = resolve_model_source(model_source)
    print(f"Loading model from: {resolved_source}")

    tokenizer = AutoTokenizer.from_pretrained(resolved_source)
    if tokenizer.pad_token is None and tokenizer.eos_token is not None:
        tokenizer.pad_token = tokenizer.eos_token

    if torch.cuda.is_available():
        dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
        device_map = "auto"
    else:
        dtype = torch.float32
        device_map = None

    model = AutoModelForCausalLM.from_pretrained(
        resolved_source,
        dtype=dtype,
        device_map=device_map,
    )
    model.eval()
    return tokenizer, model


def build_prompt(tokenizer, messages: list[dict[str, str]]) -> str:
    if getattr(tokenizer, "chat_template", None):
        return tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
        )
    # Fallback plain-text formatting for models without a chat template
    lines = [f"{msg['role'].capitalize()}: {msg['content']}" for msg in messages]
    lines.append("Assistant:")
    return "\n".join(lines)


def generate_reply(
    tokenizer,
    model,
    messages: list[dict[str, str]],
    max_new_tokens: int = 512,
    temperature: float = 0.7,
) -> str:
    formatted_prompt = build_prompt(tokenizer, messages)
    inputs = tokenizer(formatted_prompt, return_tensors="pt")

    target_device = next(model.parameters()).device
    inputs = {k: v.to(target_device) for k, v in inputs.items()}

    do_sample = temperature > 0.0
    gen_kwargs = {
        "max_new_tokens": max_new_tokens,
        "do_sample": do_sample,
        "pad_token_id": tokenizer.pad_token_id,
    }
    if do_sample:
        gen_kwargs["temperature"] = temperature

    with torch.inference_mode():
        outputs = model.generate(**inputs, **gen_kwargs)

    input_len = inputs["input_ids"].shape[1]
    new_tokens = outputs[0][input_len:]
    return tokenizer.decode(new_tokens, skip_special_tokens=True).strip()


def run_interactive_session(++++++++++++++++
    model_source: str | Path = MODEL_SOURCE,
    max_new_tokens: int = 512,
    temperature: float = 0.7,
    system_prompt: str = "You are a helpful, concise AI assistant.",
):
    tokenizer, model = load_model_and_tokenizer(model_source)
    messages: list[dict[str, str]] = []
    if system_prompt and getattr(tokenizer, "chat_template", None):
        messages.append({"role": "system", "content": system_prompt})

    print("\nInteractive session ready!")
    print("Commands: 'exit' or 'quit' to stop | 'clear' to reset history | '/temp <0.0-2.0>' to change temperature\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting session.")
            break

        if not user_input:
            continue

        lower_cmd = user_input.lower()
        if lower_cmd in {"exit", "quit"}:
            print("Goodbye!")
            break

        if lower_cmd == "clear":
            messages = [{"role": "system", "content": system_prompt}] if (system_prompt and getattr(tokenizer, "chat_template", None)) else []
            print("[Conversation history cleared]\n")
            continue

        if lower_cmd.startswith("/temp "):
            try:
                new_temp = float(user_input.split(maxsplit=1)[1])
                if 0.0 <= new_temp <= 2.0:
                    temperature = new_temp
                    print(f"[Temperature set to {temperature}]\n")
                else:
                    print("[Please enter a temperature between 0.0 and 2.0]\n")
            except ValueError:
                print("[Usage: /temp 0.3]\n")
            continue

        messages.append({"role": "user", "content": user_input})

        try:
            reply = generate_reply(
                tokenizer=tokenizer,
                model=model,
                messages=messages,
                max_new_tokens=max_new_tokens,
                temperature=temperature,
            )
        except Exception as exc:
            print(f"\n[Error during generation: {exc}]\n")
            messages.pop()  # Remove failed user turn so history stays clean
            continue

        print(f"\nAssistant: {reply}\n")
        messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    run_interactive_session(
        model_source=MODEL_SOURCE,
        max_new_tokens=512,
        temperature=0.5,
    )