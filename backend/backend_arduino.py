import sys
import os

ruta_actual = os.path.dirname(os.path.abspath(__file__))
ruta_gramatica = os.path.join(os.path.dirname(ruta_actual), 'gramatica', 'generados')
sys.path.append(ruta_gramatica)

from gramatica.generados.ArduinoDSLVisitor import ArduinoDSLVisitor


class BackendArduino(ArduinoDSLVisitor):
    def __init__(self, tabla_simbolos):
        self.tabla = tabla_simbolos
        self.pines = {}
        self.configuraciones = []
        self.codigo = []

    def generar(self, tree):
        self.visit(tree)
        lineas = []

        lineas.append("// Codigo generado por arduino_dsl_compiler\n")
        for nombre, valor in self.pines.items():
            lineas.append(f"const int {nombre} = {valor};")
        lineas.append("")

        lineas.append("void setup() {")
        lineas.append("  Serial.begin(9600);")
        for linea in self.configuraciones:
            lineas.append(f"  {linea}")
        lineas.append("}\n")

        lineas.append("void loop() {")
        if not self.codigo:
            lineas.append("  // Sin instrucciones en el cuerpo principal")
        for linea in self.codigo:
            lineas.append(f"  {linea}")
        lineas.append("}\n")

        return "\n".join(lineas)


    def visitDeclaracionPin(self, ctx):
        nombre = ctx.identificador().getText()
        valor_ctx = ctx.valorPin()
        if valor_ctx.NUMERO():
            valor = valor_ctx.NUMERO().getText()
        elif valor_ctx.PIN_ANALOGICO():
            valor = valor_ctx.PIN_ANALOGICO().getText()
        else:
            valor = "0"
        self.pines[nombre] = valor
        return None

    def visitConfiguracionPin(self, ctx):
        pin = ctx.referenciaPin().getText()
        modo = "OUTPUT" if ctx.SALIDA() else "INPUT"
        self.configuraciones.append(f"pinMode({pin}, {modo});")
        return None

    def visitEscrituraPin(self, ctx):
        pin = ctx.referenciaPin().getText()
        valor = "HIGH" if ctx.ENCENDER() else "LOW"
        self.codigo.append(f"digitalWrite({pin}, {valor});")
        return None

    def visitLecturaPin(self, ctx):
        pin = ctx.referenciaPin().getText()
        simbolo = self.tabla.buscar(pin)
        if simbolo and simbolo.tipo == 'analogico':
            funcion = "analogRead"
        else:
            funcion = "digitalRead"

        if ctx.identificador():
            var = ctx.identificador().getText()
            self.codigo.append(f"int {var} = {funcion}({pin});")
        else:
            self.codigo.append(f"{funcion}({pin});")
        return None

    def visitRetardo(self, ctx):
        ms = ctx.NUMERO().getText()
        self.codigo.append(f"delay({ms});")
        return None

    def visitDeclaracionVariable(self, ctx):
        nombre = ctx.identificador().getText()
        expr = ctx.expresion().getText()
        self.codigo.append(f"int {nombre} = {expr};")
        return None

    def visitAsignacion(self, ctx):
        nombre = ctx.identificador().getText()
        expr = ctx.expresion().getText()
        self.codigo.append(f"{nombre} = {expr};")
        return None

    def visitAsignacionVariable(self, ctx):
        return self.visitAsignacion(ctx)

    def visitSentenciaSi(self, ctx):
        condicion = ctx.expresion().getText()
        self.codigo.append(f"if ({condicion}) {{")
        self._visitar_bloque(ctx.bloqueSi(0))
        if len(ctx.bloqueSi()) > 1:
            self.codigo.append("} else {")
            self._visitar_bloque(ctx.bloqueSi(1))
        self.codigo.append("}")
        return None

    def visitSentenciaMientras(self, ctx):
        condicion = ctx.expresion().getText()
        self.codigo.append(f"while ({condicion}) {{")
        self._visitar_bloque(ctx.bloqueSi())
        self.codigo.append("}")
        return None

    def visitSentenciaPara(self, ctx):
        init_ctx = ctx.inicializacionPara()
        nombre = init_ctx.identificador().getText()
        valor = init_ctx.expresion().getText()
        init = f"int {nombre} = {valor}"
        
        cond = ctx.expresion().getText()
        inc = ctx.incrementoPara().getText()
        
        self.codigo.append(f"for ({init}; {cond}; {inc}) {{")
        self._visitar_bloque(ctx.bloqueSi())
        self.codigo.append("}")
        return None

    def visitSentenciaRepetir(self, ctx):
        self.codigo.append("do {")
        self._visitar_bloque(ctx.bloqueSi())
        condicion = ctx.expresion().getText()
        self.codigo.append(f"}} while (!({condicion}));")
        return None

    def visitSentenciaImprimir(self, ctx):
        expr = ctx.expresion().getText()
        self.codigo.append(f'Serial.println({expr});')
        return None


    def _visitar_bloque(self, ctx_bloque):
        if hasattr(ctx_bloque, 'sentencia') and callable(ctx_bloque.sentencia):
            for sent in ctx_bloque.sentencia():
                self.visit(sent)
        else:
            self.visit(ctx_bloque)