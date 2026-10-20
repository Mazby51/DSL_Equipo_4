# Generated from ArduinoDSL.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,47,292,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        2,27,7,27,2,28,7,28,2,29,7,29,2,30,7,30,2,31,7,31,1,0,1,0,5,0,67,
        8,0,10,0,12,0,70,9,0,1,0,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
        1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3,1,93,8,1,1,2,1,2,1,2,1,
        2,1,2,1,2,1,2,1,3,1,3,1,4,1,4,1,4,1,4,1,4,1,4,1,5,1,5,1,5,1,5,1,
        6,1,6,1,6,1,6,3,6,118,8,6,1,6,1,6,1,7,1,7,1,7,1,7,1,8,1,8,1,8,3,
        8,129,8,8,1,9,1,9,1,10,1,10,1,10,1,10,1,10,1,10,1,11,1,11,1,11,1,
        11,1,11,1,12,1,12,1,12,1,12,1,12,1,12,1,13,1,13,1,14,1,14,1,14,5,
        14,155,8,14,10,14,12,14,158,9,14,1,15,1,15,1,15,5,15,163,8,15,10,
        15,12,15,166,9,15,1,16,1,16,1,16,5,16,171,8,16,10,16,12,16,174,9,
        16,1,17,1,17,1,17,1,17,1,17,1,17,1,17,1,17,3,17,184,8,17,1,18,1,
        18,1,18,1,18,3,18,190,8,18,1,18,1,18,1,18,1,19,1,19,1,19,5,19,198,
        8,19,10,19,12,19,201,9,19,1,20,1,20,1,20,3,20,206,8,20,1,20,1,20,
        1,21,1,21,1,21,5,21,213,8,21,10,21,12,21,216,9,21,1,22,1,22,3,22,
        220,8,22,1,22,1,22,1,23,1,23,5,23,226,8,23,10,23,12,23,229,9,23,
        1,23,1,23,1,24,1,24,1,24,1,24,1,24,1,24,1,24,3,24,240,8,24,1,25,
        1,25,5,25,244,8,25,10,25,12,25,247,9,25,1,25,1,25,3,25,251,8,25,
        1,26,1,26,1,26,1,26,1,26,1,26,1,27,1,27,1,27,1,27,1,27,1,27,1,27,
        1,27,1,27,1,27,1,28,3,28,270,8,28,1,28,1,28,1,28,1,28,1,29,1,29,
        1,29,1,29,1,30,1,30,1,30,1,30,1,30,1,30,1,30,1,30,1,31,1,31,1,31,
        1,31,1,31,0,0,32,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,
        36,38,40,42,44,46,48,50,52,54,56,58,60,62,0,7,1,0,4,5,1,0,42,43,
        1,0,8,9,1,0,10,11,1,0,25,30,1,0,31,32,1,0,33,34,295,0,64,1,0,0,0,
        2,92,1,0,0,0,4,94,1,0,0,0,6,101,1,0,0,0,8,103,1,0,0,0,10,109,1,0,
        0,0,12,113,1,0,0,0,14,121,1,0,0,0,16,128,1,0,0,0,18,130,1,0,0,0,
        20,132,1,0,0,0,22,138,1,0,0,0,24,143,1,0,0,0,26,149,1,0,0,0,28,151,
        1,0,0,0,30,159,1,0,0,0,32,167,1,0,0,0,34,183,1,0,0,0,36,185,1,0,
        0,0,38,194,1,0,0,0,40,202,1,0,0,0,42,209,1,0,0,0,44,217,1,0,0,0,
        46,223,1,0,0,0,48,232,1,0,0,0,50,250,1,0,0,0,52,252,1,0,0,0,54,258,
        1,0,0,0,56,269,1,0,0,0,58,275,1,0,0,0,60,279,1,0,0,0,62,287,1,0,
        0,0,64,68,5,1,0,0,65,67,3,2,1,0,66,65,1,0,0,0,67,70,1,0,0,0,68,66,
        1,0,0,0,68,69,1,0,0,0,69,71,1,0,0,0,70,68,1,0,0,0,71,72,5,2,0,0,
        72,73,5,0,0,1,73,1,1,0,0,0,74,93,3,4,2,0,75,93,3,20,10,0,76,93,3,
        8,4,0,77,93,3,10,5,0,78,93,3,12,6,0,79,93,3,14,7,0,80,93,3,22,11,
        0,81,93,3,24,12,0,82,93,3,48,24,0,83,93,3,52,26,0,84,93,3,54,27,
        0,85,93,3,60,30,0,86,87,3,40,20,0,87,88,5,41,0,0,88,93,1,0,0,0,89,
        93,3,36,18,0,90,93,3,44,22,0,91,93,3,62,31,0,92,74,1,0,0,0,92,75,
        1,0,0,0,92,76,1,0,0,0,92,77,1,0,0,0,92,78,1,0,0,0,92,79,1,0,0,0,
        92,80,1,0,0,0,92,81,1,0,0,0,92,82,1,0,0,0,92,83,1,0,0,0,92,84,1,
        0,0,0,92,85,1,0,0,0,92,86,1,0,0,0,92,89,1,0,0,0,92,90,1,0,0,0,92,
        91,1,0,0,0,93,3,1,0,0,0,94,95,5,3,0,0,95,96,7,0,0,0,96,97,3,18,9,
        0,97,98,5,40,0,0,98,99,3,6,3,0,99,100,5,41,0,0,100,5,1,0,0,0,101,
        102,7,1,0,0,102,7,1,0,0,0,103,104,5,6,0,0,104,105,3,16,8,0,105,106,
        5,7,0,0,106,107,7,2,0,0,107,108,5,41,0,0,108,9,1,0,0,0,109,110,7,
        3,0,0,110,111,3,16,8,0,111,112,5,41,0,0,112,11,1,0,0,0,113,114,5,
        12,0,0,114,117,3,16,8,0,115,116,5,13,0,0,116,118,3,18,9,0,117,115,
        1,0,0,0,117,118,1,0,0,0,118,119,1,0,0,0,119,120,5,41,0,0,120,13,
        1,0,0,0,121,122,5,14,0,0,122,123,5,43,0,0,123,124,5,41,0,0,124,15,
        1,0,0,0,125,129,3,18,9,0,126,129,5,43,0,0,127,129,5,42,0,0,128,125,
        1,0,0,0,128,126,1,0,0,0,128,127,1,0,0,0,129,17,1,0,0,0,130,131,5,
        44,0,0,131,19,1,0,0,0,132,133,5,15,0,0,133,134,3,18,9,0,134,135,
        5,40,0,0,135,136,3,26,13,0,136,137,5,41,0,0,137,21,1,0,0,0,138,139,
        3,18,9,0,139,140,5,40,0,0,140,141,3,26,13,0,141,142,5,41,0,0,142,
        23,1,0,0,0,143,144,5,15,0,0,144,145,3,18,9,0,145,146,5,40,0,0,146,
        147,3,26,13,0,147,148,5,41,0,0,148,25,1,0,0,0,149,150,3,28,14,0,
        150,27,1,0,0,0,151,156,3,30,15,0,152,153,7,4,0,0,153,155,3,30,15,
        0,154,152,1,0,0,0,155,158,1,0,0,0,156,154,1,0,0,0,156,157,1,0,0,
        0,157,29,1,0,0,0,158,156,1,0,0,0,159,164,3,32,16,0,160,161,7,5,0,
        0,161,163,3,32,16,0,162,160,1,0,0,0,163,166,1,0,0,0,164,162,1,0,
        0,0,164,165,1,0,0,0,165,31,1,0,0,0,166,164,1,0,0,0,167,172,3,34,
        17,0,168,169,7,6,0,0,169,171,3,34,17,0,170,168,1,0,0,0,171,174,1,
        0,0,0,172,170,1,0,0,0,172,173,1,0,0,0,173,33,1,0,0,0,174,172,1,0,
        0,0,175,176,5,35,0,0,176,177,3,26,13,0,177,178,5,36,0,0,178,184,
        1,0,0,0,179,184,5,43,0,0,180,184,5,42,0,0,181,184,3,40,20,0,182,
        184,3,18,9,0,183,175,1,0,0,0,183,179,1,0,0,0,183,180,1,0,0,0,183,
        181,1,0,0,0,183,182,1,0,0,0,184,35,1,0,0,0,185,186,5,22,0,0,186,
        187,3,18,9,0,187,189,5,35,0,0,188,190,3,38,19,0,189,188,1,0,0,0,
        189,190,1,0,0,0,190,191,1,0,0,0,191,192,5,36,0,0,192,193,3,46,23,
        0,193,37,1,0,0,0,194,199,3,18,9,0,195,196,5,39,0,0,196,198,3,18,
        9,0,197,195,1,0,0,0,198,201,1,0,0,0,199,197,1,0,0,0,199,200,1,0,
        0,0,200,39,1,0,0,0,201,199,1,0,0,0,202,203,3,18,9,0,203,205,5,35,
        0,0,204,206,3,42,21,0,205,204,1,0,0,0,205,206,1,0,0,0,206,207,1,
        0,0,0,207,208,5,36,0,0,208,41,1,0,0,0,209,214,3,26,13,0,210,211,
        5,39,0,0,211,213,3,26,13,0,212,210,1,0,0,0,213,216,1,0,0,0,214,212,
        1,0,0,0,214,215,1,0,0,0,215,43,1,0,0,0,216,214,1,0,0,0,217,219,5,
        23,0,0,218,220,3,26,13,0,219,218,1,0,0,0,219,220,1,0,0,0,220,221,
        1,0,0,0,221,222,5,41,0,0,222,45,1,0,0,0,223,227,5,37,0,0,224,226,
        3,2,1,0,225,224,1,0,0,0,226,229,1,0,0,0,227,225,1,0,0,0,227,228,
        1,0,0,0,228,230,1,0,0,0,229,227,1,0,0,0,230,231,5,38,0,0,231,47,
        1,0,0,0,232,233,5,16,0,0,233,234,5,35,0,0,234,235,3,26,13,0,235,
        236,5,36,0,0,236,239,3,50,25,0,237,238,5,17,0,0,238,240,3,50,25,
        0,239,237,1,0,0,0,239,240,1,0,0,0,240,49,1,0,0,0,241,245,5,37,0,
        0,242,244,3,2,1,0,243,242,1,0,0,0,244,247,1,0,0,0,245,243,1,0,0,
        0,245,246,1,0,0,0,246,248,1,0,0,0,247,245,1,0,0,0,248,251,5,38,0,
        0,249,251,3,2,1,0,250,241,1,0,0,0,250,249,1,0,0,0,251,51,1,0,0,0,
        252,253,5,18,0,0,253,254,5,35,0,0,254,255,3,26,13,0,255,256,5,36,
        0,0,256,257,3,50,25,0,257,53,1,0,0,0,258,259,5,19,0,0,259,260,5,
        35,0,0,260,261,3,56,28,0,261,262,5,41,0,0,262,263,3,26,13,0,263,
        264,5,41,0,0,264,265,3,58,29,0,265,266,5,36,0,0,266,267,3,50,25,
        0,267,55,1,0,0,0,268,270,5,15,0,0,269,268,1,0,0,0,269,270,1,0,0,
        0,270,271,1,0,0,0,271,272,3,18,9,0,272,273,5,40,0,0,273,274,3,26,
        13,0,274,57,1,0,0,0,275,276,3,18,9,0,276,277,5,40,0,0,277,278,3,
        26,13,0,278,59,1,0,0,0,279,280,5,20,0,0,280,281,3,50,25,0,281,282,
        5,21,0,0,282,283,5,35,0,0,283,284,3,26,13,0,284,285,5,36,0,0,285,
        286,5,41,0,0,286,61,1,0,0,0,287,288,5,24,0,0,288,289,3,26,13,0,289,
        290,5,41,0,0,290,63,1,0,0,0,18,68,92,117,128,156,164,172,183,189,
        199,205,214,219,227,239,245,250,269
    ]

class ArduinoDSLParser ( Parser ):

    grammarFileName = "ArduinoDSL.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'inicio'", "'fin'", "'pin'", "'digital'", 
                     "'analogico'", "'configurar'", "'como'", "'entrada'", 
                     "'salida'", "'encender'", "'apagar'", "'leer'", "'en'", 
                     "'esperar'", "'var'", "'si'", "'sino'", "'mientras'", 
                     "'para'", "'repetir'", "'hasta'", "'funcion'", "'retornar'", 
                     "'imprimir'", "'=='", "'!='", "'<='", "'>='", "'<'", 
                     "'>'", "'+'", "'-'", "'*'", "'/'", "'('", "')'", "'{'", 
                     "'}'", "','", "'='", "';'" ]

    symbolicNames = [ "<INVALID>", "INICIO", "FIN", "PIN", "DIGITAL", "ANALOGICO", 
                      "CONFIGURAR", "COMO", "ENTRADA", "SALIDA", "ENCENDER", 
                      "APAGAR", "LEER", "EN", "ESPERAR", "VAR", "SI", "SINO", 
                      "MIENTRAS", "PARA", "REPETIR", "HASTA", "FUNCION", 
                      "RETORNAR", "IMPRIMIR", "IGUAL", "DISTINTO", "MENOR_IGUAL", 
                      "MAYOR_IGUAL", "MENOR", "MAYOR", "MAS", "MENOS", "POR", 
                      "ENTRE", "PAREN_IZQ", "PAREN_DER", "LLAVE_IZQ", "LLAVE_DER", 
                      "COMA", "ASIGNAR", "PUNTO_COMA", "PIN_ANALOGICO", 
                      "NUMERO", "ID", "COMENTARIO_LINEA", "COMENTARIO_BLOQUE", 
                      "ESPACIO" ]

    RULE_programa = 0
    RULE_sentencia = 1
    RULE_declaracionPin = 2
    RULE_valorPin = 3
    RULE_configuracionPin = 4
    RULE_escrituraPin = 5
    RULE_lecturaPin = 6
    RULE_retardo = 7
    RULE_referenciaPin = 8
    RULE_identificador = 9
    RULE_declaracionVariable = 10
    RULE_asignacion = 11
    RULE_asignacionVariable = 12
    RULE_expresion = 13
    RULE_expresionRelacional = 14
    RULE_expresionAritmetica = 15
    RULE_expresionTermino = 16
    RULE_expresionFactor = 17
    RULE_declaracionFuncion = 18
    RULE_listaParametros = 19
    RULE_llamadaFuncion = 20
    RULE_listaArgumentos = 21
    RULE_retorno = 22
    RULE_bloqueFin = 23
    RULE_sentenciaSi = 24
    RULE_bloqueSi = 25
    RULE_sentenciaMientras = 26
    RULE_sentenciaPara = 27
    RULE_inicializacionPara = 28
    RULE_incrementoPara = 29
    RULE_sentenciaRepetir = 30
    RULE_sentenciaImprimir = 31

    ruleNames =  [ "programa", "sentencia", "declaracionPin", "valorPin", 
                   "configuracionPin", "escrituraPin", "lecturaPin", "retardo", 
                   "referenciaPin", "identificador", "declaracionVariable", 
                   "asignacion", "asignacionVariable", "expresion", "expresionRelacional", 
                   "expresionAritmetica", "expresionTermino", "expresionFactor", 
                   "declaracionFuncion", "listaParametros", "llamadaFuncion", 
                   "listaArgumentos", "retorno", "bloqueFin", "sentenciaSi", 
                   "bloqueSi", "sentenciaMientras", "sentenciaPara", "inicializacionPara", 
                   "incrementoPara", "sentenciaRepetir", "sentenciaImprimir" ]

    EOF = Token.EOF
    INICIO=1
    FIN=2
    PIN=3
    DIGITAL=4
    ANALOGICO=5
    CONFIGURAR=6
    COMO=7
    ENTRADA=8
    SALIDA=9
    ENCENDER=10
    APAGAR=11
    LEER=12
    EN=13
    ESPERAR=14
    VAR=15
    SI=16
    SINO=17
    MIENTRAS=18
    PARA=19
    REPETIR=20
    HASTA=21
    FUNCION=22
    RETORNAR=23
    IMPRIMIR=24
    IGUAL=25
    DISTINTO=26
    MENOR_IGUAL=27
    MAYOR_IGUAL=28
    MENOR=29
    MAYOR=30
    MAS=31
    MENOS=32
    POR=33
    ENTRE=34
    PAREN_IZQ=35
    PAREN_DER=36
    LLAVE_IZQ=37
    LLAVE_DER=38
    COMA=39
    ASIGNAR=40
    PUNTO_COMA=41
    PIN_ANALOGICO=42
    NUMERO=43
    ID=44
    COMENTARIO_LINEA=45
    COMENTARIO_BLOQUE=46
    ESPACIO=47

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INICIO(self):
            return self.getToken(ArduinoDSLParser.INICIO, 0)

        def FIN(self):
            return self.getToken(ArduinoDSLParser.FIN, 0)

        def EOF(self):
            return self.getToken(ArduinoDSLParser.EOF, 0)

        def sentencia(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ArduinoDSLParser.SentenciaContext)
            else:
                return self.getTypedRuleContext(ArduinoDSLParser.SentenciaContext,i)


        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_programa

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrograma" ):
                listener.enterPrograma(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrograma" ):
                listener.exitPrograma(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrograma" ):
                return visitor.visitPrograma(self)
            else:
                return visitor.visitChildren(self)




    def programa(self):

        localctx = ArduinoDSLParser.ProgramaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_programa)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 64
            self.match(ArduinoDSLParser.INICIO)
            self.state = 68
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 17592217361480) != 0):
                self.state = 65
                self.sentencia()
                self.state = 70
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 71
            self.match(ArduinoDSLParser.FIN)
            self.state = 72
            self.match(ArduinoDSLParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentenciaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def declaracionPin(self):
            return self.getTypedRuleContext(ArduinoDSLParser.DeclaracionPinContext,0)


        def declaracionVariable(self):
            return self.getTypedRuleContext(ArduinoDSLParser.DeclaracionVariableContext,0)


        def configuracionPin(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ConfiguracionPinContext,0)


        def escrituraPin(self):
            return self.getTypedRuleContext(ArduinoDSLParser.EscrituraPinContext,0)


        def lecturaPin(self):
            return self.getTypedRuleContext(ArduinoDSLParser.LecturaPinContext,0)


        def retardo(self):
            return self.getTypedRuleContext(ArduinoDSLParser.RetardoContext,0)


        def asignacion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.AsignacionContext,0)


        def asignacionVariable(self):
            return self.getTypedRuleContext(ArduinoDSLParser.AsignacionVariableContext,0)


        def sentenciaSi(self):
            return self.getTypedRuleContext(ArduinoDSLParser.SentenciaSiContext,0)


        def sentenciaMientras(self):
            return self.getTypedRuleContext(ArduinoDSLParser.SentenciaMientrasContext,0)


        def sentenciaPara(self):
            return self.getTypedRuleContext(ArduinoDSLParser.SentenciaParaContext,0)


        def sentenciaRepetir(self):
            return self.getTypedRuleContext(ArduinoDSLParser.SentenciaRepetirContext,0)


        def llamadaFuncion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.LlamadaFuncionContext,0)


        def PUNTO_COMA(self):
            return self.getToken(ArduinoDSLParser.PUNTO_COMA, 0)

        def declaracionFuncion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.DeclaracionFuncionContext,0)


        def retorno(self):
            return self.getTypedRuleContext(ArduinoDSLParser.RetornoContext,0)


        def sentenciaImprimir(self):
            return self.getTypedRuleContext(ArduinoDSLParser.SentenciaImprimirContext,0)


        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_sentencia

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSentencia" ):
                listener.enterSentencia(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSentencia" ):
                listener.exitSentencia(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentencia" ):
                return visitor.visitSentencia(self)
            else:
                return visitor.visitChildren(self)




    def sentencia(self):

        localctx = ArduinoDSLParser.SentenciaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_sentencia)
        try:
            self.state = 92
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,1,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 74
                self.declaracionPin()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 75
                self.declaracionVariable()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 76
                self.configuracionPin()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 77
                self.escrituraPin()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 78
                self.lecturaPin()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 79
                self.retardo()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 80
                self.asignacion()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 81
                self.asignacionVariable()
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 82
                self.sentenciaSi()
                pass

            elif la_ == 10:
                self.enterOuterAlt(localctx, 10)
                self.state = 83
                self.sentenciaMientras()
                pass

            elif la_ == 11:
                self.enterOuterAlt(localctx, 11)
                self.state = 84
                self.sentenciaPara()
                pass

            elif la_ == 12:
                self.enterOuterAlt(localctx, 12)
                self.state = 85
                self.sentenciaRepetir()
                pass

            elif la_ == 13:
                self.enterOuterAlt(localctx, 13)
                self.state = 86
                self.llamadaFuncion()
                self.state = 87
                self.match(ArduinoDSLParser.PUNTO_COMA)
                pass

            elif la_ == 14:
                self.enterOuterAlt(localctx, 14)
                self.state = 89
                self.declaracionFuncion()
                pass

            elif la_ == 15:
                self.enterOuterAlt(localctx, 15)
                self.state = 90
                self.retorno()
                pass

            elif la_ == 16:
                self.enterOuterAlt(localctx, 16)
                self.state = 91
                self.sentenciaImprimir()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclaracionPinContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def PIN(self):
            return self.getToken(ArduinoDSLParser.PIN, 0)

        def identificador(self):
            return self.getTypedRuleContext(ArduinoDSLParser.IdentificadorContext,0)


        def ASIGNAR(self):
            return self.getToken(ArduinoDSLParser.ASIGNAR, 0)

        def valorPin(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ValorPinContext,0)


        def PUNTO_COMA(self):
            return self.getToken(ArduinoDSLParser.PUNTO_COMA, 0)

        def DIGITAL(self):
            return self.getToken(ArduinoDSLParser.DIGITAL, 0)

        def ANALOGICO(self):
            return self.getToken(ArduinoDSLParser.ANALOGICO, 0)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_declaracionPin

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDeclaracionPin" ):
                listener.enterDeclaracionPin(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDeclaracionPin" ):
                listener.exitDeclaracionPin(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeclaracionPin" ):
                return visitor.visitDeclaracionPin(self)
            else:
                return visitor.visitChildren(self)




    def declaracionPin(self):

        localctx = ArduinoDSLParser.DeclaracionPinContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_declaracionPin)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 94
            self.match(ArduinoDSLParser.PIN)
            self.state = 95
            _la = self._input.LA(1)
            if not(_la==4 or _la==5):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 96
            self.identificador()
            self.state = 97
            self.match(ArduinoDSLParser.ASIGNAR)
            self.state = 98
            self.valorPin()
            self.state = 99
            self.match(ArduinoDSLParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ValorPinContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMERO(self):
            return self.getToken(ArduinoDSLParser.NUMERO, 0)

        def PIN_ANALOGICO(self):
            return self.getToken(ArduinoDSLParser.PIN_ANALOGICO, 0)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_valorPin

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterValorPin" ):
                listener.enterValorPin(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitValorPin" ):
                listener.exitValorPin(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitValorPin" ):
                return visitor.visitValorPin(self)
            else:
                return visitor.visitChildren(self)




    def valorPin(self):

        localctx = ArduinoDSLParser.ValorPinContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_valorPin)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 101
            _la = self._input.LA(1)
            if not(_la==42 or _la==43):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConfiguracionPinContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CONFIGURAR(self):
            return self.getToken(ArduinoDSLParser.CONFIGURAR, 0)

        def referenciaPin(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ReferenciaPinContext,0)


        def COMO(self):
            return self.getToken(ArduinoDSLParser.COMO, 0)

        def PUNTO_COMA(self):
            return self.getToken(ArduinoDSLParser.PUNTO_COMA, 0)

        def ENTRADA(self):
            return self.getToken(ArduinoDSLParser.ENTRADA, 0)

        def SALIDA(self):
            return self.getToken(ArduinoDSLParser.SALIDA, 0)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_configuracionPin

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConfiguracionPin" ):
                listener.enterConfiguracionPin(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConfiguracionPin" ):
                listener.exitConfiguracionPin(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConfiguracionPin" ):
                return visitor.visitConfiguracionPin(self)
            else:
                return visitor.visitChildren(self)




    def configuracionPin(self):

        localctx = ArduinoDSLParser.ConfiguracionPinContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_configuracionPin)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 103
            self.match(ArduinoDSLParser.CONFIGURAR)
            self.state = 104
            self.referenciaPin()
            self.state = 105
            self.match(ArduinoDSLParser.COMO)
            self.state = 106
            _la = self._input.LA(1)
            if not(_la==8 or _la==9):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 107
            self.match(ArduinoDSLParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EscrituraPinContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def referenciaPin(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ReferenciaPinContext,0)


        def PUNTO_COMA(self):
            return self.getToken(ArduinoDSLParser.PUNTO_COMA, 0)

        def ENCENDER(self):
            return self.getToken(ArduinoDSLParser.ENCENDER, 0)

        def APAGAR(self):
            return self.getToken(ArduinoDSLParser.APAGAR, 0)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_escrituraPin

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEscrituraPin" ):
                listener.enterEscrituraPin(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEscrituraPin" ):
                listener.exitEscrituraPin(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEscrituraPin" ):
                return visitor.visitEscrituraPin(self)
            else:
                return visitor.visitChildren(self)




    def escrituraPin(self):

        localctx = ArduinoDSLParser.EscrituraPinContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_escrituraPin)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 109
            _la = self._input.LA(1)
            if not(_la==10 or _la==11):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 110
            self.referenciaPin()
            self.state = 111
            self.match(ArduinoDSLParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LecturaPinContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LEER(self):
            return self.getToken(ArduinoDSLParser.LEER, 0)

        def referenciaPin(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ReferenciaPinContext,0)


        def PUNTO_COMA(self):
            return self.getToken(ArduinoDSLParser.PUNTO_COMA, 0)

        def EN(self):
            return self.getToken(ArduinoDSLParser.EN, 0)

        def identificador(self):
            return self.getTypedRuleContext(ArduinoDSLParser.IdentificadorContext,0)


        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_lecturaPin

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLecturaPin" ):
                listener.enterLecturaPin(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLecturaPin" ):
                listener.exitLecturaPin(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLecturaPin" ):
                return visitor.visitLecturaPin(self)
            else:
                return visitor.visitChildren(self)




    def lecturaPin(self):

        localctx = ArduinoDSLParser.LecturaPinContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_lecturaPin)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 113
            self.match(ArduinoDSLParser.LEER)
            self.state = 114
            self.referenciaPin()
            self.state = 117
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==13:
                self.state = 115
                self.match(ArduinoDSLParser.EN)
                self.state = 116
                self.identificador()


            self.state = 119
            self.match(ArduinoDSLParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RetardoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ESPERAR(self):
            return self.getToken(ArduinoDSLParser.ESPERAR, 0)

        def NUMERO(self):
            return self.getToken(ArduinoDSLParser.NUMERO, 0)

        def PUNTO_COMA(self):
            return self.getToken(ArduinoDSLParser.PUNTO_COMA, 0)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_retardo

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRetardo" ):
                listener.enterRetardo(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRetardo" ):
                listener.exitRetardo(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRetardo" ):
                return visitor.visitRetardo(self)
            else:
                return visitor.visitChildren(self)




    def retardo(self):

        localctx = ArduinoDSLParser.RetardoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_retardo)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 121
            self.match(ArduinoDSLParser.ESPERAR)
            self.state = 122
            self.match(ArduinoDSLParser.NUMERO)
            self.state = 123
            self.match(ArduinoDSLParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ReferenciaPinContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def identificador(self):
            return self.getTypedRuleContext(ArduinoDSLParser.IdentificadorContext,0)


        def NUMERO(self):
            return self.getToken(ArduinoDSLParser.NUMERO, 0)

        def PIN_ANALOGICO(self):
            return self.getToken(ArduinoDSLParser.PIN_ANALOGICO, 0)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_referenciaPin

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterReferenciaPin" ):
                listener.enterReferenciaPin(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitReferenciaPin" ):
                listener.exitReferenciaPin(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReferenciaPin" ):
                return visitor.visitReferenciaPin(self)
            else:
                return visitor.visitChildren(self)




    def referenciaPin(self):

        localctx = ArduinoDSLParser.ReferenciaPinContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_referenciaPin)
        try:
            self.state = 128
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [44]:
                self.enterOuterAlt(localctx, 1)
                self.state = 125
                self.identificador()
                pass
            elif token in [43]:
                self.enterOuterAlt(localctx, 2)
                self.state = 126
                self.match(ArduinoDSLParser.NUMERO)
                pass
            elif token in [42]:
                self.enterOuterAlt(localctx, 3)
                self.state = 127
                self.match(ArduinoDSLParser.PIN_ANALOGICO)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IdentificadorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(ArduinoDSLParser.ID, 0)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_identificador

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIdentificador" ):
                listener.enterIdentificador(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIdentificador" ):
                listener.exitIdentificador(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdentificador" ):
                return visitor.visitIdentificador(self)
            else:
                return visitor.visitChildren(self)




    def identificador(self):

        localctx = ArduinoDSLParser.IdentificadorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_identificador)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 130
            self.match(ArduinoDSLParser.ID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclaracionVariableContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def VAR(self):
            return self.getToken(ArduinoDSLParser.VAR, 0)

        def identificador(self):
            return self.getTypedRuleContext(ArduinoDSLParser.IdentificadorContext,0)


        def ASIGNAR(self):
            return self.getToken(ArduinoDSLParser.ASIGNAR, 0)

        def expresion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ExpresionContext,0)


        def PUNTO_COMA(self):
            return self.getToken(ArduinoDSLParser.PUNTO_COMA, 0)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_declaracionVariable

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDeclaracionVariable" ):
                listener.enterDeclaracionVariable(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDeclaracionVariable" ):
                listener.exitDeclaracionVariable(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeclaracionVariable" ):
                return visitor.visitDeclaracionVariable(self)
            else:
                return visitor.visitChildren(self)




    def declaracionVariable(self):

        localctx = ArduinoDSLParser.DeclaracionVariableContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_declaracionVariable)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 132
            self.match(ArduinoDSLParser.VAR)
            self.state = 133
            self.identificador()
            self.state = 134
            self.match(ArduinoDSLParser.ASIGNAR)
            self.state = 135
            self.expresion()
            self.state = 136
            self.match(ArduinoDSLParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AsignacionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def identificador(self):
            return self.getTypedRuleContext(ArduinoDSLParser.IdentificadorContext,0)


        def ASIGNAR(self):
            return self.getToken(ArduinoDSLParser.ASIGNAR, 0)

        def expresion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ExpresionContext,0)


        def PUNTO_COMA(self):
            return self.getToken(ArduinoDSLParser.PUNTO_COMA, 0)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_asignacion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAsignacion" ):
                listener.enterAsignacion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAsignacion" ):
                listener.exitAsignacion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAsignacion" ):
                return visitor.visitAsignacion(self)
            else:
                return visitor.visitChildren(self)




    def asignacion(self):

        localctx = ArduinoDSLParser.AsignacionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_asignacion)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 138
            self.identificador()
            self.state = 139
            self.match(ArduinoDSLParser.ASIGNAR)
            self.state = 140
            self.expresion()
            self.state = 141
            self.match(ArduinoDSLParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AsignacionVariableContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def VAR(self):
            return self.getToken(ArduinoDSLParser.VAR, 0)

        def identificador(self):
            return self.getTypedRuleContext(ArduinoDSLParser.IdentificadorContext,0)


        def ASIGNAR(self):
            return self.getToken(ArduinoDSLParser.ASIGNAR, 0)

        def expresion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ExpresionContext,0)


        def PUNTO_COMA(self):
            return self.getToken(ArduinoDSLParser.PUNTO_COMA, 0)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_asignacionVariable

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAsignacionVariable" ):
                listener.enterAsignacionVariable(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAsignacionVariable" ):
                listener.exitAsignacionVariable(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAsignacionVariable" ):
                return visitor.visitAsignacionVariable(self)
            else:
                return visitor.visitChildren(self)




    def asignacionVariable(self):

        localctx = ArduinoDSLParser.AsignacionVariableContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_asignacionVariable)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 143
            self.match(ArduinoDSLParser.VAR)
            self.state = 144
            self.identificador()
            self.state = 145
            self.match(ArduinoDSLParser.ASIGNAR)
            self.state = 146
            self.expresion()
            self.state = 147
            self.match(ArduinoDSLParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpresionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expresionRelacional(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ExpresionRelacionalContext,0)


        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_expresion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpresion" ):
                listener.enterExpresion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpresion" ):
                listener.exitExpresion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpresion" ):
                return visitor.visitExpresion(self)
            else:
                return visitor.visitChildren(self)




    def expresion(self):

        localctx = ArduinoDSLParser.ExpresionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_expresion)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 149
            self.expresionRelacional()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpresionRelacionalContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expresionAritmetica(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ArduinoDSLParser.ExpresionAritmeticaContext)
            else:
                return self.getTypedRuleContext(ArduinoDSLParser.ExpresionAritmeticaContext,i)


        def IGUAL(self, i:int=None):
            if i is None:
                return self.getTokens(ArduinoDSLParser.IGUAL)
            else:
                return self.getToken(ArduinoDSLParser.IGUAL, i)

        def DISTINTO(self, i:int=None):
            if i is None:
                return self.getTokens(ArduinoDSLParser.DISTINTO)
            else:
                return self.getToken(ArduinoDSLParser.DISTINTO, i)

        def MENOR(self, i:int=None):
            if i is None:
                return self.getTokens(ArduinoDSLParser.MENOR)
            else:
                return self.getToken(ArduinoDSLParser.MENOR, i)

        def MAYOR(self, i:int=None):
            if i is None:
                return self.getTokens(ArduinoDSLParser.MAYOR)
            else:
                return self.getToken(ArduinoDSLParser.MAYOR, i)

        def MENOR_IGUAL(self, i:int=None):
            if i is None:
                return self.getTokens(ArduinoDSLParser.MENOR_IGUAL)
            else:
                return self.getToken(ArduinoDSLParser.MENOR_IGUAL, i)

        def MAYOR_IGUAL(self, i:int=None):
            if i is None:
                return self.getTokens(ArduinoDSLParser.MAYOR_IGUAL)
            else:
                return self.getToken(ArduinoDSLParser.MAYOR_IGUAL, i)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_expresionRelacional

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpresionRelacional" ):
                listener.enterExpresionRelacional(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpresionRelacional" ):
                listener.exitExpresionRelacional(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpresionRelacional" ):
                return visitor.visitExpresionRelacional(self)
            else:
                return visitor.visitChildren(self)




    def expresionRelacional(self):

        localctx = ArduinoDSLParser.ExpresionRelacionalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_expresionRelacional)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 151
            self.expresionAritmetica()
            self.state = 156
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 2113929216) != 0):
                self.state = 152
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 2113929216) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 153
                self.expresionAritmetica()
                self.state = 158
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpresionAritmeticaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expresionTermino(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ArduinoDSLParser.ExpresionTerminoContext)
            else:
                return self.getTypedRuleContext(ArduinoDSLParser.ExpresionTerminoContext,i)


        def MAS(self, i:int=None):
            if i is None:
                return self.getTokens(ArduinoDSLParser.MAS)
            else:
                return self.getToken(ArduinoDSLParser.MAS, i)

        def MENOS(self, i:int=None):
            if i is None:
                return self.getTokens(ArduinoDSLParser.MENOS)
            else:
                return self.getToken(ArduinoDSLParser.MENOS, i)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_expresionAritmetica

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpresionAritmetica" ):
                listener.enterExpresionAritmetica(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpresionAritmetica" ):
                listener.exitExpresionAritmetica(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpresionAritmetica" ):
                return visitor.visitExpresionAritmetica(self)
            else:
                return visitor.visitChildren(self)




    def expresionAritmetica(self):

        localctx = ArduinoDSLParser.ExpresionAritmeticaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_expresionAritmetica)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 159
            self.expresionTermino()
            self.state = 164
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==31 or _la==32:
                self.state = 160
                _la = self._input.LA(1)
                if not(_la==31 or _la==32):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 161
                self.expresionTermino()
                self.state = 166
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpresionTerminoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expresionFactor(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ArduinoDSLParser.ExpresionFactorContext)
            else:
                return self.getTypedRuleContext(ArduinoDSLParser.ExpresionFactorContext,i)


        def POR(self, i:int=None):
            if i is None:
                return self.getTokens(ArduinoDSLParser.POR)
            else:
                return self.getToken(ArduinoDSLParser.POR, i)

        def ENTRE(self, i:int=None):
            if i is None:
                return self.getTokens(ArduinoDSLParser.ENTRE)
            else:
                return self.getToken(ArduinoDSLParser.ENTRE, i)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_expresionTermino

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpresionTermino" ):
                listener.enterExpresionTermino(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpresionTermino" ):
                listener.exitExpresionTermino(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpresionTermino" ):
                return visitor.visitExpresionTermino(self)
            else:
                return visitor.visitChildren(self)




    def expresionTermino(self):

        localctx = ArduinoDSLParser.ExpresionTerminoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_expresionTermino)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 167
            self.expresionFactor()
            self.state = 172
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==33 or _la==34:
                self.state = 168
                _la = self._input.LA(1)
                if not(_la==33 or _la==34):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 169
                self.expresionFactor()
                self.state = 174
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpresionFactorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def PAREN_IZQ(self):
            return self.getToken(ArduinoDSLParser.PAREN_IZQ, 0)

        def expresion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ExpresionContext,0)


        def PAREN_DER(self):
            return self.getToken(ArduinoDSLParser.PAREN_DER, 0)

        def NUMERO(self):
            return self.getToken(ArduinoDSLParser.NUMERO, 0)

        def PIN_ANALOGICO(self):
            return self.getToken(ArduinoDSLParser.PIN_ANALOGICO, 0)

        def llamadaFuncion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.LlamadaFuncionContext,0)


        def identificador(self):
            return self.getTypedRuleContext(ArduinoDSLParser.IdentificadorContext,0)


        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_expresionFactor

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpresionFactor" ):
                listener.enterExpresionFactor(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpresionFactor" ):
                listener.exitExpresionFactor(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpresionFactor" ):
                return visitor.visitExpresionFactor(self)
            else:
                return visitor.visitChildren(self)




    def expresionFactor(self):

        localctx = ArduinoDSLParser.ExpresionFactorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_expresionFactor)
        try:
            self.state = 183
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 175
                self.match(ArduinoDSLParser.PAREN_IZQ)
                self.state = 176
                self.expresion()
                self.state = 177
                self.match(ArduinoDSLParser.PAREN_DER)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 179
                self.match(ArduinoDSLParser.NUMERO)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 180
                self.match(ArduinoDSLParser.PIN_ANALOGICO)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 181
                self.llamadaFuncion()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 182
                self.identificador()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclaracionFuncionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FUNCION(self):
            return self.getToken(ArduinoDSLParser.FUNCION, 0)

        def identificador(self):
            return self.getTypedRuleContext(ArduinoDSLParser.IdentificadorContext,0)


        def PAREN_IZQ(self):
            return self.getToken(ArduinoDSLParser.PAREN_IZQ, 0)

        def PAREN_DER(self):
            return self.getToken(ArduinoDSLParser.PAREN_DER, 0)

        def bloqueFin(self):
            return self.getTypedRuleContext(ArduinoDSLParser.BloqueFinContext,0)


        def listaParametros(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ListaParametrosContext,0)


        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_declaracionFuncion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDeclaracionFuncion" ):
                listener.enterDeclaracionFuncion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDeclaracionFuncion" ):
                listener.exitDeclaracionFuncion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeclaracionFuncion" ):
                return visitor.visitDeclaracionFuncion(self)
            else:
                return visitor.visitChildren(self)




    def declaracionFuncion(self):

        localctx = ArduinoDSLParser.DeclaracionFuncionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_declaracionFuncion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 185
            self.match(ArduinoDSLParser.FUNCION)
            self.state = 186
            self.identificador()
            self.state = 187
            self.match(ArduinoDSLParser.PAREN_IZQ)
            self.state = 189
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==44:
                self.state = 188
                self.listaParametros()


            self.state = 191
            self.match(ArduinoDSLParser.PAREN_DER)
            self.state = 192
            self.bloqueFin()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ListaParametrosContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def identificador(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ArduinoDSLParser.IdentificadorContext)
            else:
                return self.getTypedRuleContext(ArduinoDSLParser.IdentificadorContext,i)


        def COMA(self, i:int=None):
            if i is None:
                return self.getTokens(ArduinoDSLParser.COMA)
            else:
                return self.getToken(ArduinoDSLParser.COMA, i)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_listaParametros

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterListaParametros" ):
                listener.enterListaParametros(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitListaParametros" ):
                listener.exitListaParametros(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitListaParametros" ):
                return visitor.visitListaParametros(self)
            else:
                return visitor.visitChildren(self)




    def listaParametros(self):

        localctx = ArduinoDSLParser.ListaParametrosContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_listaParametros)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 194
            self.identificador()
            self.state = 199
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==39:
                self.state = 195
                self.match(ArduinoDSLParser.COMA)
                self.state = 196
                self.identificador()
                self.state = 201
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LlamadaFuncionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def identificador(self):
            return self.getTypedRuleContext(ArduinoDSLParser.IdentificadorContext,0)


        def PAREN_IZQ(self):
            return self.getToken(ArduinoDSLParser.PAREN_IZQ, 0)

        def PAREN_DER(self):
            return self.getToken(ArduinoDSLParser.PAREN_DER, 0)

        def listaArgumentos(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ListaArgumentosContext,0)


        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_llamadaFuncion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLlamadaFuncion" ):
                listener.enterLlamadaFuncion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLlamadaFuncion" ):
                listener.exitLlamadaFuncion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLlamadaFuncion" ):
                return visitor.visitLlamadaFuncion(self)
            else:
                return visitor.visitChildren(self)




    def llamadaFuncion(self):

        localctx = ArduinoDSLParser.LlamadaFuncionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_llamadaFuncion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 202
            self.identificador()
            self.state = 203
            self.match(ArduinoDSLParser.PAREN_IZQ)
            self.state = 205
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 30820685316096) != 0):
                self.state = 204
                self.listaArgumentos()


            self.state = 207
            self.match(ArduinoDSLParser.PAREN_DER)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ListaArgumentosContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expresion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ArduinoDSLParser.ExpresionContext)
            else:
                return self.getTypedRuleContext(ArduinoDSLParser.ExpresionContext,i)


        def COMA(self, i:int=None):
            if i is None:
                return self.getTokens(ArduinoDSLParser.COMA)
            else:
                return self.getToken(ArduinoDSLParser.COMA, i)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_listaArgumentos

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterListaArgumentos" ):
                listener.enterListaArgumentos(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitListaArgumentos" ):
                listener.exitListaArgumentos(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitListaArgumentos" ):
                return visitor.visitListaArgumentos(self)
            else:
                return visitor.visitChildren(self)




    def listaArgumentos(self):

        localctx = ArduinoDSLParser.ListaArgumentosContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_listaArgumentos)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 209
            self.expresion()
            self.state = 214
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==39:
                self.state = 210
                self.match(ArduinoDSLParser.COMA)
                self.state = 211
                self.expresion()
                self.state = 216
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RetornoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RETORNAR(self):
            return self.getToken(ArduinoDSLParser.RETORNAR, 0)

        def PUNTO_COMA(self):
            return self.getToken(ArduinoDSLParser.PUNTO_COMA, 0)

        def expresion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ExpresionContext,0)


        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_retorno

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRetorno" ):
                listener.enterRetorno(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRetorno" ):
                listener.exitRetorno(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRetorno" ):
                return visitor.visitRetorno(self)
            else:
                return visitor.visitChildren(self)




    def retorno(self):

        localctx = ArduinoDSLParser.RetornoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_retorno)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 217
            self.match(ArduinoDSLParser.RETORNAR)
            self.state = 219
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 30820685316096) != 0):
                self.state = 218
                self.expresion()


            self.state = 221
            self.match(ArduinoDSLParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BloqueFinContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LLAVE_IZQ(self):
            return self.getToken(ArduinoDSLParser.LLAVE_IZQ, 0)

        def LLAVE_DER(self):
            return self.getToken(ArduinoDSLParser.LLAVE_DER, 0)

        def sentencia(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ArduinoDSLParser.SentenciaContext)
            else:
                return self.getTypedRuleContext(ArduinoDSLParser.SentenciaContext,i)


        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_bloqueFin

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBloqueFin" ):
                listener.enterBloqueFin(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBloqueFin" ):
                listener.exitBloqueFin(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBloqueFin" ):
                return visitor.visitBloqueFin(self)
            else:
                return visitor.visitChildren(self)




    def bloqueFin(self):

        localctx = ArduinoDSLParser.BloqueFinContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_bloqueFin)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 223
            self.match(ArduinoDSLParser.LLAVE_IZQ)
            self.state = 227
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 17592217361480) != 0):
                self.state = 224
                self.sentencia()
                self.state = 229
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 230
            self.match(ArduinoDSLParser.LLAVE_DER)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentenciaSiContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SI(self):
            return self.getToken(ArduinoDSLParser.SI, 0)

        def PAREN_IZQ(self):
            return self.getToken(ArduinoDSLParser.PAREN_IZQ, 0)

        def expresion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ExpresionContext,0)


        def PAREN_DER(self):
            return self.getToken(ArduinoDSLParser.PAREN_DER, 0)

        def bloqueSi(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ArduinoDSLParser.BloqueSiContext)
            else:
                return self.getTypedRuleContext(ArduinoDSLParser.BloqueSiContext,i)


        def SINO(self):
            return self.getToken(ArduinoDSLParser.SINO, 0)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_sentenciaSi

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSentenciaSi" ):
                listener.enterSentenciaSi(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSentenciaSi" ):
                listener.exitSentenciaSi(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentenciaSi" ):
                return visitor.visitSentenciaSi(self)
            else:
                return visitor.visitChildren(self)




    def sentenciaSi(self):

        localctx = ArduinoDSLParser.SentenciaSiContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_sentenciaSi)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 232
            self.match(ArduinoDSLParser.SI)
            self.state = 233
            self.match(ArduinoDSLParser.PAREN_IZQ)
            self.state = 234
            self.expresion()
            self.state = 235
            self.match(ArduinoDSLParser.PAREN_DER)
            self.state = 236
            self.bloqueSi()
            self.state = 239
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,14,self._ctx)
            if la_ == 1:
                self.state = 237
                self.match(ArduinoDSLParser.SINO)
                self.state = 238
                self.bloqueSi()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BloqueSiContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LLAVE_IZQ(self):
            return self.getToken(ArduinoDSLParser.LLAVE_IZQ, 0)

        def LLAVE_DER(self):
            return self.getToken(ArduinoDSLParser.LLAVE_DER, 0)

        def sentencia(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ArduinoDSLParser.SentenciaContext)
            else:
                return self.getTypedRuleContext(ArduinoDSLParser.SentenciaContext,i)


        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_bloqueSi

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBloqueSi" ):
                listener.enterBloqueSi(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBloqueSi" ):
                listener.exitBloqueSi(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBloqueSi" ):
                return visitor.visitBloqueSi(self)
            else:
                return visitor.visitChildren(self)




    def bloqueSi(self):

        localctx = ArduinoDSLParser.BloqueSiContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_bloqueSi)
        self._la = 0 # Token type
        try:
            self.state = 250
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [37]:
                self.enterOuterAlt(localctx, 1)
                self.state = 241
                self.match(ArduinoDSLParser.LLAVE_IZQ)
                self.state = 245
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while (((_la) & ~0x3f) == 0 and ((1 << _la) & 17592217361480) != 0):
                    self.state = 242
                    self.sentencia()
                    self.state = 247
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 248
                self.match(ArduinoDSLParser.LLAVE_DER)
                pass
            elif token in [3, 6, 10, 11, 12, 14, 15, 16, 18, 19, 20, 22, 23, 24, 44]:
                self.enterOuterAlt(localctx, 2)
                self.state = 249
                self.sentencia()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentenciaMientrasContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MIENTRAS(self):
            return self.getToken(ArduinoDSLParser.MIENTRAS, 0)

        def PAREN_IZQ(self):
            return self.getToken(ArduinoDSLParser.PAREN_IZQ, 0)

        def expresion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ExpresionContext,0)


        def PAREN_DER(self):
            return self.getToken(ArduinoDSLParser.PAREN_DER, 0)

        def bloqueSi(self):
            return self.getTypedRuleContext(ArduinoDSLParser.BloqueSiContext,0)


        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_sentenciaMientras

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSentenciaMientras" ):
                listener.enterSentenciaMientras(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSentenciaMientras" ):
                listener.exitSentenciaMientras(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentenciaMientras" ):
                return visitor.visitSentenciaMientras(self)
            else:
                return visitor.visitChildren(self)




    def sentenciaMientras(self):

        localctx = ArduinoDSLParser.SentenciaMientrasContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_sentenciaMientras)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 252
            self.match(ArduinoDSLParser.MIENTRAS)
            self.state = 253
            self.match(ArduinoDSLParser.PAREN_IZQ)
            self.state = 254
            self.expresion()
            self.state = 255
            self.match(ArduinoDSLParser.PAREN_DER)
            self.state = 256
            self.bloqueSi()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentenciaParaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def PARA(self):
            return self.getToken(ArduinoDSLParser.PARA, 0)

        def PAREN_IZQ(self):
            return self.getToken(ArduinoDSLParser.PAREN_IZQ, 0)

        def inicializacionPara(self):
            return self.getTypedRuleContext(ArduinoDSLParser.InicializacionParaContext,0)


        def PUNTO_COMA(self, i:int=None):
            if i is None:
                return self.getTokens(ArduinoDSLParser.PUNTO_COMA)
            else:
                return self.getToken(ArduinoDSLParser.PUNTO_COMA, i)

        def expresion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ExpresionContext,0)


        def incrementoPara(self):
            return self.getTypedRuleContext(ArduinoDSLParser.IncrementoParaContext,0)


        def PAREN_DER(self):
            return self.getToken(ArduinoDSLParser.PAREN_DER, 0)

        def bloqueSi(self):
            return self.getTypedRuleContext(ArduinoDSLParser.BloqueSiContext,0)


        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_sentenciaPara

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSentenciaPara" ):
                listener.enterSentenciaPara(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSentenciaPara" ):
                listener.exitSentenciaPara(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentenciaPara" ):
                return visitor.visitSentenciaPara(self)
            else:
                return visitor.visitChildren(self)




    def sentenciaPara(self):

        localctx = ArduinoDSLParser.SentenciaParaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 54, self.RULE_sentenciaPara)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 258
            self.match(ArduinoDSLParser.PARA)
            self.state = 259
            self.match(ArduinoDSLParser.PAREN_IZQ)
            self.state = 260
            self.inicializacionPara()
            self.state = 261
            self.match(ArduinoDSLParser.PUNTO_COMA)
            self.state = 262
            self.expresion()
            self.state = 263
            self.match(ArduinoDSLParser.PUNTO_COMA)
            self.state = 264
            self.incrementoPara()
            self.state = 265
            self.match(ArduinoDSLParser.PAREN_DER)
            self.state = 266
            self.bloqueSi()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InicializacionParaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def identificador(self):
            return self.getTypedRuleContext(ArduinoDSLParser.IdentificadorContext,0)


        def ASIGNAR(self):
            return self.getToken(ArduinoDSLParser.ASIGNAR, 0)

        def expresion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ExpresionContext,0)


        def VAR(self):
            return self.getToken(ArduinoDSLParser.VAR, 0)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_inicializacionPara

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInicializacionPara" ):
                listener.enterInicializacionPara(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInicializacionPara" ):
                listener.exitInicializacionPara(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInicializacionPara" ):
                return visitor.visitInicializacionPara(self)
            else:
                return visitor.visitChildren(self)




    def inicializacionPara(self):

        localctx = ArduinoDSLParser.InicializacionParaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 56, self.RULE_inicializacionPara)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 269
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==15:
                self.state = 268
                self.match(ArduinoDSLParser.VAR)


            self.state = 271
            self.identificador()
            self.state = 272
            self.match(ArduinoDSLParser.ASIGNAR)
            self.state = 273
            self.expresion()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IncrementoParaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def identificador(self):
            return self.getTypedRuleContext(ArduinoDSLParser.IdentificadorContext,0)


        def ASIGNAR(self):
            return self.getToken(ArduinoDSLParser.ASIGNAR, 0)

        def expresion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ExpresionContext,0)


        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_incrementoPara

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIncrementoPara" ):
                listener.enterIncrementoPara(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIncrementoPara" ):
                listener.exitIncrementoPara(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIncrementoPara" ):
                return visitor.visitIncrementoPara(self)
            else:
                return visitor.visitChildren(self)




    def incrementoPara(self):

        localctx = ArduinoDSLParser.IncrementoParaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 58, self.RULE_incrementoPara)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 275
            self.identificador()
            self.state = 276
            self.match(ArduinoDSLParser.ASIGNAR)
            self.state = 277
            self.expresion()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentenciaRepetirContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def REPETIR(self):
            return self.getToken(ArduinoDSLParser.REPETIR, 0)

        def bloqueSi(self):
            return self.getTypedRuleContext(ArduinoDSLParser.BloqueSiContext,0)


        def HASTA(self):
            return self.getToken(ArduinoDSLParser.HASTA, 0)

        def PAREN_IZQ(self):
            return self.getToken(ArduinoDSLParser.PAREN_IZQ, 0)

        def expresion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ExpresionContext,0)


        def PAREN_DER(self):
            return self.getToken(ArduinoDSLParser.PAREN_DER, 0)

        def PUNTO_COMA(self):
            return self.getToken(ArduinoDSLParser.PUNTO_COMA, 0)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_sentenciaRepetir

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSentenciaRepetir" ):
                listener.enterSentenciaRepetir(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSentenciaRepetir" ):
                listener.exitSentenciaRepetir(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentenciaRepetir" ):
                return visitor.visitSentenciaRepetir(self)
            else:
                return visitor.visitChildren(self)




    def sentenciaRepetir(self):

        localctx = ArduinoDSLParser.SentenciaRepetirContext(self, self._ctx, self.state)
        self.enterRule(localctx, 60, self.RULE_sentenciaRepetir)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 279
            self.match(ArduinoDSLParser.REPETIR)
            self.state = 280
            self.bloqueSi()
            self.state = 281
            self.match(ArduinoDSLParser.HASTA)
            self.state = 282
            self.match(ArduinoDSLParser.PAREN_IZQ)
            self.state = 283
            self.expresion()
            self.state = 284
            self.match(ArduinoDSLParser.PAREN_DER)
            self.state = 285
            self.match(ArduinoDSLParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentenciaImprimirContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IMPRIMIR(self):
            return self.getToken(ArduinoDSLParser.IMPRIMIR, 0)

        def expresion(self):
            return self.getTypedRuleContext(ArduinoDSLParser.ExpresionContext,0)


        def PUNTO_COMA(self):
            return self.getToken(ArduinoDSLParser.PUNTO_COMA, 0)

        def getRuleIndex(self):
            return ArduinoDSLParser.RULE_sentenciaImprimir

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSentenciaImprimir" ):
                listener.enterSentenciaImprimir(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSentenciaImprimir" ):
                listener.exitSentenciaImprimir(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentenciaImprimir" ):
                return visitor.visitSentenciaImprimir(self)
            else:
                return visitor.visitChildren(self)




    def sentenciaImprimir(self):

        localctx = ArduinoDSLParser.SentenciaImprimirContext(self, self._ctx, self.state)
        self.enterRule(localctx, 62, self.RULE_sentenciaImprimir)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 287
            self.match(ArduinoDSLParser.IMPRIMIR)
            self.state = 288
            self.expresion()
            self.state = 289
            self.match(ArduinoDSLParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





