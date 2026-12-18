# Limpeza de Pastas Temporárias

Aplicação web local em Flask para analisar, simular e limpar arquivos antigos da pasta temporária do usuário.

## Requisitos
- Python 3.10 ou superior
- Windows, Linux ou macOS
- Flask (instalado pelo requirements.txt)

## Instalação no VS Code
1. Extraia o ZIP e abra a pasta `Limpeza_Pastas_Temporarias` no VS Code.
2. Abra o terminal integrado.
3. Crie um ambiente virtual (recomendado):

   **Windows**
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **Linux/macOS**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
5. Inicie:
   ```bash
   python app.py
   ```
6. Abra `http://127.0.0.1:5000`.

## Segurança
- A aplicação examina somente arquivos diretamente dentro da pasta temporária informada pelo sistema operacional.
- Não percorre subpastas, não segue links simbólicos e não inclui arquivos modificados nas últimas 24 horas.
- Extensões de banco de dados e certificados são protegidas.
- A exclusão nunca é automática: é necessário selecionar os itens, revisar a simulação e confirmar.
- A lista é revalidada imediatamente antes da exclusão.
- Recomenda-se fechar programas que possam estar usando arquivos temporários.
- A aplicação é local e não deve ser exposta à internet.

## Observação
A pasta temporária pode conter arquivos utilizados por programas em execução. Revise cuidadosamente a simulação antes de confirmar. A aplicação não substitui backup.
