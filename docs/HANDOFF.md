# ACERVO — Enciclopédia Offline de Sobrevivência e Resolução de Problemas
**Handoff v0.4.1 — atualizado em 19/12/2026** | Autor da ideia: Nathan | Status: pipeline de conteúdo pronto e validado; app ainda não existe

> Nome definido: **ACERVO**. Repositório público: `n4sato/ACERVO`.
> Este arquivo é a fonte da verdade. Toda ferramenta que continuar o projeto deve ler este arquivo primeiro e, ao terminar, **atualizá-lo** (não criar outro) e registrar a versão na seção 12. Revisões de eficácia: `docs/REVISAO-PERIODICA.md`.

---

## 1. Visão
App gratuito, 100% offline, que funciona como acervo enciclopédico de manuais práticos: sobrevivência, resolução de problemas físicos, técnicos e de software, autossuficiência, saúde básica, segurança, liderança e organização coletiva em crises. Conteúdo em três níveis: **básico, intermediário, avançado**.

## 2. Princípios (inegociáveis)
1. **Offline-first**: tudo funciona sem internet, após instalar. Internet só para atualizar pacotes (opcional).
2. **Leve**: app base < 30 MB. **Todo o texto vem dentro do APK** (quem precisa do app pode já estar sem internet); só imagens e Biblioteca são baixadas sob demanda.
3. **Bateria e hardware modesto**: funcionar em Android antigo, sem animações pesadas, modo escuro/economia de energia.
4. **Gratuito e de licença limpa**: só conteúdo de domínio público, Creative Commons ou autoria própria. Registrar fonte e licença de cada artigo.
5. **Segurança do conteúdo**: saúde, eletricidade, química e autodefesa só com fontes confiáveis, com aviso padrão e sem instruções que causem dano a terceiros.
6. **Simples de manter**: conteúdo em arquivos de texto versionados, não em formato proprietário.

## 3. Formato de conteúdo (multilíngue + imagens)
**Decisões:** multilíngue desde o início (pt-BR, en, es); APK desde o início; texto + fotos e diagramas.

- **Idioma-fonte**: pt-BR. Idiomas iniciais: en e es.
- **Fonte editorial**: Markdown com frontmatter, um arquivo por idioma.
- **Distribuição no app**: um pacote SQLite por idioma (`acervo.<idioma>.db`) com todos os artigos e busca FTS5. Artigo sem tradução publicável vem em pt-BR dentro do mesmo pacote. Imagens em pacotes separados por módulo (não dependem de idioma).
- **Imagens**: WebP (AVIF opcional) para fotos, lado maior até 1280 px, alvo de até 150 KB por foto; SVG para diagramas, até 20 KB. Sem texto embutido na imagem: usar rótulos numerados e legenda por idioma. Texto alternativo (alt) obrigatório por idioma. Autor, fonte e licença de cada imagem em `creditos.yml`.
- **PDF**: só como anexo opcional; nunca o formato principal.

**Estrutura de pastas (já em uso)**
```
conteudo/<modulo>/<id>/
  meta.yml        # nivel, trilha, tipo, risco, emergencia, tags, fontes, licenca, versao, revisado_em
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
palavras: [carregar, bateria acabando, sem luz]   # termos de busca
status: original        # original | traduzido-auto | traduzido-revisado
# traduções: versao_origem: <versao do meta.yml traduzida>
---
Texto em Markdown.
```

**Regras de tradução**
- Artigo sem tradução no idioma do usuário cai para pt-BR, com aviso visual.
- Tradução automática (IA) é permitida só com o rótulo `traduzido-auto` até revisão humana.
- Artigos de `risco: alto` (saúde, elétrica, química) só são publicados em outro idioma se `traduzido-revisado`; até lá o `build.py` publica o texto em pt-BR no pacote daquele idioma.
- Formato completo e regras de escrita: `CONTRIBUTING.md`.

## 4. Modelo de dados (SQLite)
Em uso hoje (`schema.sql`, formato 2, um pacote por idioma): `info`, `artigos` (com trilha, tipo, emergencia, licenca, revisado_em), `fontes`, `traducoes`, `tags`, `busca` (FTS5, sem acentos; o app busca por prefixo e ordena com `bm25(busca, 10, 5, 1, 2)`). O build gera `out/manifest.json` com tamanho e sha256 de cada pacote; o build é determinístico (mesmo conteúdo, mesmo hash).

Planejado para as próximas versões:
```sql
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
- **SQLite**: usar o build oficial `@sqlite.org/sqlite-wasm` no WebView (verificado: inclui FTS5). **Não usar o `sql.js` padrão: não tem FTS5** (verificado na versão 1.17.0). Plugin nativo só se tiver FTS5 confirmado em aparelho real. A mesma solução WASM serve para PWA.
- **O APK já nasce completo em texto**: embute os pacotes de texto de todos os idiomas (dezenas a centenas de KB). Modo Emergência = artigos com `emergencia = 1`. Meta: APK base < 30 MB.
- **Sob demanda**: só pacotes de imagens (por módulo) e Biblioteca.
- **Ordem de construção**: PWA no GitHub Pages primeiro (sem keystore nem decisões irreversíveis), testada em celular real; depois o mesmo código empacotado com Capacitor.
- **Risco a testar**: Capacitor exige Android 6+ e WebView atualizado; testar cedo em aparelho barato/antigo.
- Telas: Início (trilhas), Módulo, Artigo, Busca, Favoritos, Modo Emergência, Pacotes/Atualizações, Idioma, Sobre/Licenças.
- Seleção de idioma na primeira abertura; troca a qualquer momento.
- Sem login, sem rastreamento, sem anúncios. Nenhum dado sai do aparelho.
- Distribuição: APK direto (site/GitHub Releases) e F-Droid são compatíveis com a filosofia do projeto; Play Store é decisão em aberto.

## 5B. Repositório público e contribuições da comunidade
**Decisão: NÃO é preciso um sistema de gestão interno complexo.** O próprio GitHub faz esse papel.

**Fluxo**
1. Usuário propõe conteúdo: (a) Pull Request com a pasta do artigo; ou (b) Issue Form (`.github/ISSUE_TEMPLATE/sugestao-de-conteudo.yml`), o caminho principal para quem não usa Git; ou (c) botão "Sugerir conteúdo" no app, que guarda o rascunho offline e envia quando houver internet (fase posterior).
2. Validação automática (`.github/workflows/validar.yml` roda `build.py` e `scripts/auditar.py`): YAML válido, valores permitidos, fontes com link para risco médio/alto, idioma do arquivo, links entre artigos, ids únicos.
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
- **v0.4** (concluído): esqueleto do repositório, `schema.sql`, `build.py`, 2 artigos de Energia. O protótipo web citado antes **não está no repositório**.
- **v0.4.1** (concluído): build reescrito (YAML real, validação completa, um pacote por idioma, `manifest.json`), fontes oficiais nos artigos, CI, Issue Form, `scripts/auditar.py`, revisão periódica.
- **Antes da v0.5**: os 13 artigos que faltam na trilha "agora" (`docs/PRIORIDADES.md`).
- **v0.5**: PWA (sqlite-wasm) com leitura, busca, troca de idioma e Modo Emergência; depois APK de teste via Capacitor.
- **v0.6**: pacotes de imagens, atualização pela internet usando o `manifest.json`.
- **v0.7**: favoritos, checklists, calculadora de cloro, exportação `.zim`.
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
6. ~~Renomear o repositório~~ (feito: `n4sato/ACERVO`).

## 11. Protocolo de handoff (para qualquer ferramenta)
Ao concluir sua etapa, a ferramenta deve **atualizar este arquivo** (`docs/HANDOFF.md`), que o histórico fica no Git, e registrar na seção 12:
1. **Resumo do que foi feito**
2. **Arquivos criados/alterados** (caminhos)
3. **Decisões tomadas** (e por quê)
4. **Pendências e problemas conhecidos**
5. **Próximo passo recomendado**
6. Seções 1 a 10 atualizadas para o estado real, sem apagar o log.

## 12. Log de versões
| Versão | Data | Ferramenta | Resumo |
|--------|------|------------|--------|
| v0.1 | 13/11/2026 | Claude (chat) | Especificação inicial |
| v0.2 | 13/11/2026 | Claude (chat) | Nome ACERVO, repo público, fluxo de contribuição e moderação via GitHub |
| v0.3 | 17/11/2026 | Claude (chat) | Multilíngue, APK desde o início, fotos e diagramas; novo esquema SQLite e estrutura de pastas |
| v0.4 | 29/11/2026 | Claude (chat) | Esqueleto do repo, build.py, schema.sql, conteúdo Energia (2 artigos, 3 idiomas), protótipo web; Action pendente |
| v0.4.1 | 19/12/2026 | Claude Code | Revisão do projeto: build reescrito (PyYAML, validação, 1 pacote por idioma, manifest sha256, busca com palavras-chave), fontes oficiais nos 2 artigos, `es.md` do energia-002, CI, Issue Form, auditoria e revisão periódica. Decisões: texto todo no APK; sqlite-wasm em vez de sql.js (sem FTS5); PWA antes do APK |
