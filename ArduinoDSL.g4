grammar ArduinoDSL;

programa
    : INICIO sentencia* FIN EOF
    ;

sentencia
    : declaracionPin
    | declaracionVariable
    | configuracionPin
    | escrituraPin
    | lecturaPin
    | retardo
    | asignacion
    | asignacionVariable
    | sentenciaSi
    | sentenciaMientras
    | sentenciaPara
    | sentenciaRepetir
    | llamadaFuncion PUNTO_COMA
    | declaracionFuncion
    | retorno
    | sentenciaImprimir
    ;

declaracionPin
    : PIN (DIGITAL | ANALOGICO) identificador ASIGNAR valorPin PUNTO_COMA
    ;

valorPin
    : NUMERO
    | PIN_ANALOGICO
    ;

configuracionPin
    : CONFIGURAR referenciaPin COMO (ENTRADA | SALIDA) PUNTO_COMA
    ;

escrituraPin
    : (ENCENDER | APAGAR) referenciaPin PUNTO_COMA
    ;

lecturaPin
    : LEER referenciaPin (EN identificador)? PUNTO_COMA
    ;

retardo
    : ESPERAR NUMERO PUNTO_COMA
    ;

referenciaPin
    : identificador
    | NUMERO
    | PIN_ANALOGICO
    ;

identificador
    : ID
    ;

declaracionVariable
    : VAR identificador ASIGNAR expresion PUNTO_COMA
    ;

asignacion
    : identificador ASIGNAR expresion PUNTO_COMA
    ;

asignacionVariable
    : VAR identificador ASIGNAR expresion PUNTO_COMA
    ;

expresion
    : expresionRelacional
    ;

expresionRelacional
    : expresionAritmetica ( (IGUAL | DISTINTO | MENOR | MAYOR | MENOR_IGUAL | MAYOR_IGUAL) expresionAritmetica )*
    ;

expresionAritmetica
    : expresionTermino ( (MAS | MENOS) expresionTermino )*
    ;

expresionTermino
    : expresionFactor ( (POR | ENTRE) expresionFactor )*
    ;

expresionFactor
    : PAREN_IZQ expresion PAREN_DER
    | NUMERO
    | PIN_ANALOGICO
    | llamadaFuncion
    | identificador
    ;

declaracionFuncion
    : FUNCION identificador PAREN_IZQ listaParametros? PAREN_DER bloqueFin
    ;

listaParametros
    : identificador (COMA identificador)*
    ;

llamadaFuncion
    : identificador PAREN_IZQ listaArgumentos? PAREN_DER
    ;

listaArgumentos
    : expresion (COMA expresion)*
    ;

retorno
    : RETORNAR expresion? PUNTO_COMA
    ;

bloqueFin
    : LLAVE_IZQ sentencia* LLAVE_DER
    ;

sentenciaSi
    : SI PAREN_IZQ expresion PAREN_DER bloqueSi (SINO bloqueSi)?
    ;

bloqueSi
    : LLAVE_IZQ sentencia* LLAVE_DER
    | sentencia
    ;

sentenciaMientras
    : MIENTRAS PAREN_IZQ expresion PAREN_DER bloqueSi
    ;

sentenciaPara
    : PARA PAREN_IZQ inicializacionPara PUNTO_COMA expresion PUNTO_COMA incrementoPara PAREN_DER bloqueSi
    ;

inicializacionPara
    : VAR? identificador ASIGNAR expresion
    ;

incrementoPara
    : identificador ASIGNAR expresion
    ;

sentenciaRepetir
    : REPETIR bloqueSi HASTA PAREN_IZQ expresion PAREN_DER PUNTO_COMA
    ;

sentenciaImprimir
    : IMPRIMIR expresion PUNTO_COMA
    ;

INICIO      : 'inicio' ;
FIN         : 'fin' ;
PIN         : 'pin' ;
DIGITAL     : 'digital' ;
ANALOGICO   : 'analogico' ;
CONFIGURAR  : 'configurar' ;
COMO        : 'como' ;
ENTRADA     : 'entrada' ;
SALIDA      : 'salida' ;
ENCENDER    : 'encender' ;
APAGAR      : 'apagar' ;
LEER        : 'leer' ;
EN          : 'en' ;
ESPERAR     : 'esperar' ;
VAR         : 'var' ;
SI          : 'si' ;
SINO        : 'sino' ;
MIENTRAS    : 'mientras' ;
PARA        : 'para' ;
REPETIR     : 'repetir' ;
HASTA       : 'hasta' ;
FUNCION     : 'funcion' ;
RETORNAR    : 'retornar' ;
IMPRIMIR    : 'imprimir' ;
IGUAL       : '==' ;
DISTINTO    : '!=' ;
MENOR_IGUAL : '<=' ;
MAYOR_IGUAL : '>=' ;
MENOR       : '<' ;
MAYOR       : '>' ;
MAS         : '+' ;
MENOS       : '-' ;
POR         : '*' ;
ENTRE       : '/' ;
PAREN_IZQ   : '(' ;
PAREN_DER   : ')' ;
LLAVE_IZQ   : '{' ;
LLAVE_DER   : '}' ;
COMA        : ',' ;

ASIGNAR     : '=' ;
PUNTO_COMA  : ';' ;

PIN_ANALOGICO
    : 'A' [0-9]+
    ;

NUMERO
    : '-'? [0-9]+
    ;

ID
    : [a-zA-Z_][a-zA-Z0-9_]*
    ;

COMENTARIO_LINEA
    : '//' ~[\r\n]* -> skip
    ;

COMENTARIO_BLOQUE
    : '/*' .*? '*/' -> skip
    ;

ESPACIO
    : [ \t\r\n]+ -> skip
    ;