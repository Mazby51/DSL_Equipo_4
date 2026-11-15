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
  %ptr_i = alloca i32, align 4
  %ptr_j = alloca i32, align 4
  %ptr_k = alloca i32, align 4
  %ptr_led = alloca i32, align 4
  %ptr_sensor = alloca i32, align 4
  store i32 13, ptr %ptr_led, align 4
  store i32 2, ptr %ptr_boton, align 4
  store i32 0, ptr %ptr_sensor, align 4
  call void @pinMode(i32 13, i32 1)
  call void @pinMode(i32 2, i32 0)
  call void @pinMode(i32 0, i32 0)
  call void @digitalWrite(i32 13, i32 1)
  call void @delay(i32 500)
  %load_boton.1 = load i32, ptr %ptr_boton, align 4
  %.10 = call i32 @digitalRead(i32 %load_boton.1)
  %load_led.2 = load i32, ptr %ptr_led, align 4
  call void @digitalWrite(i32 %load_led.2, i32 0)
  call void @delay(i32 300)
  %load_sensor.1 = load i32, ptr %ptr_sensor, align 4
  %.14 = call i32 @digitalRead(i32 %load_sensor.1)
  br label %while4

while4:                                           ; preds = %cuerpo_while5, %entry
  %load_i = load i32, ptr %ptr_i, align 4
  %t9 = icmp slt i32 %load_i, 5
  br i1 %t9, label %cuerpo_while5, label %for7

cuerpo_while5:                                    ; preds = %while4
  %load_i.1 = load i32, ptr %ptr_i, align 4
  %t10 = add i32 %load_i.1, 1
  store i32 %t10, ptr %ptr_i, align 4
  br label %while4

for7:                                             ; preds = %while4, %cuerpo_for8
  %load_j = load i32, ptr %ptr_j, align 4
  %t11 = icmp slt i32 %load_j, 3
  br i1 %t11, label %cuerpo_for8, label %repeat10

cuerpo_for8:                                      ; preds = %for7
  %load_led.3 = load i32, ptr %ptr_led, align 4
  call void @digitalWrite(i32 %load_led.3, i32 1)
  call void @delay(i32 100)
  call void @digitalWrite(i32 %load_led.3, i32 0)
  call void @delay(i32 100)
  %load_j.1 = load i32, ptr %ptr_j, align 4
  %t12 = add i32 %load_j.1, 1
  store i32 %t12, ptr %ptr_j, align 4
  br label %for7

repeat10:                                         ; preds = %for7, %repeat10
  %load_k = load i32, ptr %ptr_k, align 4
  %t13 = add i32 %load_k, 1
  store i32 %t13, ptr %ptr_k, align 4
  %t14 = icmp sgt i32 %t13, 2
  br i1 %t14, label %fin_repeat11, label %repeat10

fin_repeat11:                                     ; preds = %repeat10
  ret i32 0
}
