# 🛡️ back-analyze

![Python](https://img.shields.io/badge/python-3.10+-blue)
![Flask](https://img.shields.io/badge/flask-2.2.5-orange)
![Node.js](https://img.shields.io/badge/node.js-20.18.0-green)
![npm](https://img.shields.io/badge/npm-10.9.0-red)

Um backend em **Flask** para analisar pacotes npm em busca de possíveis **códigos maliciosos**, baseado no `package.json` enviado pelo usuário.  

Ele baixa o código fonte das dependências e devolve um **checklist de segurança**, verificando trechos críticos como `eval`, `child_process`, `Buffer` e `fs`.

---

## 📦 Pré-requisitos

- Python 3.10+  
- Node.js e npm (no PATH do sistema)  
- VS Code ou outro editor de sua preferência  
- Windows (testado)  

---

## ⚙️ Instalação

1. Clone o repositório:

```bash
git clone https://github.com/seu-usuario/back-analyze.git
cd back-analyze


Crie e ative a virtualenv:

python -m venv .venv
.venv\Scripts\Activate.ps1


⚠️ No PowerShell, pode ser necessário habilitar scripts:

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser


Instale as dependências:

pip install -r requirements.txt


Crie um arquivo .env na raiz do projeto com sua chave da OpenAI:

OPENAI_API_KEY=sua_chave_aqui


Verifique Node.js e npm:

node -v
npm -v

🚀 Como rodar
python app.py


O Flask iniciará no localhost:8000.
