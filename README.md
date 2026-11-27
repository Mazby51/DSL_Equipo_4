# Compilador Arduino DSL - Equipo 4

Compilador completo para un Lenguaje de Dominio Específico (DSL) orientado al control de hardware en Arduino Uno. Transforma código `.dsl` en sketches C++ (`.ino`), aplicando optimizaciones estáticas y automatizando el flasheo a la placa.

## Arquitectura del Pipeline

1. **Front-End (Fase 1):** Análisis léxico, sintáctico y semántico (ANTLR4). Genera AST y Tabla de Símbolos.
2. **Middle-End (Fase 2):** Generación de código intermedio (LLVM IR) a través de cuádruplos.
3. **Optimizador (Fase 3):** Pases de optimización estática (Plegado de constantes, DCE, Mem2Reg).
4. **Back-End (Fase 4):** Traducción del AST a C++ estándar de Arduino y automatización de `arduino-cli`.

## Requisitos e Instalación

1. Python 3.10+
2. Java (para ANTLR4)
3. [arduino-cli](https://arduino.github.io/arduino-cli/) instalado y en el PATH.
4. Instalar dependencias:
   ```bash
   pip install -r requirements.txt