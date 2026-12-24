# Tokenizer

`gpt-neox-20b-olmo.json` is the GPT-NeoX-20B BPE tokenizer as shipped with OLMo
(`olmo_data/tokenizers/allenai_eleuther-ai-gpt-neox-20b-pii-special.json` in
[allenai/OLMo](https://github.com/allenai/OLMo) @ `090253dac6688f2532509daa7aa2eb5fae50e956`,
Apache License 2.0). It is the tokenizer of OLMo 1B and, apart from OLMo's added
PII special tokens, of the Pythia models, so token counts in the exports are the
counts OLMo 1B will see.

sha256: `ca35d8727a533bb6639bf4781ae72b9fda00e6969a76260cf99644479abf1177`

Loaded with the `tokenizers` package (0.x API: `Tokenizer.from_file(...).encode(text).ids`).
