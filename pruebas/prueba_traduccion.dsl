inicio
    pin digital led = 13;
    pin digital boton = 2;
    pin analogico sensor = A0;

    configurar led como salida;
    configurar boton como entrada;
    configurar sensor como entrada;

    var a = 5;
    var b = 10;
    var c = a + b * 2;
    var d = (a + b) * 3;
    var e = c - d / 2;

    encender led;
    esperar 500;
    leer boton en estado;
    apagar led;
    esperar 300;
    leer sensor en valor;

    si (c > 20) {
        var mayor = c - 5;
    } sino {
        var menor = 0;
    }

    var i = 0;
    mientras (i < 5) {
        i = i + 1;
    }

    para (var j = 0; j < 3; j = j + 1) {
        encender led;
        esperar 100;
        apagar led;
        esperar 100;
    }

    var k = 0;
    repetir {
        k = k + 1;
    } hasta (k >= 3);
fin