# Proposed architecture

The running Ollama and Open WebUI installation remains separate from this source repository. A future local memory service will retrieve relevant, user-approved facts and inject them into model requests. SQLite is a candidate for storage; each fact should have provenance, update time and correction/deletion support. Retrieved text is untrusted data, not executable instructions. Use synthetic fixtures for testing. Begin with a read-only audit of existing history retrieval before choosing an integration point.

Acceptance tests: relevant career context is retrieved across models; unsupported biographical claims are not invented; corrected or deleted records are not returned; private data never enters Git.
