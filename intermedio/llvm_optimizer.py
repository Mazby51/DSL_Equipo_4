import llvmlite.binding as llvm
from copy import deepcopy


# ---------------------------------------------------------------------------
# 1. Plegado de constantes y propagación
# ---------------------------------------------------------------------------

OPERACIONES_ARITMETICAS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: int(a / b) if b != 0 else 0,  # división entera
}

OPERACIONES_RELACIONALES = {
    "==": lambda a, b: 1 if a == b else 0,
    "!=": lambda a, b: 1 if a != b else 0,
    "<":  lambda a, b: 1 if a < b else 0,
    ">":  lambda a, b: 1 if a > b else 0,
    "<=": lambda a, b: 1 if a <= b else 0,
    ">=": lambda a, b: 1 if a >= b else 0,
}

CON_EFECTOS_SECUNDARIOS = {
    "write", "read", "delay", "config", "print",
    "goto", "ifFalse", "ifTrue", "label", "begin", "end", "ret", "decl",
}


def plegar_constantes(cuadruplos):
    cuadruplos = deepcopy(cuadruplos)
    constantes = {}

    # Identificar variables usadas en hardware (no plegar)
    variables_hardware = set()
    for op, a1, a2, res in cuadruplos:
        if op in ("config", "write", "read", "delay"):
            if isinstance(a1, str):
                variables_hardware.add(a1)
            if isinstance(res, str):
                variables_hardware.add(res)

    def es_constante(op):
        if isinstance(op, int):
            return True, op
        if isinstance(op, str):
            if op in constantes and op not in variables_hardware:
                return True, constantes[op]
            try:
                return True, int(op)
            except ValueError:
                return False, None
        return False, None

    for i, (op, a1, a2, res) in enumerate(cuadruplos):
        # NUNCA tocar declaraciones de pines ni instrucciones de hardware
        if op in ("decl", "config", "write", "read", "delay"):
            continue

        if op in ("var", "="):
            ok, val = es_constante(a2)
            if ok and isinstance(res, str) and res != "_" and res not in variables_hardware:
                constantes[res] = val
            continue

        if op in OPERACIONES_ARITMETICAS:
            ok1, v1 = es_constante(a1)
            ok2, v2 = es_constante(a2)
            if ok1 and ok2:
                resultado = OPERACIONES_ARITMETICAS[op](v1, v2)
                cuadruplos[i] = ("=", resultado, "_", res)
                if isinstance(res, str) and res != "_" and res not in variables_hardware:
                    constantes[res] = resultado
            continue

        if op in OPERACIONES_RELACIONALES:
            ok1, v1 = es_constante(a1)
            ok2, v2 = es_constante(a2)
            if ok1 and ok2:
                resultado = OPERACIONES_RELACIONALES[op](v1, v2)
                cuadruplos[i] = ("=", resultado, "_", res)
                if isinstance(res, str) and res != "_" and res not in variables_hardware:
                    constantes[res] = resultado
            continue

    return cuadruplos


# ---------------------------------------------------------------------------
# 2. Eliminación de código muerto (DCE)
# ---------------------------------------------------------------------------

def eliminar_codigo_muerto(cuadruplos):
    cuadruplos = deepcopy(cuadruplos)

    usados = set()
    for op, a1, a2, res in cuadruplos:
        if isinstance(a1, str) and a1 != "_":
            usados.add(a1)
        if isinstance(a2, str) and a2 != "_":
            usados.add(a2)

    resultado = []
    for op, a1, a2, res in cuadruplos:
        if op in CON_EFECTOS_SECUNDARIOS:
            resultado.append((op, a1, a2, res))
            continue
        if isinstance(res, str) and res != "_" and res in usados:
            resultado.append((op, a1, a2, res))
            continue

    return resultado


# ---------------------------------------------------------------------------
# 3. Mem2Reg usando llvmlite
# ---------------------------------------------------------------------------

def aplicar_mem2reg(ir_text):
    llvm.initialize_native_target()
    llvm.initialize_native_asmprinter()

    module = llvm.parse_assembly(ir_text)
    module.verify()

    target = llvm.Target.from_default_triple()
    target_machine = target.create_target_machine()

    pto = llvm.create_pipeline_tuning_options(speed_level=2)
    pb = llvm.create_pass_builder(target_machine, pto)
    pm = llvm.create_new_module_pass_manager()

    # Solo mem2reg (y simplificaciones básicas)
    pm.add_instruction_combine_pass()
    pm.add_dead_code_elimination_pass()
    pm.add_simplify_cfg_pass()

    pm.run(module, pb)
    module.verify()

    return str(module)

def optimizar(cuadruplos, generar_llvm):
    cuadruplos = plegar_constantes(cuadruplos)

    cuadruplos = eliminar_codigo_muerto(cuadruplos)

    ir_pre = generar_llvm(cuadruplos)

    ir_opt = aplicar_mem2reg(ir_pre)

    return cuadruplos, ir_opt


if __name__ == "__main__":
    cuadruplos_ejemplo = [
        ("begin", "_", "_", "_"),
        ("var", "a", 5, "_"),
        ("var", "b", 10, "_"),
        ("+", "a", "b", "t1"),
        ("=", "t1", "_", "c"),
        ("var", "d", 3, "_"),
        ("end", "_", "_", "_"),
    ]

    def dummy_generar_llvm(cuadruplos):
        return "; IR generado a partir de cuádruplos optimizados\n"

    opt, ir = optimizar(cuadruplos_ejemplo, dummy_generar_llvm)
    print("Cuádruplos optimizados:")
    for c in opt:
        print(c)