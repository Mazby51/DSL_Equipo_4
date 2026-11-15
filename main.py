import sys
from antlr4 import FileStream, CommonTokenStream
from ArduinoDSLLexer import ArduinoDSLLexer
from ArduinoDSLParser import ArduinoDSLParser
from analizador_semantico import AnalizadorSemantico
import catalogo_arduino as cat
from generador_cuadruplos import GeneradorCuadruplos
from generador_llvm import GeneradorLLVM
from llvm_optimizer import optimizar


def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py <archivo.dsl>")
        print()
        print(cat.resumen_catalogo())
        sys.exit(1)

    archivo = sys.argv[1]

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

        with open("cuadruplos.txt", "w", encoding="utf-8") as f:
            f.write("=" * 78 + "\n")
            f.write(f"{'#':<4} {'OP':<10} {'ARG1':<18} {'ARG2':<18} {'RESULTADO':<18}\n")
            f.write("-" * 78 + "\n")
            for i, (op, a1, a2, res) in enumerate(cuadruplos):
                f.write(f"{i:<4} {op:<10} {str(a1):<18} {str(a2):<18} {str(res):<18}\n")
            f.write("=" * 78 + "\n")
        print("Cuádruplos guardados en cuadruplos.txt")

        generador_llvm = GeneradorLLVM(cuadruplos, analizador.tabla)
        llvm_ir = generador_llvm.generar()

        with open("programa.ll", "w", encoding="utf-8") as f:
            f.write(llvm_ir)
        print("IR guardado en programa.ll")

        def generar_ir(cuadruplos_opt):
            return GeneradorLLVM(cuadruplos_opt, analizador.tabla).generar()

        _, llvm_ir_opt = optimizar(cuadruplos, generar_ir)

        with open("programa_opt.ll", "w", encoding="utf-8") as f:
            f.write(llvm_ir_opt)
        print("IR optimizado guardado en programa_opt.ll")
    else:
        print("\nNo se genera código: hay errores semánticos.")


if __name__ == '__main__':
    main()