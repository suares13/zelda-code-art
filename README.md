<div align="center">

# 🗡️ Zelda Code Art — VS Code Extension

*Renderizando a Princesa Zelda diretamente em linhas de código dentro do VS Code.*

![Python](https://img.shields.io/badge/Python-3.x-2D6A4F?style=for-the-badge&logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-VS%20Code%20API-D4AF37?style=for-the-badge&logo=javascript&logoColor=black)
![Status](https://img.shields.io/badge/Status-Projeto%20de%20Férias-7B2CBF?style=for-the-badge)

<br>

<img src="comparacao.png" alt="Comparação lado a lado do código no VS Code e a imagem original da Zelda" width="900"/>

*Comparação direta entre o código colorido rodando no VS Code e a imagem de referência.*

</div>

---

## ✨ Sobre o projeto

Esse aqui é um **projetinho de férias** que nasceu de uma mistura de tédio produtivo com vontade de testar uma ideia legal no VS Code. A proposta é pegar uma imagem de referência e transformar um bloco denso de código real em uma arte colorida direto no editor, sem perder o texto editável por baixo.

A escolha da **Zelda** como referência não foi por acaso: eu amo a franquia e tô totalmente imersa nesse universo ultimamente por conta do remake, então nada mais justo do que trazer um pedacinho de Hyrule pro editor.

> 💡 **Totalmente adaptável:** apesar de ter sido feito com a Zelda, o projeto funciona com **qualquer imagem** que você quiser (outros personagens, capas de jogos, animes, retratos, etc.) e com qualquer código de fundo.

---

## 🖼️ Referência vs. Resultado

<div align="center">

| Imagem Original (`zelda.jpg`) | Código no VS Code (`preview.png`) |
| :---: | :---: |
| <img src="zelda.jpg" alt="Imagem original da Princesa Zelda" width="380"/> | <img src="preview.png" alt="Resultado completo da Zelda em código no VS Code" width="480"/> |

</div>

---

## ⚙️ Como funciona por baixo dos panos

O fluxo é dividido em duas partes simples:

1. **Processamento da imagem (`gerar_mapa.py`):** usa `Pillow` para ajustar brilho, contraste e saturação, redimensiona a imagem compensando a proporção das fontes monoespaçadas, reduz a paleta para 128 cores (para manter o VS Code leve) e exporta:
   - `zelda_map.json`: a grade com o código hexadecimal de cada posição `(x, y)`.
   - `zelda_code.js`: um bloco contínuo de código temático de Hyrule preenchido na largura e altura certas.
2. **Pintura no editor (`extension.js`):** uma extensão local do VS Code que lê o JSON e aplica `TextEditorDecorationType` em negrito agrupado por cor, pintando cada caractere diretamente na tela.

---

## 🚀 Como rodar localmente

### Pré-requisitos
- [Python 3](https://www.python.org/)
- [VS Code](https://code.visualstudio.com/)

### Passo a passo

1. Clone o repositório e entre na pasta:
   ```bash
   git clone [https://github.com/suares13/zelda-code-art.git](https://github.com/suares13/zelda-code-art.git)
   cd zelda-code-art
   ```

2. Instale o Pillow e gere o mapa de cores:
   ```bash
   pip install pillow
   python gerar_mapa.py
   ```

3. Abra a pasta no **VS Code** e aperte **`F5`** para iniciar a janela `[Extension Development Host]`.

4. Na nova janela que abrir:
   - Abra o arquivo `zelda_code.js`.
   - Mude o modo da linguagem para **Plain Text** (`Ctrl + K`, depois `M`) para remover alertas de sintaxe.
   - Desative o *Word Wrap* (**`Alt + Z`**) para manter as linhas alinhadas.
   - Aperte **`F1`**, execute **`Zelda: Pintar Código`** e ajuste o zoom com **`Ctrl + -`**.

*(Dica extra: configurar `Editor: Line Height` para `1.15` nas preferências deixa as linhas mais juntinhas e aumenta bastante a nitidez!)*

---

## 🎨 Como adaptar para qualquer outra imagem

Quer fazer com outro personagem ou foto? É bem rápido:

1. Coloque sua imagem na raiz da pasta e altere o nome em `IMAGEM = "sua_imagem.jpg"` no `gerar_mapa.py`.
2. *(Opcional)* Ajuste os parâmetros no topo do script conforme o tamanho do seu monitor:
   ```python
   LARGURA_TOTAL = 260     # Quantidade de colunas de código
   ALTURA_LINHAS = 82      # Quantidade de linhas (mais linhas = mais detalhe)
   PROPORCAO_FONTE = 0.46  # Compensa a altura x largura da fonte do editor
   ```
3. *(Opcional)* Substitua o conteúdo de `BASE_CODE` no `gerar_mapa.py` por qualquer código seu ou texto que quiser exibir.
4. Rode `python gerar_mapa.py` novamente e execute **`Zelda: Pintar Código`** no VS Code.

> **Dica para escolher a referência:** imagens com **fundo escuro**, **bom contraste** e enquadramento mais próximo (rosto ou meio corpo) ficam muito mais nítidas no tema escuro do editor.

---

## 📁 Estrutura do projeto

```text
zelda-code-art/
├── .vscode/
│   └── launch.json     # Configuração do Extension Development Host (F5)
├── extension.js        # Extensão do VS Code que aplica as cores no editor
├── gerar_mapa.py       # Script Python que converte a imagem em mapa RGB + código
├── package.json        # Manifesto e comandos da extensão
├── zelda.jpg           # Imagem de referência original
├── preview.png         # Print do resultado em código no VS Code
├── comparacao.png      # Print da comparação lado a lado
└── README.md
```

---

<div align="center">

Feito nas férias por [**Victória Suares (@suares13)**](https://github.com/suares13) ✨

</div>