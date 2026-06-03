# resume-tailor

A command-line tool that analyzes your resume against a job description using a
local LLM (via Ollama). It produces a match score, identifies keyword gaps, rates
each resume bullet, and suggests rewrites for your weakest points — all offline.

## Requirements

[Ollama](https://ollama.com) must be installed and running locally, with at least
one model pulled (e.g. `ollama pull llama3`).

## Installation

```bash
uv add "git+https://github.com/<your-username>/resume-tailor.git"
```

## Usage

### Analyze your resume against a job description
```bash
resume-tailor tailor --resume resume.pdf --job job.txt
```

### List available Ollama models
```bash
resume-tailor models
```

### Switch models
```bash
resume-tailor config set-model mistral
```
