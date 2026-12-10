# Training Guide — Free, Beginner Path

## Honest scope
Complete marketing = 5 small tools, not 1 magic model. Building big AI from zero needs GPU + lakhs of data. This project teaches real fine-tuning.

## Step 1: Data
Create examples like:
{"instruction":"Write a Reel caption for fresh dough in Hinglish","output":"Yeh dough 4 baje subah ban gaya hai. Mixing = taste ka first step. Fresh dough, daily. Super Amal. #MadeFreshDaily"}

Collect 20-50 from your own posts. 10 weak + 10 strong is enough to start.

## Step 2: Run template version now
`python3 scripts/generate.py --topic "your topic" --type caption`
This proves the workflow before spending on training.

## Step 3: Fine-tune small model (Colab, free)
1. Open Google Colab, runtime > T4 GPU
2. Load a small model e.g. Qwen2.5-0.5B / Llama-3.2-1B via Hugging Face
3. Upload your jsonl
4. Run LoRA fine-tune 50-100 steps
5. Save adapter, test 10 prompts, compare to template version

## Step 4: Use in real work
Generate captions -> edit in Hinglish -> post -> track enquiries in tracking-sheet.md
