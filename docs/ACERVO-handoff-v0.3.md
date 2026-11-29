# ACERVO — Enciclopédia Offline de Sobrevivência e Resolução de Problemas
**Handoff v0.3 — 17/11/2026 (atualizado em 29/11/2026)** | Autor da ideia: Nathan | Status: esqueleto do repositório pronto (v0.4), app ainda não

> Nome definido: **ACERVO**. Repositório público: `n4sato/ACERVO.` (nome com ponto no final, a renomear para `ACERVO`).
> Este arquivo é a fonte da verdade. Toda ferramenta que continuar o projeto deve ler este arquivo primeiro e, ao terminar, gerar o próximo handoff (v0.5, v0.6...) com o log atualizado.

---

## 1. Visão
App gratuito, 100% offline, que funciona como acervo enciclopédico de manuais práticos: sobrevivência, resolução de problemas físicos, técnicos e de software, autossuficiência, saúde básica, segurança, liderança e organização coletiva em crises. Conteúdo em três níveis: **básico, intermediário, avançado**.

## 2. Princípios (inegociáveis)
1. **Offline-first**: tudo funciona sem internet, após instalar. Internet só para atualizar pacotes (opcional).
2. **Leve**: app base < 30 MB; conteúdo em pacotes por módulo baixados sob demanda.
3. **Bateria e hardware modesto**: funcionar em Android antigo, sem animações pesadas, modo escuro/economia de energia.
4. **Gratuito e de licença limpa**: só conteúdo de domínio público, Creative Commons ou autoria própria. Registrar fonte e licença de cada artigo.
5. **Segurança do conteúdo**: saúde, eletricidade, química e autodefesa só com fontes confiáveis, com aviso padrão e sem instruções que causem dano a terceiros.
6. **Simples de manter**: conteúdo em arquivos de texto versionados, não em formato proprietário.

## 3. Formato de conteúdo (multilíngue + imagens)
**Decisões:** multilíngue desde o início (pt-BR, en, es); APK desde o início; texto + fotos e diagramas.

- **Idioma-fonte**: pt-BR. Idiomas iniciais: en e es.
- **Fonte editorial**: Markdown com frontmatter, um arquivo por idioma.
- **Distribuição no app**: SQLite com busca FTS5, em pacotes por módulo e idioma; imagens em pacotes separados por módulo (imagens não dependem de idioma).
- **Imagens**: WebP (AVIF opcional) para fotos, lado maior até 1280 px, alvo de até 150 KB por foto; SVG para diagramas, até 20 KB. Sem texto embutido na imagem: usar rótulos numerados e legenda por idioma. Texto alternativo (alt) obrigatório por idioma. Autor, fonte e licença de cada imagem em `creditos.yml`.
- **PDF**: só como anexo opcional; nunca o formato principal.

**Estrutura de pastas (já em uso)**
```
conteudo/<modulo>/<id>/
  meta.yml        # nivel, tags, risco, fonte, licenca, versao, emergencia
  pt-BR.md        # original
  en.md           # traducao
  es.md
  img/            # (futuro) foto-01.webp, diagrama-01.svg, creditos.yml
```

**Exemplo de `<idioma>.md`**
```markdown
---
titulo: Carregar o celular sem energia da rede
idioma: pt-BR
status: original        # original | traduzido-auto | traduzido-revisado
---
Texto em Markdown.
```

**Regras de tradução**
- Artigo sem tradução no idioma do usuário cai para pt-BR, com aviso visual.
- Tradução automática (IA) é permitida só com o rótulo `traduzido-auto` até revisão humana.
- Artigos de `risco: alto` (saúde, elétrica, química) só são publicados em outro idioma se `traduzido-revisado` (o `build.py` já bloqueia).

## 4. Modelo de dados (SQLite)
Em uso hoje (`schema.sql`, um pacote por módulo e idioma): `artigos`, `traducoes`, `tags`, `busca` (FTS5).

Planejado para as próximas versões:
```sql
CREATE TABLE fontes(artigo_id TEXT, fonte TEXT, licenca TEXT);
CREATE TABLE links(origem_id TEXT, destino_id TEXT);
CREATE TABLE imagens(id TEXT PRIMARY KEY, artigo_id TEXT, arquivo TEXT, tipo TEXT, autor TEXT, fonte TEXT, licenca TEXT, largura INTEGER, altura INTEGER, bytes INTEGER);
CREATE TABLE imagem_textos(imagem_id TEXT, idioma TEXT, alt TEXT, legenda TEXT, PRIMARY KEY(imagem_id, idioma));
CREATE TABLE pacotes(modulo TEXT, idioma TEXT, tipo TEXT, versao INTEGER, bytes INTEGER, hash TEXT); -- tipo: texto | imagens
-- Tabelas locais do aparelho (não vão no pacote):
CREATE TABLE favoritos(artigo_id TEXT);
CREATE TABLE progresso(artigo_id TEXT, lido_em TEXT);
CREATE TABLE config(chave TEXT PRIMARY KEY, valor TEXT);  -- idioma preferido, modo economia, etc.
```

## 5. Arquitetura do app
- **APK desde o início**: app web (HTML/JS) empacotado com **Capacitor** para Android. O mesmo código pode virar PWA/web depois.
- **SQLite nativo** no aparelho (plugin do Capacitor) ou sql.js (WASM) como alternativa; busca FTS5 offline.
- **O APK já nasce útil sem internet**: embute o pacote de texto do **Modo Emergência** (guias críticos com `emergencia: sim`, sem imagens pesadas) no idioma-base. Meta: APK base < 30 MB.
- **Pacotes sob demanda** por módulo e idioma (texto) e por módulo (imagens), com opção "modo leve" (só texto).
- Telas: Início (trilhas), Módulo, Artigo, Busca, Favoritos, Modo Emergência, Pacotes/Atualizações, Idioma, Sobre/Licenças.
- Seleção de idioma na primeira abertura; troca a qualquer momento.
- Sem login, sem rastreamento, sem anúncios. Nenhum dado sai do aparelho.
- Distribuição: APK direto (site/GitHub Releases) e F-Droid são compatíveis com a filosofia do projeto; Play Store é decisão em aberto.

## 5B. Repositório público e contribuições da comunidade
**Decisão: NÃO é preciso um sistema de gestão interno complexo.** O próprio GitHub faz esse papel.

**Fluxo**
1. Usuário propõe conteúdo: (a) Pull Request com a pasta do artigo; ou (b) Issue com formulário simples; ou (c) botão "Sugerir conteúdo" no app, que guarda o rascunho offline e envia quando houver internet (fase posterior).
2. Validação automática (GitHub Actions rodando `python build.py`): metadados completos, `fonte` e `licenca` preenchidos, `pt-BR.md` presente, regra de risco alto.
3. Revisão humana por checklist: precisão, segurança, licença, clareza. Artigos `risco: alto` exigem 2 revisores. Saúde só com fonte oficial.
4. Aprovado = merge. Uma Action gera os pacotes SQLite por módulo e publica como **Release** com `manifest.json` (versão + hash por pacote).
5. App, quando online, lê o `manifest.json` e baixa só os pacotes novos. Sem internet, segue 100% funcional.

**Papéis**: Colaborador (envia), Revisor (aprova), Mantenedor (publica, gerencia regras).
**Licenças**: código em MIT; conteúdo em CC BY-SA 4.0 (compatível com fontes como Wikipedia).
**Sistema próprio de moderação**: só se o volume crescer muito. Até lá, GitHub basta.

## 6. Módulos e prioridade
| # | Módulo | Notas |
|---|--------|-------|
| 1 | **Energia** | Ficar sem energia; gerar (solar, manual, bateria); carregar celular e eletrônicos; conservar alimentos sem geladeira |
| 2 | Água | Captar, filtrar, purificar, armazenar |
| 3 | Alimentos e mantimentos | Estocar, conservar, cultivar, cozinhar sem gás/luz |
| 4 | Saúde e primeiros socorros | Só fontes oficiais (OMS, Cruz Vermelha, Ministério da Saúde) |
| 5 | Abrigo e proteção | Calor, frio, enchente, deslizamento, incêndio |
| 6 | Pandemias e saneamento | Higiene, isolamento, prevenção |
| 7 | Segurança e autodefesa | Foco em prevenção, proteção da família e rotas de fuga |
| 8 | Comunicação e navegação | Rádio, sinais, mapas offline, orientação sem GPS |
| 9 | Liderança e gestão coletiva | Organizar grupo, divisão de tarefas, decisões em crise |
| 10 | Mecânica e consertos | Máquinas, eletrodomésticos, fogões, veículos |
| 11 | Eletrônica e software | Diagnóstico, recuperação, uso offline de dispositivos |
| 12 | Cenários especiais | Apocalipses locais/regionais/globais, falha de sistemas automatizados, robótica e IA, animais, "zumbis" (seção lúdica/de preparo geral) |

Cada módulo tem trilha **básico → intermediário → avançado**.

## 7. Fontes de conteúdo (verificar licença antes de usar)
- Manuais de campo militares e de defesa civil dos EUA (domínio público)
- OMS, Cruz Vermelha, Defesa Civil Brasil, Ministério da Saúde
- Wikipedia, Wikibooks, Wikiversidade (Creative Commons, exige atribuição)
- Projeto Kiwix (arquivos ZIM): exportar também um `.zim` do ACERVO para abrir no Kiwix
- Autoria própria e conhecimento prático
- **Regra**: cada artigo guarda `fonte` e `licenca`; sem licença clara, não entra.

## 8. Segurança e responsabilidade
- Aviso padrão em artigos com `risco: medio|alto` ("informação educativa, não substitui profissional/emergência").
- Saúde: só conteúdo de fonte oficial, com revisão.
- Evitar instruções que facilitem violência contra pessoas, armas ou explosivos; manter foco em proteção, prevenção e resolução de problemas.
- Privacidade: sem coleta de dados pessoais, sem contas.

## 9. Roadmap
- **v0.1 a v0.3**: especificação e decisões (concluído).
- **v0.4** (concluído, exceto a Action): esqueleto do repositório, `schema.sql`, `build.py` (valida e gera pacotes SQLite), conteúdo de exemplo do módulo Energia (2 artigos, pt-BR/en/es) e protótipo web de teste. **Pendente**: arquivo `.github/workflows/validar.yml` (a integração do chat não tem permissão para criar workflows; adicionar manualmente ou pelo Claude Code).
- **v0.5**: app Capacitor com leitura, busca, troca de idioma e Módulo 1 (Energia).
- **v0.6**: pacotes por idioma e de imagens, `manifest.json`, atualização pela internet.
- **v0.7**: Modo Emergência embutido, favoritos, exportação `.zim`.
- **v0.8**: módulos 2 a 4; botão "Sugerir conteúdo"; testes em aparelhos modestos.
- **v1.0**: revisão de conteúdo, licenças e publicação.

## 10. Decisões
**Decididas**: nome ACERVO; multilíngue desde o início (pt-BR, en, es); APK desde o início; texto + fotos e diagramas.

**Em aberto**
1. Como traduzir: IA com rótulo e revisão da comunidade, ou só tradução humana?
2. Origem das fotos: próprias, Wikimedia Commons (licença livre) e domínio público? Registrar autor e licença de cada uma.
3. Distribuição: só APK direto e F-Droid, ou também Play Store?
4. Quem revisa os conteúdos de saúde e de segurança?
5. Tamanho máximo aceitável de cada pacote de módulo no celular?
6. Renomear o repositório para `ACERVO` (sem o ponto).

## 11. Protocolo de handoff (para qualquer ferramenta)
Ao concluir sua etapa, a ferramenta deve entregar um novo arquivo `ACERVO-handoff-vX.Y.md` contendo:
1. **Resumo do que foi feito**
2. **Arquivos criados/alterados** (caminhos)
3. **Decisões tomadas** (e por quê)
4. **Pendências e problemas conhecidos**
5. **Próximo passo recomendado**
6. Este documento completo atualizado (seções 1 a 10), sem apagar histórico.

## 12. Log de versões
| Versão | Data | Ferramenta | Resumo |
|--------|------|------------|--------|
| v0.1 | 13/11/2026 | Claude (chat) | Especificação inicial |
| v0.2 | 13/11/2026 | Claude (chat) | Nome ACERVO, repo público, fluxo de contribuição e moderação via GitHub |
| v0.3 | 17/11/2026 | Claude (chat) | Multilíngue, APK desde o início, fotos e diagramas; novo esquema SQLite e estrutura de pastas |
| v0.4 | 29/11/2026 | Claude (chat) | Esqueleto do repo, build.py, schema.sql, conteúdo Energia (2 artigos, 3 idiomas), protótipo web; Action pendente |
