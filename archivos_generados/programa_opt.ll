; ModuleID = '<string>'
source_filename = "<string>"
target datalayout = "e-m:w-p270:32:32-p271:32:32-p272:64:64-i64:64-i128:128-f80:128-n8:16:32:64-S128"
target triple = "x86_64-pc-windows-msvc"

declare void @pinMode(i32, i32)

declare void @digitalWrite(i32, i32)

declare i32 @digitalRead(i32)

declare void @delay(i32)

declare i32 @analogRead(i32)

define i32 @main() {
entry:
  %ptr_boton = alloca i32, align 4
  %ptr_buzzer = alloca i32, align 4
  %ptr_led = alloca i32, align 4
  %ptr_sensor = alloca i32, align 4
  %ptr_valor = alloca i32, align 4
  store i32 2, ptr %ptr_boton, align 4
  store i32 13, ptr %ptr_led, align 4
  store i32 8, ptr %ptr_buzzer, align 4
  store i32 0, ptr %ptr_sensor, align 4
  call void @pinMode(i32 2, i32 0)
  call void @pinMode(i32 13, i32 1)
  call void @pinMode(i32 8, i32 1)
  call void @pinMode(i32 0, i32 0)
  %load_boton.1 = load i32, ptr %ptr_boton, align 4
  %.10 = call i32 @digitalRead(i32 %load_boton.1)
  %load_sensor.1 = load i32, ptr %ptr_sensor, align 4
  %.12 = call i32 @digitalRead(i32 %load_sensor.1)
  store i32 %.12, ptr %ptr_valor, align 4
  %t1 = icmp eq i32 %.10, 1
  br i1 %t1, label %si1, label %sino2

si1:                                              ; preds = %entry
  %load_led.1 = load i32, ptr %ptr_led, align 4
  call void @digitalWrite(i32 %load_led.1, i32 1)
  %load_buzzer.1 = load i32, ptr %ptr_buzzer, align 4
  call void @digitalWrite(i32 %load_buzzer.1, i32 1)
  call void @delay(i32 500)
  call void @digitalWrite(i32 %load_buzzer.1, i32 0)
  br label %fin_si3

sino2:                                            ; preds = %entry
  %load_led.2 = load i32, ptr %ptr_led, align 4
  call void @digitalWrite(i32 %load_led.2, i32 0)
  br label %fin_si3

fin_si3:                                          ; preds = %sino2, %si1
  %load_valor = load i32, ptr %ptr_valor, align 4
  %t2 = icmp sgt i32 %load_valor, 512
  br i1 %t2, label %si4, label %fin_si6

si4:                                              ; preds = %fin_si3
  %load_led.3 = load i32, ptr %ptr_led, align 4
  call void @digitalWrite(i32 %load_led.3, i32 1)
  call void @delay(i32 500)
  call void @digitalWrite(i32 %load_led.3, i32 0)
  call void @delay(i32 500)
  br label %fin_si6

fin_si6:                                          ; preds = %fin_si3, %si4
  ret i32 0
}
