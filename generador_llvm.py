import llvmlite.ir as ir
from llvmlite.ir import Constant, IntType


I32 = IntType(32)
VOID = ir.VoidType()


class GeneradorLLVM:
    def __init__(self, cuadruplos, tabla_simbolos=None):
        self.cuadruplos = cuadruplos
        self.tabla = tabla_simbolos
        self.module = ir.Module(name="arduino_dsl")
        self.module.triple = "x86_64-pc-windows-msvc"
        self.module.data_layout = (
            "e-m:w-p270:32:32-p271:32:32-p272:64:64-"
            "i64:64-i128:128-f80:128-n8:16:32:64-S128"
        )
        self.memoria = {}
        self.temps_ssa = {}
        self.labels = {}
        self.builder = None
        self.func_actual = None
        self._declarar_funciones_hardware()

    def _declarar_funciones_hardware(self):
        # Declaraciones de funciones externas de Arduino
        fnty_pinmode = ir.FunctionType(VOID, [I32, I32])
        self.pinMode_func = ir.Function(self.module, fnty_pinmode, name="pinMode")

        fnty_digitalwrite = ir.FunctionType(VOID, [I32, I32])
        self.digitalWrite_func = ir.Function(self.module, fnty_digitalwrite, name="digitalWrite")

        fnty_digitalread = ir.FunctionType(I32, [I32])
        self.digitalRead_func = ir.Function(self.module, fnty_digitalread, name="digitalRead")

        fnty_delay = ir.FunctionType(VOID, [I32])
        self.delay_func = ir.Function(self.module, fnty_delay, name="delay")

        fnty_analogread = ir.FunctionType(I32, [I32])
        self.analogRead_func = ir.Function(self.module, fnty_analogread, name="analogRead")

    def generar(self):
        fnty = ir.FunctionType(I32, [])
        main_func = ir.Function(self.module, fnty, name="main")
        self.func_actual = main_func
        entry = main_func.append_basic_block(name="entry")
        self.labels["entry"] = entry

        variables = set()
        for op, a1, a2, res in self.cuadruplos:
            if op in ("var", "decl"):
                variables.add(a1)
            elif op in ("=", "read"):
                variables.add(res)

        for op, _, _, res in self.cuadruplos:
            if op == "label" and res not in self.labels:
                self.labels[res] = main_func.append_basic_block(name=res)

        builder_entry = ir.IRBuilder(entry)
        for var in sorted(variables):
            self.memoria[var] = builder_entry.alloca(I32, name=f"ptr_{var}")

        self.builder = ir.IRBuilder(entry)
        self.builder.position_at_end(entry)

        siguiente_label = [None] * len(self.cuadruplos)
        proximo = None
        for i in range(len(self.cuadruplos) - 1, -1, -1):
            op, _, _, res = self.cuadruplos[i]
            siguiente_label[i] = proximo
            if op == "label":
                proximo = res

        for i, (op, a1, a2, res) in enumerate(self.cuadruplos):
            if op == "begin":
                continue

            if op == "end":
                hay_mas = any(
                    c[0] not in ("begin", "end")
                    for c in self.cuadruplos[i + 1:]
                )
                if not hay_mas and not self._bloque_terminado():
                    self.builder.ret(Constant(I32, 0))
                continue

            if op == "label":
                self.builder.position_at_end(self.labels[res])
                continue

            if op == "goto":
                self.builder.branch(self.labels[res])
                continue

            if op == "ifFalse":
                cond = self._resolver(a1)
                destino_falso = self.labels[res]
                siguiente = siguiente_label[i]
                if siguiente is not None:
                    destino_verdadero = self.labels[siguiente]
                    self.builder.cbranch(cond, destino_verdadero, destino_falso)
                else:
                    tmp = self.func_actual.append_basic_block(name=f"fall_{res}")
                    self.builder.cbranch(cond, tmp, destino_falso)
                    self.builder.position_at_end(tmp)
                    self.builder.ret(Constant(I32, 0))
                continue

            if op == "ifTrue":
                cond = self._resolver(a1)
                destino_verdadero = self.labels[res]
                siguiente = siguiente_label[i]
                if siguiente is not None:
                    destino_falso = self.labels[siguiente]
                    self.builder.cbranch(cond, destino_verdadero, destino_falso)
                else:
                    tmp = self.func_actual.append_basic_block(name=f"fall_{res}")
                    self.builder.cbranch(cond, destino_verdadero, tmp)
                    self.builder.position_at_end(tmp)
                    self.builder.ret(Constant(I32, 0))
                continue

            if op == "ret":
                val = self._resolver(a1) if a1 != "_" else Constant(I32, 0)
                self.builder.ret(val)
                continue

            self._emitir_instruccion(op, a1, a2, res)

        nombres = list(self.labels.keys())
        for idx, (nombre, bloque) in enumerate(self.labels.items()):
            if bloque.instructions:
                ultima = bloque.instructions[-1]
                if isinstance(ultima, (ir.Ret, ir.Branch, ir.ConditionalBranch)):
                    continue

            builder_tmp = ir.IRBuilder(bloque)
            if idx + 1 < len(nombres):
                siguiente_bloque = self.labels[nombres[idx + 1]]
                builder_tmp.branch(siguiente_bloque)
            else:
                builder_tmp.ret(Constant(I32, 0))

        return str(self.module)

    def _bloque_terminado(self):
        if self.builder is None or self.builder.block is None:
            return True
        if not self.builder.block.instructions:
            return False
        last = self.builder.block.instructions[-1]
        return isinstance(last, (ir.Ret, ir.Branch, ir.ConditionalBranch))

    def _resolver(self, operando):
        if isinstance(operando, int):
            return Constant(I32, operando)
        if isinstance(operando, str):
            if operando in self.temps_ssa:
                return self.temps_ssa[operando]
            if operando in self.memoria:
                return self.builder.load(
                    self.memoria[operando], name=f"load_{operando}"
                )
            try:
                return Constant(I32, int(operando))
            except ValueError:
                return Constant(I32, 0)
        return Constant(I32, 0)

    def _emitir_instruccion(self, op, a1, a2, res):
        if op == "decl":
            self.builder.store(
                Constant(I32, a2 if isinstance(a2, int) else 0),
                self.memoria[a1],
            )

        elif op == "config":
            pin_val = self._resolver(a1)
            modo_val = Constant(I32, 1 if a2 == "salida" else 0)
            self.builder.call(self.pinMode_func, [pin_val, modo_val])

        elif op == "write":
            pin_val = self._resolver(a1)
            val = Constant(I32, 1 if a2 == 1 else 0)
            self.builder.call(self.digitalWrite_func, [pin_val, val])

        elif op == "read":
            pin_val = self._resolver(a1)
            if isinstance(a1, str) and a1.startswith("A"):
                leido = self.builder.call(self.analogRead_func, [pin_val])
            else:
                leido = self.builder.call(self.digitalRead_func, [pin_val])
            self.builder.store(leido, self.memoria[res])

        elif op == "delay":
            ms_val = self._resolver(a1)
            self.builder.call(self.delay_func, [ms_val])

        elif op == "var":
            val = self._resolver(a2)
            self.builder.store(val, self.memoria[a1])

        elif op == "print":
            pass

        elif op == "=":
            val = self._resolver(a1)
            self.builder.store(val, self.memoria[res])

        elif op in ("+", "-", "*", "/"):
            izq = self._resolver(a1)
            der = self._resolver(a2)
            if op == "+":
                r = self.builder.add(izq, der, name=res)
            elif op == "-":
                r = self.builder.sub(izq, der, name=res)
            elif op == "*":
                r = self.builder.mul(izq, der, name=res)
            else:
                r = self.builder.sdiv(izq, der, name=res)
            self.temps_ssa[res] = r

        elif op in ("==", "!=", "<", ">", "<=", ">="):
            izq = self._resolver(a1)
            der = self._resolver(a2)
            pred_map = {
                "==": "==",
                "!=": "!=",
                "<": "<",
                ">": ">",
                "<=": "<=",
                ">=": ">=",
            }
            r = self.builder.icmp_signed(pred_map[op], izq, der, name=res)
            self.temps_ssa[res] = r