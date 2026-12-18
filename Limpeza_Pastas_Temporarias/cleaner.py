"""Rotinas conservadoras: examinam somente a pasta temporária do usuário."""
from pathlib import Path
from datetime import datetime, timedelta
import tempfile

ROOT = Path(tempfile.gettempdir()).resolve()
PROTECTED_NAMES = {"desktop.ini", "thumbs.db", ".ds_store"}
PROTECTED_SUFFIXES = {".db", ".sqlite", ".sqlite3", ".key", ".pem", ".p12", ".pfx"}
MIN_AGE_DAYS = 1

def _safe_file(path: Path) -> bool:
    try:
        if path.is_symlink() or not path.is_file():
            return False
        resolved = path.resolve(strict=True)
        resolved.relative_to(ROOT)
        if resolved == ROOT or resolved.name.lower() in PROTECTED_NAMES:
            return False
        if resolved.suffix.lower() in PROTECTED_SUFFIXES:
            return False
        return True
    except (OSError, ValueError, RuntimeError):
        return False

def analisar_temporarios():
    itens = []
    limite = datetime.now().timestamp() - MIN_AGE_DAYS * 86400
    try:
        for path in ROOT.iterdir():
            if not _safe_file(path):
                continue
            try:
                stat = path.stat()
                if stat.st_mtime > limite:
                    continue
                itens.append({
                    "nome": path.name,
                    "caminho": str(path),
                    "tamanho": stat.st_size,
                    "modificado": datetime.fromtimestamp(stat.st_mtime).strftime("%d/%m/%Y %H:%M"),
                })
            except OSError:
                continue
    except OSError:
        pass
    return sorted(itens, key=lambda x: x["tamanho"], reverse=True)

def simular_limpeza(caminhos):
    permitidos = {item["caminho"]: item for item in analisar_temporarios()}
    escolhidos = [permitidos[p] for p in caminhos if p in permitidos]
    return {
        "itens": escolhidos,
        "quantidade": len(escolhidos),
        "bytes": sum(item["tamanho"] for item in escolhidos),
        "caminhos": [item["caminho"] for item in escolhidos],
    }

def executar_limpeza(caminhos):
    resultado = {"removidos": 0, "bytes": 0, "falhas": 0, "detalhes": []}
    # Revalida cada caminho imediatamente antes da exclusão.
    permitidos = {item["caminho"]: item for item in analisar_temporarios()}
    for raw in caminhos:
        item = permitidos.get(raw)
        if not item:
            resultado["falhas"] += 1
            continue
        path = Path(raw)
        if not _safe_file(path):
            resultado["falhas"] += 1
            continue
        try:
            tamanho = path.stat().st_size
            path.unlink()
            resultado["removidos"] += 1
            resultado["bytes"] += tamanho
            resultado["detalhes"].append({"nome": path.name, "status": "Removido"})
        except OSError:
            resultado["falhas"] += 1
            resultado["detalhes"].append({"nome": path.name, "status": "Não foi possível remover"})
    return resultado

def formatar_bytes(valor):
    valor = float(valor or 0)
    for unidade in ("B", "KB", "MB", "GB", "TB"):
        if valor < 1024 or unidade == "TB":
            return f"{valor:.1f} {unidade}"
        valor /= 1024
