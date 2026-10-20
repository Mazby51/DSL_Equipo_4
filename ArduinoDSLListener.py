# Generated from ArduinoDSL.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .ArduinoDSLParser import ArduinoDSLParser
else:
    from ArduinoDSLParser import ArduinoDSLParser

# This class defines a complete listener for a parse tree produced by ArduinoDSLParser.
class ArduinoDSLListener(ParseTreeListener):

    # Enter a parse tree produced by ArduinoDSLParser#programa.
    def enterPrograma(self, ctx:ArduinoDSLParser.ProgramaContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#programa.
    def exitPrograma(self, ctx:ArduinoDSLParser.ProgramaContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#sentencia.
    def enterSentencia(self, ctx:ArduinoDSLParser.SentenciaContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#sentencia.
    def exitSentencia(self, ctx:ArduinoDSLParser.SentenciaContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#declaracionPin.
    def enterDeclaracionPin(self, ctx:ArduinoDSLParser.DeclaracionPinContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#declaracionPin.
    def exitDeclaracionPin(self, ctx:ArduinoDSLParser.DeclaracionPinContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#valorPin.
    def enterValorPin(self, ctx:ArduinoDSLParser.ValorPinContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#valorPin.
    def exitValorPin(self, ctx:ArduinoDSLParser.ValorPinContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#configuracionPin.
    def enterConfiguracionPin(self, ctx:ArduinoDSLParser.ConfiguracionPinContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#configuracionPin.
    def exitConfiguracionPin(self, ctx:ArduinoDSLParser.ConfiguracionPinContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#escrituraPin.
    def enterEscrituraPin(self, ctx:ArduinoDSLParser.EscrituraPinContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#escrituraPin.
    def exitEscrituraPin(self, ctx:ArduinoDSLParser.EscrituraPinContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#lecturaPin.
    def enterLecturaPin(self, ctx:ArduinoDSLParser.LecturaPinContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#lecturaPin.
    def exitLecturaPin(self, ctx:ArduinoDSLParser.LecturaPinContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#retardo.
    def enterRetardo(self, ctx:ArduinoDSLParser.RetardoContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#retardo.
    def exitRetardo(self, ctx:ArduinoDSLParser.RetardoContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#referenciaPin.
    def enterReferenciaPin(self, ctx:ArduinoDSLParser.ReferenciaPinContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#referenciaPin.
    def exitReferenciaPin(self, ctx:ArduinoDSLParser.ReferenciaPinContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#identificador.
    def enterIdentificador(self, ctx:ArduinoDSLParser.IdentificadorContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#identificador.
    def exitIdentificador(self, ctx:ArduinoDSLParser.IdentificadorContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#declaracionVariable.
    def enterDeclaracionVariable(self, ctx:ArduinoDSLParser.DeclaracionVariableContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#declaracionVariable.
    def exitDeclaracionVariable(self, ctx:ArduinoDSLParser.DeclaracionVariableContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#asignacion.
    def enterAsignacion(self, ctx:ArduinoDSLParser.AsignacionContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#asignacion.
    def exitAsignacion(self, ctx:ArduinoDSLParser.AsignacionContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#asignacionVariable.
    def enterAsignacionVariable(self, ctx:ArduinoDSLParser.AsignacionVariableContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#asignacionVariable.
    def exitAsignacionVariable(self, ctx:ArduinoDSLParser.AsignacionVariableContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#expresion.
    def enterExpresion(self, ctx:ArduinoDSLParser.ExpresionContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#expresion.
    def exitExpresion(self, ctx:ArduinoDSLParser.ExpresionContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#expresionRelacional.
    def enterExpresionRelacional(self, ctx:ArduinoDSLParser.ExpresionRelacionalContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#expresionRelacional.
    def exitExpresionRelacional(self, ctx:ArduinoDSLParser.ExpresionRelacionalContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#expresionAritmetica.
    def enterExpresionAritmetica(self, ctx:ArduinoDSLParser.ExpresionAritmeticaContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#expresionAritmetica.
    def exitExpresionAritmetica(self, ctx:ArduinoDSLParser.ExpresionAritmeticaContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#expresionTermino.
    def enterExpresionTermino(self, ctx:ArduinoDSLParser.ExpresionTerminoContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#expresionTermino.
    def exitExpresionTermino(self, ctx:ArduinoDSLParser.ExpresionTerminoContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#expresionFactor.
    def enterExpresionFactor(self, ctx:ArduinoDSLParser.ExpresionFactorContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#expresionFactor.
    def exitExpresionFactor(self, ctx:ArduinoDSLParser.ExpresionFactorContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#declaracionFuncion.
    def enterDeclaracionFuncion(self, ctx:ArduinoDSLParser.DeclaracionFuncionContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#declaracionFuncion.
    def exitDeclaracionFuncion(self, ctx:ArduinoDSLParser.DeclaracionFuncionContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#listaParametros.
    def enterListaParametros(self, ctx:ArduinoDSLParser.ListaParametrosContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#listaParametros.
    def exitListaParametros(self, ctx:ArduinoDSLParser.ListaParametrosContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#llamadaFuncion.
    def enterLlamadaFuncion(self, ctx:ArduinoDSLParser.LlamadaFuncionContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#llamadaFuncion.
    def exitLlamadaFuncion(self, ctx:ArduinoDSLParser.LlamadaFuncionContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#listaArgumentos.
    def enterListaArgumentos(self, ctx:ArduinoDSLParser.ListaArgumentosContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#listaArgumentos.
    def exitListaArgumentos(self, ctx:ArduinoDSLParser.ListaArgumentosContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#retorno.
    def enterRetorno(self, ctx:ArduinoDSLParser.RetornoContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#retorno.
    def exitRetorno(self, ctx:ArduinoDSLParser.RetornoContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#bloqueFin.
    def enterBloqueFin(self, ctx:ArduinoDSLParser.BloqueFinContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#bloqueFin.
    def exitBloqueFin(self, ctx:ArduinoDSLParser.BloqueFinContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#sentenciaSi.
    def enterSentenciaSi(self, ctx:ArduinoDSLParser.SentenciaSiContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#sentenciaSi.
    def exitSentenciaSi(self, ctx:ArduinoDSLParser.SentenciaSiContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#bloqueSi.
    def enterBloqueSi(self, ctx:ArduinoDSLParser.BloqueSiContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#bloqueSi.
    def exitBloqueSi(self, ctx:ArduinoDSLParser.BloqueSiContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#sentenciaMientras.
    def enterSentenciaMientras(self, ctx:ArduinoDSLParser.SentenciaMientrasContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#sentenciaMientras.
    def exitSentenciaMientras(self, ctx:ArduinoDSLParser.SentenciaMientrasContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#sentenciaPara.
    def enterSentenciaPara(self, ctx:ArduinoDSLParser.SentenciaParaContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#sentenciaPara.
    def exitSentenciaPara(self, ctx:ArduinoDSLParser.SentenciaParaContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#inicializacionPara.
    def enterInicializacionPara(self, ctx:ArduinoDSLParser.InicializacionParaContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#inicializacionPara.
    def exitInicializacionPara(self, ctx:ArduinoDSLParser.InicializacionParaContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#incrementoPara.
    def enterIncrementoPara(self, ctx:ArduinoDSLParser.IncrementoParaContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#incrementoPara.
    def exitIncrementoPara(self, ctx:ArduinoDSLParser.IncrementoParaContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#sentenciaRepetir.
    def enterSentenciaRepetir(self, ctx:ArduinoDSLParser.SentenciaRepetirContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#sentenciaRepetir.
    def exitSentenciaRepetir(self, ctx:ArduinoDSLParser.SentenciaRepetirContext):
        pass


    # Enter a parse tree produced by ArduinoDSLParser#sentenciaImprimir.
    def enterSentenciaImprimir(self, ctx:ArduinoDSLParser.SentenciaImprimirContext):
        pass

    # Exit a parse tree produced by ArduinoDSLParser#sentenciaImprimir.
    def exitSentenciaImprimir(self, ctx:ArduinoDSLParser.SentenciaImprimirContext):
        pass



del ArduinoDSLParser