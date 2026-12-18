from flask import Flask, render_template, request, redirect, url_for, flash, session
from pathlib import Path
from datetime import datetime
import os, secrets
from database import init_db, registrar_operacao, listar_historico, resumo_historico
from cleaner import analisar_temporarios, simular_limpeza, executar_limpeza

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", secrets.token_hex(32))
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024

init_db()

@app.context_processor
def inject_globals():
    return {"ano": datetime.now().year}

@app.route("/")
def dashboard():
    arquivos = analisar_temporarios()
    resumo = resumo_historico()
    total_bytes = sum(item["tamanho"] for item in arquivos)
    return render_template("dashboard.html", arquivos=arquivos[:8],
                           total_arquivos=len(arquivos), total_bytes=total_bytes,
                           resumo=resumo)

@app.route("/analisar")
def analisar():
    arquivos = analisar_temporarios()
    return render_template("analisar.html", arquivos=arquivos,
                           total_bytes=sum(a["tamanho"] for a in arquivos))

@app.route("/simular", methods=["POST"])
def simular():
    selecionados = request.form.getlist("arquivos")
    resultado = simular_limpeza(selecionados)
    session["limpeza_pendente"] = resultado["caminhos"]
    session["token_limpeza"] = secrets.token_urlsafe(24)
    return render_template("simulacao.html", resultado=resultado,
                           token=session["token_limpeza"])

@app.route("/confirmar", methods=["POST"])
def confirmar():
    if not session.get("token_limpeza") or request.form.get("token") != session.get("token_limpeza"):
        flash("A confirmação expirou. Faça uma nova análise.", "erro")
        return redirect(url_for("analisar"))
    caminhos = session.pop("limpeza_pendente", [])
    session.pop("token_limpeza", None)
    resultado = executar_limpeza(caminhos)
    registrar_operacao(resultado)
    flash(f"Operação concluída: {resultado['removidos']} arquivo(s) removido(s).", "sucesso")
    return render_template("resultado.html", resultado=resultado)

@app.route("/historico")
def historico():
    return render_template("historico.html", operacoes=listar_historico())

@app.route("/relatorios")
def relatorios():
    return render_template("relatorios.html", resumo=resumo_historico(),
                           operacoes=listar_historico())

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
