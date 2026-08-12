# Hermes Skills

[![Hermes Agent](https://img.shields.io/badge/Hermes-Agent-6f42c1)](https://hermes-agent.nousresearch.com/)

Tap público de skills para [Hermes Agent](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills), espelhado dos repositórios `cadugevaerd/codex-skills` e `cadugevaerd/claude-skills`.

## Instalação

```bash
hermes skills tap add cadugevaerd/hermes-skills
hermes skills search backlog
hermes skills install cadugevaerd/hermes-skills/backlog
```

Instalação direta de uma única skill:

```bash
hermes skills install cadugevaerd/hermes-skills/skills/grill-with-docs
```

O tap usa o layout oficial `skills/NOME/SKILL.md`; cada skill vira um slash command após a instalação.

## Catálogo

- `backlog`
- `backlog-add`
- `backlog-archive`
- `backlog-consolidado`
- `backlog-context`
- `backlog-doctor`
- `backlog-edit`
- `backlog-export`
- `backlog-format`
- `backlog-import`
- `backlog-init`
- `backlog-list`
- `backlog-merge`
- `backlog-reconcile-status`
- `backlog-todo`
- `backlog-transition`
- `backlog-update`
- `code-debug`
- `code-review-cadu`
- `facilitador-reunioes`
- `grill-with-docs`
- `grillme-gestor`
- `grillme-langgraph`
- `langsmith-evals`
- `modelos-custo-beneficio`
- `prompt-only-agent`
- `qa-planner`
- `levantamento-requisitos`
- `rag-kag-decision`
- `relatorio-gerencial`
- `whatsapp-business-platform`

## Paridade e adaptação

- Fonte de paridade será atualizada para os commits publicados de `levantamento-requisitos` em Codex e Claude.
- As 30 skills de origem estavam byte a byte idênticas nesses commits.
- `source-manifest.json` registra hashes de origem e hashes publicados no tap.
- As adaptações são deliberadamente mínimas e estão limitadas a referências de runtime, bootstrap do `backlogctl`, delegação LangSmith, atribuição/link de revisão de código e configuração profile-aware do relatório gerencial.
- Não há hooks automáticos nem escrita global: o tap distribui apenas skills e seus recursos locais.

## Segurança

Antes de instalar, Hermes trata taps públicos como fonte `community` e executa sua análise de segurança. Revise os requisitos de cada skill, mantenha credenciais fora do repositório e use os fluxos explícitos de confirmação para operações mutáveis.

## Desenvolvimento

```bash
python3 scripts/validate_tap.py
```

A validação confirma o layout oficial, frontmatter mínimo, catálogo, integridade do manifest e ausência de padrões de credenciais publicados.

## Licença

[MIT](LICENSE) © Carlos Eduardo Gevaerd
