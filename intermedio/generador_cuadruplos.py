from gramatica.generados.ArduinoDSLVisitor import ArduinoDSLVisitor
from gramatica.generados.ArduinoDSLParser import ArduinoDSLParser
from gramatica.tabla_simbolos import TablaSimbolos


class GeneradorCuadruplos(ArduinoDSLVisitor):

    def __init__(self, tabla: TablaSimbolos):
        self.tabla = tabla
        self.cuadruplos = []
        self.temp_counter = 0
        self.label_counter = 0
        self.funciones = {}
        self.contexto_funcion = None
        self._retorno_emitido = False

    def visitPrograma(self, ctx):
        self.emitir('begin', '_', '_', '_')
        for sentencia in ctx.sentencia():
            self.visit(sentencia)
        self.emitir('end', '_', '_', '_')
        return self.cuadruplos

    def visitSentencia(self, ctx):
        return self.visitChildren(ctx)

    def visitDeclaracionPin(self, ctx):
        nombre = ctx.identificador().getText()
        simbolo = self.tabla.buscar(nombre)
        if simbolo is not None:
            pin_fisico, tipo = simbolo.pin_fisico, simbolo.tipo
        else:
            tipo = 'digital' if ctx.DIGITAL() else 'analogico'
            v = ctx.valorPin()
            pin_fisico = int(v.NUMERO().getText()) if v.NUMERO() else v.PIN_ANALOGICO().getText()
        self.emitir('decl', nombre, pin_fisico, tipo)

    def visitConfiguracionPin(self, ctx):
        nombre = self._nombre_ref(ctx.referenciaPin())
        modo = 'entrada' if ctx.ENTRADA() else 'salida'
        self.emitir('config', nombre, modo, '_')

    def visitEscrituraPin(self, ctx):
        nombre = self._nombre_ref(ctx.referenciaPin())
        valor = 1 if ctx.ENCENDER() else 0
        self.emitir('write', nombre, valor, '_')

    def visitLecturaPin(self, ctx):
        nombre = self._nombre_ref(ctx.referenciaPin())
        destino = ctx.identificador().getText() if ctx.identificador() else self.nuevo_temp()
        self.emitir('read', nombre, '_', destino)

    def visitRetardo(self, ctx):
        self.emitir('delay', int(ctx.NUMERO().getText()), '_', '_')

    def visitDeclaracionVariable(self, ctx):
        nombre = ctx.identificador().getText()
        valor = self.visit(ctx.expresion())
        self.emitir('var', nombre, valor, '_')

    def visitAsignacion(self, ctx):
        nombre = ctx.identificador().getText()
        valor = self.visit(ctx.expresion())
        self.emitir('=', valor, '_', nombre)

    def visitAsignacionVariable(self, ctx):
        nombre = ctx.identificador().getText()
        valor = self.visit(ctx.expresion())
        self.emitir('var', nombre, valor, '_')

    def visitExpresion(self, ctx):
        return self.visit(ctx.expresionRelacional())

    def visitExpresionRelacional(self, ctx):
        izq = self.visit(ctx.expresionAritmetica(0))
        for i in range(1, len(ctx.expresionAritmetica())):
            der = self.visit(ctx.expresionAritmetica(i))
            op_token = ctx.getChild(2 * i - 1)
            op = self._op_relacional(op_token)
            t = self.nuevo_temp()
            self.emitir(op, izq, der, t)
            izq = t
        return izq

    def visitExpresionAritmetica(self, ctx):
        izq = self.visit(ctx.expresionTermino(0))
        for i in range(1, len(ctx.expresionTermino())):
            der = self.visit(ctx.expresionTermino(i))
            op_token = ctx.getChild(2 * i - 1)
            op = '+' if op_token.symbol.type == ArduinoDSLParser.MAS else '-'
            t = self.nuevo_temp()
            self.emitir(op, izq, der, t)
            izq = t
        return izq

    def visitExpresionTermino(self, ctx):
        izq = self.visit(ctx.expresionFactor(0))
        for i in range(1, len(ctx.expresionFactor())):
            der = self.visit(ctx.expresionFactor(i))
            op_token = ctx.getChild(2 * i - 1)
            op = '*' if op_token.symbol.type == ArduinoDSLParser.POR else '/'
            t = self.nuevo_temp()
            self.emitir(op, izq, der, t)
            izq = t
        return izq

    def visitExpresionFactor(self, ctx):
        if ctx.PAREN_IZQ():
            return self.visit(ctx.expresion())
        if ctx.NUMERO():
            return int(ctx.NUMERO().getText())
        if ctx.PIN_ANALOGICO():
            return ctx.PIN_ANALOGICO().getText()
        if ctx.llamadaFuncion():
            return self.visit(ctx.llamadaFuncion())
        if ctx.identificador():
            return ctx.identificador().getText()
        return '_'

    def visitDeclaracionFuncion(self, ctx):
        nombre = ctx.identificador().getText()
        label_inicio = self.nueva_label(f"func_{nombre}")
        label_fin = self.nueva_label(f"fin_func_{nombre}")

        params = []
        if ctx.listaParametros():
            params = [id_.getText() for id_ in ctx.listaParametros().identificador()]

        self.emitir('goto', '_', '_', label_fin)
        self.emitir('func', nombre, ','.join(params) or '_', label_inicio)
        self.emitir('label', '_', '_', label_inicio)

        self.contexto_funcion = nombre
        self._retorno_emitido = False
        for sentencia in ctx.bloqueFin().sentencia():
            self.visit(sentencia)
        if not self._retorno_emitido:
            self.emitir('ret', '_', '_', '_')

        self.contexto_funcion = None
        self._retorno_emitido = False
        self.emitir('label', '_', '_', label_fin)

    def visitLlamadaFuncion(self, ctx):
        nombre = ctx.identificador().getText()
        args = []
        if ctx.listaArgumentos():
            for expr in ctx.listaArgumentos().expresion():
                args.append(self.visit(expr))
        for a in args:
            self.emitir('param', a, '_', '_')
        t = self.nuevo_temp()
        self.emitir('call', nombre, len(args), t)
        return t

    def visitRetorno(self, ctx):
        if ctx.expresion():
            valor = self.visit(ctx.expresion())
        else:
            valor = '_'
        self.emitir('ret', valor, '_', '_')
        self._retorno_emitido = True

    def visitSentenciaSi(self, ctx):
        cond = self.visit(ctx.expresion())
        label_si = self.nueva_label('si')
        label_sino = self.nueva_label('sino')
        label_fin = self.nueva_label('fin_si')

        self.emitir('ifFalse', cond, '_', label_sino)
        self.emitir('label', '_', '_', label_si)
        self._visitar_bloque(ctx.bloqueSi(0))
        self.emitir('goto', '_', '_', label_fin)

        self.emitir('label', '_', '_', label_sino)
        if ctx.SINO():
            self._visitar_bloque(ctx.bloqueSi(1))
        self.emitir('label', '_', '_', label_fin)

    def visitSentenciaMientras(self, ctx):
        label_inicio = self.nueva_label('while')
        label_cuerpo = self.nueva_label('cuerpo_while')
        label_fin = self.nueva_label('fin_while')

        self.emitir('label', '_', '_', label_inicio)
        cond = self.visit(ctx.expresion())
        self.emitir('ifFalse', cond, '_', label_fin)
        self.emitir('label', '_', '_', label_cuerpo)

        self._visitar_bloque(ctx.bloqueSi())

        self.emitir('goto', '_', '_', label_inicio)
        self.emitir('label', '_', '_', label_fin)

    def visitSentenciaPara(self, ctx):
        init = ctx.inicializacionPara()
        nombre = init.identificador().getText()
        if init.VAR():
            valor = self.visit(init.expresion())
            self.emitir('var', nombre, valor, '_')
        else:
            valor = self.visit(init.expresion())
            self.emitir('=', valor, '_', nombre)

        label_inicio = self.nueva_label('for')
        label_cuerpo = self.nueva_label('cuerpo_for')
        label_fin = self.nueva_label('fin_for')

        self.emitir('label', '_', '_', label_inicio)
        cond = self.visit(ctx.expresion())
        self.emitir('ifFalse', cond, '_', label_fin)
        self.emitir('label', '_', '_', label_cuerpo)

        self._visitar_bloque(ctx.bloqueSi())

        inc = ctx.incrementoPara()
        valor = self.visit(inc.expresion())
        self.emitir('=', valor, '_', inc.identificador().getText())
        self.emitir('goto', '_', '_', label_inicio)
        self.emitir('label', '_', '_', label_fin)

    def visitSentenciaRepetir(self, ctx):
        label_inicio = self.nueva_label('repeat')
        label_fin = self.nueva_label('fin_repeat')

        self.emitir('label', '_', '_', label_inicio)
        self._visitar_bloque(ctx.bloqueSi())
        cond = self.visit(ctx.expresion())
        self.emitir('ifFalse', cond, '_', label_inicio)
        self.emitir('label', '_', '_', label_fin)

    def visitSentenciaImprimir(self, ctx):
        valor = self.visit(ctx.expresion())
        self.emitir('print', valor, '_', '_')

    def _visitar_bloque(self, bloque):
        for sentencia in bloque.sentencia():
            self.visit(sentencia)

    def emitir(self, op, arg1, arg2, resultado):
        self.cuadruplos.append((op, arg1, arg2, resultado))

    def nuevo_temp(self):
        self.temp_counter += 1
        return f"t{self.temp_counter}"

    def nueva_label(self, prefijo):
        self.label_counter += 1
        return f"{prefijo}{self.label_counter}"

    def _nombre_ref(self, ref_ctx):
        if ref_ctx.identificador():
            return ref_ctx.identificador().getText()
        if ref_ctx.NUMERO():
            return ref_ctx.NUMERO().getText()
        if ref_ctx.PIN_ANALOGICO():
            return ref_ctx.PIN_ANALOGICO().getText()
        return '_'

    def _op_relacional(self, token):
        t = token.symbol.type
        return {
            ArduinoDSLParser.IGUAL: '==',
            ArduinoDSLParser.DISTINTO: '!=',
            ArduinoDSLParser.MENOR: '<',
            ArduinoDSLParser.MAYOR: '>',
            ArduinoDSLParser.MENOR_IGUAL: '<=',
            ArduinoDSLParser.MAYOR_IGUAL: '>=',
        }[t]

def imprimir_cuadruplos(cuadruplos):
    print("\nCÓDIGO INTERMEDIO (CUÁDRUPLOS)")
    print("=" * 78)
    print(f"{'#':<4} {'OP':<10} {'ARG1':<18} {'ARG2':<18} {'RESULTADO':<18}")
    print("-" * 78)
    for i, (op, a1, a2, res) in enumerate(cuadruplos):
        print(f"{i:<4} {op:<10} {str(a1):<18} {str(a2):<18} {str(res):<18}")
    print("=" * 78)
    print(f"Total: {len(cuadruplos)} cuádruplos")