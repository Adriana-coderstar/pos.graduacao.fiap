import subprocess
import sys


def run_step(script_name: str) -> None:
    print(f"\n[INFO] Executando: {script_name}")
    result = subprocess.run([sys.executable, script_name], check=False)
    if result.returncode != 0:
        raise RuntimeError(
            f"Falha ao executar {script_name}. Codigo de saida: {result.returncode}"
        )
    print(f"[OK] {script_name} concluido com sucesso.")


if __name__ == "__main__":
    try:
        run_step("created_pdf.py")
        run_step("main.py")
        run_step("analise.py")
        print("\nPipeline concluido com sucesso.")
    except Exception as exc:
        print(f"\n[ERRO] {exc}")
        sys.exit(1)
