; ModuleID = "arduino_dsl"
target triple = "x86_64-pc-windows-msvc"
target datalayout = "e-m:w-p270:32:32-p271:32:32-p272:64:64-i64:64-i128:128-f80:128-n8:16:32:64-S128"

declare void @"pinMode"(i32 %".1", i32 %".2")

declare void @"digitalWrite"(i32 %".1", i32 %".2")

declare i32 @"digitalRead"(i32 %".1")

declare void @"delay"(i32 %".1")

declare i32 @"analogRead"(i32 %".1")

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
  store i32 2, i32* %"ptr_boton"
  store i32 0, i32* %"ptr_sensor"
  %"load_led" = load i32, i32* %"ptr_led"
  call void @"pinMode"(i32 %"load_led", i32 1)
  %"load_boton" = load i32, i32* %"ptr_boton"
  call void @"pinMode"(i32 %"load_boton", i32 0)
  %"load_sensor" = load i32, i32* %"ptr_sensor"
  call void @"pinMode"(i32 %"load_sensor", i32 0)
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
  %"load_led.1" = load i32, i32* %"ptr_led"
  call void @"digitalWrite"(i32 %"load_led.1", i32 1)
  call void @"delay"(i32 500)
  %"load_boton.1" = load i32, i32* %"ptr_boton"
  %".15" = call i32 @"digitalRead"(i32 %"load_boton.1")
  store i32 %".15", i32* %"ptr_estado"
  %"load_led.2" = load i32, i32* %"ptr_led"
  call void @"digitalWrite"(i32 %"load_led.2", i32 0)
  call void @"delay"(i32 300)
  %"load_sensor.1" = load i32, i32* %"ptr_sensor"
  %".19" = call i32 @"digitalRead"(i32 %"load_sensor.1")
  store i32 %".19", i32* %"ptr_valor"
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
  %"load_led.3" = load i32, i32* %"ptr_led"
  call void @"digitalWrite"(i32 %"load_led.3", i32 1)
  call void @"delay"(i32 100)
  %"load_led.4" = load i32, i32* %"ptr_led"
  call void @"digitalWrite"(i32 %"load_led.4", i32 0)
  call void @"delay"(i32 100)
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
