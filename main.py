import sys
import argparse
import os
import subprocess
import shutil
from antlr4 import FileStream, CommonTokenStream
from gramatica.generados.ArduinoDSLLexer import ArduinoDSLLexer
from gramatica.generados.ArduinoDSLParser import ArduinoDSLParser
from gramatica.analizador_semantico import AnalizadorSemantico
import gramatica.catalogo_arduino as cat
from intermedio.generador_cuadruplos import GeneradorCuadruplos
from intermedio.generador_llvm import GeneradorLLVM
from intermedio.llvm_optimizer import optimizar
from backend.backend_arduino import BackendArduino


def compilar_con_arduino_cli(ruta_ino, puerto, subir, monitor):
    cli_cmd = "arduino-cli"
    if shutil.which(cli_cmd) is None:
        ruta_ide = r"C:\Users\sinuh\AppData\Local\Programs\Arduino IDE\resources\app\lib\backend\resources\arduino-cli.exe"
        if os.path.exists(ruta_ide):
            cli_cmd = ruta_ide
        else:
            print("Error: 'arduino-cli' no encontrado en el PATH.")
            return

    dir_sketch = os.path.dirname(ruta_ino)
    dir_build = os.path.join(dir_sketch, "build")
    
    try:
        print(f"\nCompilando con arduino-cli...")
        subprocess.run([cli_cmd, "compile", "--fqbn", "arduino:avr:uno", "--output-dir", dir_build, dir_sketch], check=True)
        
        if subir:
            print(f"Subiendo a la placa en {puerto}...")
            subprocess.run([cli_cmd, "upload", "-p", puerto, "--fqbn", "arduino:avr:uno", dir_sketch], check=True)
            
            if monitor:
                print(f"\nAbriendo Monitor Serial en {puerto} (9600 baudios)...")
                print("Presiona Ctrl+C para salir del monitor.")
                subprocess.run([
                    cli_cmd, "monitor", 
                    "-p", puerto, 
                    "--config", "baudrate=9600"
                ], check=True)
                
    except subprocess.CalledProcessError:
        print("Error durante la ejecución de arduino-cli.")
    except KeyboardInterrupt:
        print("\nMonitor Serial cerrado.")


def main():
    parser = argparse.ArgumentParser(description="Compilador Arduino DSL")
    parser.add_argument("archivo", help="Ruta al archivo .dsl")
    parser.add_argument("-p", "--port", default="COM3", help="Puerto serie")
    parser.add_argument("-c", "--compile", action="store_true", help="Compilar con arduino-cli")
    parser.add_argument("-u", "--upload", action="store_true", help="Subir a la placa (implica --compile)")
    parser.add_argument("-m", "--monitor", action="store_true", help="Abrir monitor serial después de subir")
    
    args = parser.parse_args()

    if args.upload:
        args.compile = True

    archivo = args.archivo

    os.makedirs("archivos_generados", exist_ok=True)

    input_stream = FileStream(archivo, encoding='utf-8')
    lexer = ArduinoDSLLexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    parser = ArduinoDSLParser(token_stream)
    tree = parser.programa()

    if parser.getNumberOfSyntaxErrors() > 0:
        print(f"Se encontraron {parser.getNumberOfSyntaxErrors()} errores sintácticos.")
        return

    print("Programa válido sintácticamente.\n")

    analizador = AnalizadorSemantico()
    analizador.visit(tree)

    print("TABLA DE SÍMBOLOS")
    print("=" * 60)
    if len(analizador.tabla) == 0:
        print("   (vacía)")
    else:
        for simbolo in analizador.tabla.obtener_todos():
            print(f"   • {simbolo.identificador}")
            print(f"       tipo       : {simbolo.tipo}")
            print(f"       modo       : {simbolo.modo or 'sin configurar'}")
            print(f"       pin físico : {simbolo.pin_fisico}")
            print(f"       línea      : {simbolo.linea}")
            print()

    print("\nADVERTENCIAS")
    print("=" * 60)
    if not analizador.advertencias:
        print("Sin advertencias.")
    else:
        for linea, columna, tipo, desc in analizador.advertencias:
            print(f"   [{tipo}] Línea {linea}:{columna} - {desc}")

    print("\nREPORTE DE ERRORES SEMÁNTICOS")
    print("=" * 60)
    analizador.reporte.imprimir()

    if not analizador.reporte.hay_errores():
        generador_ci = GeneradorCuadruplos(analizador.tabla)
        cuadruplos = generador_ci.visit(tree)

        with open("archivos_generados/cuadruplos.txt", "w", encoding="utf-8") as f:
            f.write("=" * 78 + "\n")
            f.write(f"{'#':<4} {'OP':<10} {'ARG1':<18} {'ARG2':<18} {'RESULTADO':<18}\n")
            f.write("-" * 78 + "\n")
            for i, (op, a1, a2, res) in enumerate(cuadruplos):
                f.write(f"{i:<4} {op:<10} {str(a1):<18} {str(a2):<18} {str(res):<18}\n")
            f.write("=" * 78 + "\n")
        print("Cuádruplos guardados en archivos_generados/cuadruplos.txt")

        generador_llvm = GeneradorLLVM(cuadruplos, analizador.tabla)
        llvm_ir = generador_llvm.generar()

        with open("archivos_generados/programa.ll", "w", encoding="utf-8") as f:
            f.write(llvm_ir)
        print("IR guardado en archivos_generados/programa.ll")

        def generar_ir(cuadruplos_opt):
            return GeneradorLLVM(cuadruplos_opt, analizador.tabla).generar()

        _, llvm_ir_opt = optimizar(cuadruplos, generar_ir)

        with open("archivos_generados/programa_opt.ll", "w", encoding="utf-8") as f:
            f.write(llvm_ir_opt)
        print("IR optimizado guardado en archivos_generados/programa_opt.ll")

        backend = BackendArduino(analizador.tabla)
        codigo_cpp = backend.generar(tree)
        
        nombre_base = os.path.splitext(os.path.basename(archivo))[0]
        
        carpeta_salidas = "salidas_generadas"
        os.makedirs(carpeta_salidas, exist_ok=True)
        
        carpeta_sketch = os.path.join(carpeta_salidas, nombre_base)
        os.makedirs(carpeta_sketch, exist_ok=True)
        
        ruta_ino = os.path.join(carpeta_sketch, f"{nombre_base}.ino")
        
        with open(ruta_ino, "w", encoding="utf-8") as f:
            f.write(codigo_cpp)
        print(f"Código C++ generado en {ruta_ino}")

        if args.compile:
            compilar_con_arduino_cli(ruta_ino, args.port, args.upload, args.monitor)
    else:
        print("\nNo se genera código: hay errores semánticos.")


if __name__ == '__main__':
    main()