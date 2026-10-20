# Generated from ArduinoDSL.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .ArduinoDSLParser import ArduinoDSLParser
else:
    from ArduinoDSLParser import ArduinoDSLParser

# This class defines a complete generic visitor for a parse tree produced by ArduinoDSLParser.

class ArduinoDSLVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by ArduinoDSLParser#programa.
    def visitPrograma(self, ctx:ArduinoDSLParser.ProgramaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#sentencia.
    def visitSentencia(self, ctx:ArduinoDSLParser.SentenciaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#declaracionPin.
    def visitDeclaracionPin(self, ctx:ArduinoDSLParser.DeclaracionPinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#valorPin.
    def visitValorPin(self, ctx:ArduinoDSLParser.ValorPinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#configuracionPin.
    def visitConfiguracionPin(self, ctx:ArduinoDSLParser.ConfiguracionPinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#escrituraPin.
    def visitEscrituraPin(self, ctx:ArduinoDSLParser.EscrituraPinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#lecturaPin.
    def visitLecturaPin(self, ctx:ArduinoDSLParser.LecturaPinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#retardo.
    def visitRetardo(self, ctx:ArduinoDSLParser.RetardoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#referenciaPin.
    def visitReferenciaPin(self, ctx:ArduinoDSLParser.ReferenciaPinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#identificador.
    def visitIdentificador(self, ctx:ArduinoDSLParser.IdentificadorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#declaracionVariable.
    def visitDeclaracionVariable(self, ctx:ArduinoDSLParser.DeclaracionVariableContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#asignacion.
    def visitAsignacion(self, ctx:ArduinoDSLParser.AsignacionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#asignacionVariable.
    def visitAsignacionVariable(self, ctx:ArduinoDSLParser.AsignacionVariableContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#expresion.
    def visitExpresion(self, ctx:ArduinoDSLParser.ExpresionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#expresionRelacional.
    def visitExpresionRelacional(self, ctx:ArduinoDSLParser.ExpresionRelacionalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#expresionAritmetica.
    def visitExpresionAritmetica(self, ctx:ArduinoDSLParser.ExpresionAritmeticaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#expresionTermino.
    def visitExpresionTermino(self, ctx:ArduinoDSLParser.ExpresionTerminoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#expresionFactor.
    def visitExpresionFactor(self, ctx:ArduinoDSLParser.ExpresionFactorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#declaracionFuncion.
    def visitDeclaracionFuncion(self, ctx:ArduinoDSLParser.DeclaracionFuncionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#listaParametros.
    def visitListaParametros(self, ctx:ArduinoDSLParser.ListaParametrosContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#llamadaFuncion.
    def visitLlamadaFuncion(self, ctx:ArduinoDSLParser.LlamadaFuncionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#listaArgumentos.
    def visitListaArgumentos(self, ctx:ArduinoDSLParser.ListaArgumentosContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#retorno.
    def visitRetorno(self, ctx:ArduinoDSLParser.RetornoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#bloqueFin.
    def visitBloqueFin(self, ctx:ArduinoDSLParser.BloqueFinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#sentenciaSi.
    def visitSentenciaSi(self, ctx:ArduinoDSLParser.SentenciaSiContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#bloqueSi.
    def visitBloqueSi(self, ctx:ArduinoDSLParser.BloqueSiContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#sentenciaMientras.
    def visitSentenciaMientras(self, ctx:ArduinoDSLParser.SentenciaMientrasContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#sentenciaPara.
    def visitSentenciaPara(self, ctx:ArduinoDSLParser.SentenciaParaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#inicializacionPara.
    def visitInicializacionPara(self, ctx:ArduinoDSLParser.InicializacionParaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#incrementoPara.
    def visitIncrementoPara(self, ctx:ArduinoDSLParser.IncrementoParaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#sentenciaRepetir.
    def visitSentenciaRepetir(self, ctx:ArduinoDSLParser.SentenciaRepetirContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoDSLParser#sentenciaImprimir.
    def visitSentenciaImprimir(self, ctx:ArduinoDSLParser.SentenciaImprimirContext):
        return self.visitChildren(ctx)



del ArduinoDSLParser