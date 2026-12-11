# Genesis AI

A privacy-first, self-hosted AI assistant project using Ollama and Open WebUI on Linux.

## Status
Existing local inference environment is operational. Shared persistent memory and context retrieval are planned; this repository currently contains design documentation only.

## Goals
- Model-independent, user-controlled memory and context retrieval.
- Local-first inference and storage without paid API dependencies.
- Provenance, correction and deletion of remembered information.
- Tests for personalization, fabricated memories and prompt injection.

## Privacy
This repository contains reviewed source and synthetic examples only. Runtime databases, conversation exports, personal profiles, credentials and model weights remain outside the checkout. Never commit real user records.
