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
  %"ptr_boton" = alloca i32
  %"ptr_buzzer" = alloca i32
  %"ptr_estado" = alloca i32
  %"ptr_led" = alloca i32
  %"ptr_sensor" = alloca i32
  %"ptr_valor" = alloca i32
  store i32 2, i32* %"ptr_boton"
  store i32 13, i32* %"ptr_led"
  store i32 8, i32* %"ptr_buzzer"
  store i32 0, i32* %"ptr_sensor"
  %"load_boton" = load i32, i32* %"ptr_boton"
  call void @"pinMode"(i32 %"load_boton", i32 0)
  %"load_led" = load i32, i32* %"ptr_led"
  call void @"pinMode"(i32 %"load_led", i32 1)
  %"load_buzzer" = load i32, i32* %"ptr_buzzer"
  call void @"pinMode"(i32 %"load_buzzer", i32 1)
  %"load_sensor" = load i32, i32* %"ptr_sensor"
  call void @"pinMode"(i32 %"load_sensor", i32 0)
  %"load_boton.1" = load i32, i32* %"ptr_boton"
  %".10" = call i32 @"digitalRead"(i32 %"load_boton.1")
  store i32 %".10", i32* %"ptr_estado"
  %"load_sensor.1" = load i32, i32* %"ptr_sensor"
  %".12" = call i32 @"digitalRead"(i32 %"load_sensor.1")
  store i32 %".12", i32* %"ptr_valor"
  %"load_estado" = load i32, i32* %"ptr_estado"
  %"t1" = icmp eq i32 %"load_estado", 1
  br i1 %"t1", label %"si1", label %"sino2"
si1:
  %"load_led.1" = load i32, i32* %"ptr_led"
  call void @"digitalWrite"(i32 %"load_led.1", i32 1)
  %"load_buzzer.1" = load i32, i32* %"ptr_buzzer"
  call void @"digitalWrite"(i32 %"load_buzzer.1", i32 1)
  call void @"delay"(i32 500)
  %"load_buzzer.2" = load i32, i32* %"ptr_buzzer"
  call void @"digitalWrite"(i32 %"load_buzzer.2", i32 0)
  br label %"fin_si3"
sino2:
  %"load_led.2" = load i32, i32* %"ptr_led"
  call void @"digitalWrite"(i32 %"load_led.2", i32 0)
  br label %"fin_si3"
fin_si3:
  %"load_valor" = load i32, i32* %"ptr_valor"
  %"t2" = icmp sgt i32 %"load_valor", 512
  br i1 %"t2", label %"si4", label %"sino5"
si4:
  %"load_led.3" = load i32, i32* %"ptr_led"
  call void @"digitalWrite"(i32 %"load_led.3", i32 1)
  call void @"delay"(i32 500)
  %"load_led.4" = load i32, i32* %"ptr_led"
  call void @"digitalWrite"(i32 %"load_led.4", i32 0)
  call void @"delay"(i32 500)
  br label %"fin_si6"
sino5:
  br label %"fin_si6"
fin_si6:
  ret i32 0
}
