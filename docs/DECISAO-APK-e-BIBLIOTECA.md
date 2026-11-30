# Decisão: quando gerar o APK e como tratar a Biblioteca

## Recomendação sobre o APK
**Agora: não gerar.** **Em breve (v0.5): gerar um APK de teste.** **Depois (v1.0): APK assinado e público.**

Por que não agora:
1. Ainda não existe o app. Hoje há só o protótipo web e o `build.py`. Embrulhar o protótipo em APK testaria pouco.
2. Há decisões que não podem mudar depois de publicado: o `applicationId`, a chave de assinatura e o formato dos pacotes (`manifest.json`, hash, tamanho).
3. O ambiente do chat não tem Android SDK nem acesso à rede. O build precisa rodar no Claude Code, no Android Studio ou em uma GitHub Action.

Quando gerar o primeiro APK de teste (v0.5):
- O app já lê pacotes SQLite locais, faz busca, troca de idioma e abre o Modo Emergência.
- Distribuir o teste como **artefato de uma Action** e não como Release, porque a imutabilidade de lançamentos está ativada no repositório: um Release publicado não pode ser corrigido.

## Checklist antes do primeiro APK
1. Escolher o `applicationId` (sugestão: `org.acervo.app`) e conferir que está livre. Não muda depois.
2. Criar a chave de assinatura (keystore) e guardar cópia **fora do GitHub**. Perdendo a chave, não é possível atualizar o app instalado.
3. Fixar o formato de pacote e o `manifest.json`.
4. Fechar a lista de obras da Biblioteca (ver `biblioteca/CATALOGO.md`).
5. Criar o workflow de build (exige permissão de workflows no GitHub).
6. Definir a versão mínima do Android.

## Biblioteca (Bíblia e documentos)
- Só entram obras com licença verificada. As traduções modernas mais usadas (Ave-Maria, Jerusalém, CNBB, NVI e similares) têm direitos autorais e ficam de fora, salvo autorização das editoras.
- Opção católica em português: tradução do Pe. Antônio Pereira de Figueiredo (1790, domínio público, com deuterocanônicos). Em inglês: WEB Católica e Douay-Rheims. Em espanhol: Torres Amat ou Scío.
- Cada obra é um pacote separado (`biblioteca.<obra>.db`), baixado sob demanda, fora do APK base.
- O texto bíblico não pode ser alterado. Manter atribuição e respeitar marcas (ex.: "World English Bible" é marca da eBible.org).
