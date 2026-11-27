inicio
    pin digital boton = 2;
    pin digital led = 13;
    pin digital buzzer = 8;
    pin analogico sensor = A0;

    configurar boton como entrada;
    configurar led como salida;
    configurar buzzer como salida;
    configurar sensor como entrada;

    leer boton en estado;
    leer sensor en valor;

    si (estado == 1) {
        encender led;
        encender buzzer;
        esperar 500;
        apagar buzzer;
    } sino {
        apagar led;
    }

    si (valor > 512) {
        encender led;
        esperar 500;
        apagar led;
        esperar 500;
    }
fin