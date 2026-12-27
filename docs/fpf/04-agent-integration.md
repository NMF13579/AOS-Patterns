# FPF in Agentic Systems

The source material describes several ways to use FPF with LLM agents.

## 1. Load the spec directly

The simplest method is to load the FPF specification into the model context.

This works for small tasks, but it does not scale to the full framework because the full spec is too large for a normal context window.

## 2. Use a retrieval-based agent pipeline

A better approach is to split the framework into smaller sections and retrieve only the relevant parts.

The reference material describes a multi-agent pipeline with roles such as:

| Role | Purpose |
|---|---|
| Classifier | decide what kind of task this is |
| Retriever | fetch the minimum relevant sections |
| Reasoner | apply the patterns to the user task |
| Reviewer | check that the result is grounded and practical |
| Synchronizer | keep the local library aligned with upstream changes |

This is the most useful shape for future AOS-FARM integration because it keeps the reasoning structured and context-efficient.

## 3. Use an MCP reference server

The material also mentions a hosted MCP endpoint for browsing the FPF catalog and reading sections on demand.

That approach is useful when you want controlled access to the reference without dumping the whole spec into the prompt.

## 4. Use skills or plugin-style packaging

Another option is to package FPF as a reusable skill or plugin so that agents can request only the needed reasoning tools.

## Recommendation for this repo

For AOS-Solution-Patterns, the best fit is a **retrieval-first documentation pack**:
- keep the reference split by topic;
- keep files short and explicit;
- make the pack easy to consume from AOS-FARM later;
- do not turn the pack into governance logic.
