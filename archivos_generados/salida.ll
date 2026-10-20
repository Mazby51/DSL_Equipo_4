; ModuleID = "arduino_dsl"
target triple = "x86_64-pc-windows-msvc"
target datalayout = "e-m:w-p270:32:32-p271:32:32-p272:64:64-i64:64-i128:128-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

define i32 @"main"()
{
entry:
  %"ptr_a" = alloca i32
  %"ptr_b" = alloca i32
  %"ptr_boton" = alloca i32
  %"ptr_c" = alloca i32
  %"ptr_d" = alloca i32
  %"ptr_e" = alloca i32
  %"ptr_estado" = alloca i32
  %"ptr_i" = alloca i32
  %"ptr_j" = alloca i32
  %"ptr_k" = alloca i32
  %"ptr_led" = alloca i32
  %"ptr_mayor" = alloca i32
  %"ptr_menor" = alloca i32
  %"ptr_sensor" = alloca i32
  %"ptr_valor" = alloca i32
  store i32 13, i32* %"ptr_led"
  %".3" = getelementptr [27 x i8], [27 x i8]* @"str_2", i32 0, i32 0
  %".4" = call i32 (i8*, ...) @"printf"(i8* %".3")
  store i32 2, i32* %"ptr_boton"
  %".6" = getelementptr [28 x i8], [28 x i8]* @"str_3", i32 0, i32 0
  %".7" = call i32 (i8*, ...) @"printf"(i8* %".6")
  store i32 0, i32* %"ptr_sensor"
  %".9" = getelementptr [32 x i8], [32 x i8]* @"str_4", i32 0, i32 0
  %".10" = call i32 (i8*, ...) @"printf"(i8* %".9")
  %".11" = getelementptr [26 x i8], [26 x i8]* @"str_5", i32 0, i32 0
  %".12" = call i32 (i8*, ...) @"printf"(i8* %".11")
  %".13" = getelementptr [29 x i8], [29 x i8]* @"str_6", i32 0, i32 0
  %".14" = call i32 (i8*, ...) @"printf"(i8* %".13")
  %".15" = getelementptr [30 x i8], [30 x i8]* @"str_7", i32 0, i32 0
  %".16" = call i32 (i8*, ...) @"printf"(i8* %".15")
  store i32 5, i32* %"ptr_a"
  store i32 10, i32* %"ptr_b"
  %"load_b" = load i32, i32* %"ptr_b"
  %"t1" = mul i32 %"load_b", 2
  %"load_a" = load i32, i32* %"ptr_a"
  %"t2" = add i32 %"load_a", %"t1"
  store i32 %"t2", i32* %"ptr_c"
  %"load_a.1" = load i32, i32* %"ptr_a"
  %"load_b.1" = load i32, i32* %"ptr_b"
  %"t3" = add i32 %"load_a.1", %"load_b.1"
  %"t4" = mul i32 %"t3", 3
  store i32 %"t4", i32* %"ptr_d"
  %"load_d" = load i32, i32* %"ptr_d"
  %"t5" = sdiv i32 %"load_d", 2
  %"load_c" = load i32, i32* %"ptr_c"
  %"t6" = sub i32 %"load_c", %"t5"
  store i32 %"t6", i32* %"ptr_e"
  %".22" = getelementptr [17 x i8], [17 x i8]* @"str_8", i32 0, i32 0
  %".23" = call i32 (i8*, ...) @"printf"(i8* %".22")
  %".24" = getelementptr [16 x i8], [16 x i8]* @"str_9", i32 0, i32 0
  %".25" = call i32 (i8*, ...) @"printf"(i8* %".24")
  store i32 0, i32* %"ptr_estado"
  %".27" = getelementptr [24 x i8], [24 x i8]* @"str_10", i32 0, i32 0
  %".28" = call i32 (i8*, ...) @"printf"(i8* %".27")
  %".29" = getelementptr [17 x i8], [17 x i8]* @"str_11", i32 0, i32 0
  %".30" = call i32 (i8*, ...) @"printf"(i8* %".29")
  %".31" = getelementptr [16 x i8], [16 x i8]* @"str_12", i32 0, i32 0
  %".32" = call i32 (i8*, ...) @"printf"(i8* %".31")
  store i32 0, i32* %"ptr_valor"
  %".34" = getelementptr [24 x i8], [24 x i8]* @"str_13", i32 0, i32 0
  %".35" = call i32 (i8*, ...) @"printf"(i8* %".34")
  %"load_c.1" = load i32, i32* %"ptr_c"
  %"t7" = icmp sgt i32 %"load_c.1", 20
  br i1 %"t7", label %"si1", label %"sino2"
si1:
  %"load_c.2" = load i32, i32* %"ptr_c"
  %"t8" = sub i32 %"load_c.2", 5
  store i32 %"t8", i32* %"ptr_mayor"
  br label %"fin_si3"
sino2:
  store i32 0, i32* %"ptr_menor"
  br label %"fin_si3"
fin_si3:
  store i32 0, i32* %"ptr_i"
  br label %"while4"
while4:
  %"load_i" = load i32, i32* %"ptr_i"
  %"t9" = icmp slt i32 %"load_i", 5
  br i1 %"t9", label %"cuerpo_while5", label %"fin_while6"
cuerpo_while5:
  %"load_i.1" = load i32, i32* %"ptr_i"
  %"t10" = add i32 %"load_i.1", 1
  store i32 %"t10", i32* %"ptr_i"
  br label %"while4"
fin_while6:
  store i32 0, i32* %"ptr_j"
  br label %"for7"
for7:
  %"load_j" = load i32, i32* %"ptr_j"
  %"t11" = icmp slt i32 %"load_j", 3
  br i1 %"t11", label %"cuerpo_for8", label %"fin_for9"
cuerpo_for8:
  %".46" = getelementptr [17 x i8], [17 x i8]* @"str_14", i32 0, i32 0
  %".47" = call i32 (i8*, ...) @"printf"(i8* %".46")
  %".48" = getelementptr [16 x i8], [16 x i8]* @"str_15", i32 0, i32 0
  %".49" = call i32 (i8*, ...) @"printf"(i8* %".48")
  %".50" = getelementptr [17 x i8], [17 x i8]* @"str_16", i32 0, i32 0
  %".51" = call i32 (i8*, ...) @"printf"(i8* %".50")
  %".52" = getelementptr [16 x i8], [16 x i8]* @"str_17", i32 0, i32 0
  %".53" = call i32 (i8*, ...) @"printf"(i8* %".52")
  %"load_j.1" = load i32, i32* %"ptr_j"
  %"t12" = add i32 %"load_j.1", 1
  store i32 %"t12", i32* %"ptr_j"
  br label %"for7"
fin_for9:
  store i32 0, i32* %"ptr_k"
  br label %"repeat10"
repeat10:
  %"load_k" = load i32, i32* %"ptr_k"
  %"t13" = add i32 %"load_k", 1
  store i32 %"t13", i32* %"ptr_k"
  %"load_k.1" = load i32, i32* %"ptr_k"
  %"t14" = icmp sge i32 %"load_k.1", 3
  br i1 %"t14", label %"fin_repeat11", label %"repeat10"
fin_repeat11:
  ret i32 0
}

@"str_2" = constant [27 x i8] c"[decl] led = 13 (digital)\0a\00"
@"str_3" = constant [28 x i8] c"[decl] boton = 2 (digital)\0a\00"
@"str_4" = constant [32 x i8] c"[decl] sensor = A0 (analogico)\0a\00"
@"str_5" = constant [26 x i8] c"[config] led como salida\0a\00"
@"str_6" = constant [29 x i8] c"[config] boton como entrada\0a\00"
@"str_7" = constant [30 x i8] c"[config] sensor como entrada\0a\00"
@"str_8" = constant [17 x i8] c"[write] led = 1\0a\00"
@"str_9" = constant [16 x i8] c"[delay] 500 ms\0a\00"
@"str_10" = constant [24 x i8] c"[read] boton -> estado\0a\00"
@"str_11" = constant [17 x i8] c"[write] led = 0\0a\00"
@"str_12" = constant [16 x i8] c"[delay] 300 ms\0a\00"
@"str_13" = constant [24 x i8] c"[read] sensor -> valor\0a\00"
@"str_14" = constant [17 x i8] c"[write] led = 1\0a\00"
@"str_15" = constant [16 x i8] c"[delay] 100 ms\0a\00"
@"str_16" = constant [17 x i8] c"[write] led = 0\0a\00"
@"str_17" = constant [16 x i8] c"[delay] 100 ms\0a\00"