const vscode = require("vscode");
const fs = require("fs");
const path = require("path");

let decoracoesAtivas = [];

function limparDecoracoes() {
  for (const dec of decoracoesAtivas) {
    dec.dispose();
  }
  decoracoesAtivas = [];
}

function pintarEditor(editor, context) {
  const mapaPath = path.join(context.extensionPath, "zelda_map.json");
  if (!fs.existsSync(mapaPath)) {
    vscode.window.showErrorMessage("Rode 'python gerar_mapa.py' primeiro!");
    return;
  }

  limparDecoracoes();

  const { width, height, grid } = JSON.parse(fs.readFileSync(mapaPath, "utf8"));
  const porCor = new Map();
  const totalLinhas = Math.min(height, editor.document.lineCount);

  for (let y = 0; y < totalLinhas; y++) {
    const texto = editor.document.lineAt(y).text;
    let x = 0;

    while (x < texto.length) {
      const cor = grid[y][Math.min(x, width - 1)];
      let fim = x + 1;

      while (fim < texto.length && grid[y][Math.min(fim, width - 1)] === cor) {
        fim++;
      }

      if (!porCor.has(cor)) porCor.set(cor, []);
      porCor.get(cor).push(new vscode.Range(y, x, y, fim));
      x = fim;
    }
  }

  for (const [cor, ranges] of porCor.entries()) {
    const dec = vscode.window.createTextEditorDecorationType({
      color: cor,
      fontWeight: "bold"
    });
    editor.setDecorations(dec, ranges);
    decoracoesAtivas.push(dec);
  }
}

function activate(context) {
  const cmdPintar = vscode.commands.registerCommand("zeldaCodeArt.pintar", () => {
    const editor = vscode.window.activeTextEditor;
    if (!editor) {
      vscode.window.showWarningMessage("Abra o arquivo zelda_code.js primeiro!");
      return;
    }
    pintarEditor(editor, context);
  });

  const cmdLimpar = vscode.commands.registerCommand("zeldaCodeArt.limpar", () => {
    limparDecoracoes();
  });

  context.subscriptions.push(cmdPintar, cmdLimpar);
}

function deactivate() {
  limparDecoracoes();
}

module.exports = { activate, deactivate };