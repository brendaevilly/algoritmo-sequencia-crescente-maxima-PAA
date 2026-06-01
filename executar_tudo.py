#!/usr/bin/env python3
"""
executar_tudo.py  —  Script principal
Roda o benchmark e gera o relatório HTML em sequência.
"""
import subprocess, sys

print("=" * 60)
print("Executando benchmarks...")
print("=" * 60)
subprocess.run([sys.executable, "benchmark.py"], check=True)

print("TUDO PRONTO!")
