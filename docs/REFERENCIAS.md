# Referências: projetos semelhantes e o que o ACERVO aproveita

Pesquisa feita em 30/11/2026 no GitHub e na web. **Aviso:** quase todos os projetos de app abaixo são recentes e têm poucas ou nenhuma estrela. Servem como inspiração de ideias, não como padrão validado. **Não copiar código:** o Bothy é AGPL-3.0 e o Pocket Nomad é Apache-2.0; o código do ACERVO é MIT. Ideias podem ser reaproveitadas, código não.

## Projetos consultados

| Projeto | O que é | Link |
|---|---|---|
| **Bothy** | App Android + hub Wi-Fi. Biblioteca offline (Wikipédia selecionada, wikiHow, manuais, livros), busca por palavra e por significado, cartões de primeiros socorros, compartilhamento entre celulares | github.com/penpapertech/bothy |
| **Pocket Nomad** | App iPhone/Android/PWA. 69 guias, checklists, ferramentas (bússola, lanterna SOS/Morse, calculadora de cloro e fervura), leitor Kiwix (.zim), mapas, rádio mesh | github.com/dougray/pocket-nomad |
| **Project NOMAD** | Servidor offline (Docker): Kiwix, IA local, Kolibri, mapas | github.com/Crosstalk-Solutions/project-nomad |
| **Kiwix** | Formato e leitor de bibliotecas offline (.zim) | kiwix.org |
| **Blackout Protocol**, **Grid Down Guide** | PWAs simples e gratuitos de emergência (sem conta, sem anúncios, sem rastreio) | github.com/DreamyDimka/blackout-protocol, github.com/caseycmr9/grid-down-guide |
| **Survival-Guide-App** | Biblioteca técnica offline-first em Flutter | github.com/oldskol73-sudo/Survival-Guide-App |
| **Meshtastic / MeshCore** | Mensagens por rádio LoRa sem internet | meshtastic.org |

## O que adotar

1. **Primeiros socorros em cartões curtos**, mostrados no topo quando a busca parece emergência (Bothy).
2. **Guias curtos + checklists + ferramentas** no mesmo app: calculadora de cloro e fervura, lanterna SOS, bússola (Pocket Nomad).
3. **Fontes citadas em cada guia** e aviso de que não substitui treinamento nem serviço de emergência (Pocket Nomad).
4. **Licença e atribuição visíveis em cada artigo** (Bothy).
5. **Compartilhar o acervo entre celulares** sem internet, com verificação de hash dos arquivos (Bothy). Meta futura.
6. **Formatos abertos e documentados**, para outros reaproveitarem os dados (Bothy).
7. **Biblioteca grande via .zim (Kiwix)**, em vez de reinventar (Pocket Nomad, Project NOMAD).
8. **Privacidade total**: nada é enviado, só se baixa o que o usuário pedir (Pocket Nomad).
9. **IA local opcional**, respondendo só com trechos do acervo e citando a fonte. Futuro e opcional, porque modelos pequenos inventam quando respondem de memória.
10. **Rádio mesh** (Meshtastic): apenas ensinar no módulo de comunicação, sem implementar.

## Cuidados de licença (aprendidos nessas referências)
- **Domínio público:** manuais do Exército dos EUA (ex.: FM 21-76) e da FEMA são obras do governo dos EUA.
- **CC BY-SA (compatível com o ACERVO):** Wikipédia, Appropedia (4.0).
- **Não comerciais (NC), NÃO misturar ao conteúdo CC BY-SA:** wikiHow, iFixit e o manual OMS/CICV de emergência (CC BY-NC-SA). Só como obra separada ou com autorização.
- **Licença aberta do Reino Unido (OGL v3):** guia "Be Ready".
- Cada artigo guarda `fonte` e `licenca` no `meta.yml`.
