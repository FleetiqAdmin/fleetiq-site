# FLEETIQ · Manual de Guardian

## Primera conexión

1. Estaciona y localiza el puerto OBD-II en el manual del vehículo. Conecta un ELM327 Bluetooth clásico compatible con su protocolo y da el contacto según el manual. 2. Vincúlalo en los ajustes Bluetooth de Android con el código del fabricante. 3. Selecciona el vehículo, abre Guardian, permite Dispositivos cercanos, elige el adaptador vinculado y conecta. Comprueba vehículo y conexión. Si no aparece, revisa alimentación, vinculación y otras aplicaciones conectadas. Antes de retirarlo, detén la grabación y desconecta en Guardian.

## Análisis del vehículo y sensores

Abre el análisis del vehículo y la preparación de sensores. Espera las páginas de la ECU y revisa protocolo y lista de PID del vehículo. SUPPORTED indica soporte declarado, NOT_SUPPORTED exclusión por la ECU, UNKNOWN pruebas insuficientes y READ_FAILED fallo de lectura. Un PID compatible puede no responder temporalmente. Repite el análisis al cambiar adaptador o ECU. Los datos estándar proceden del OBD. Las funciones del fabricante exigen identificación coincidente y documentación.

## Diagnóstico y datos en vivo

Inicia la comprobación del vehículo. Lee por separado códigos almacenados, pendientes y permanentes. NO DATA indica que no llegó una respuesta utilizable. En Datos en vivo elige selección automática o selecciona señales disponibles. Para revoluciones, temperatura, carga, EGR, turbo o DPF revisa unidad, hora y frecuencia efectiva. Distingue valor bruto, interpretación y No disponible. Las consultas son de solo lectura. Un canal ausente no demuestra una avería. Consulta a un técnico si corresponde.

En Guardian, abre Sensores y compatibilidad para el vehículo seleccionado. Toca el resumen para consultar la ECU, los mapas de compatibilidad y las opciones de exportación. La comprobación rápida vuelve a leer las señales esenciales. El análisis completo consulta todos los PID aptos. En los ajustes de parámetros de los datos en directo, muestra la lista. Cada etiqueta indica una lectura válida, compatibilidad declarada o un fallo de lectura. Puedes consultar aparte los sensores de compatibilidad desconocida. Ocultar los parámetros conserva la selección. Los controles de grabación y parada quedan encima de la lista.

## Configurar y guardar una prueba Performance

En Guardian → Performance introduce la masa total en kg con ocupantes y equipaje. Elige velocidad automática, GPS u OBD disponible. Para GPS permite la ubicación y espera una posición reciente. La velocidad OBD puede redondearse a km/h enteros. Confirma terreno llano solo si corresponde al recorrido. Una pendiente supuesta del 0 % conserva incertidumbre. Configura y fija el teléfono estacionado, prepara sensores y comprueba que estén listos. Graba solo en condiciones seguras y legales. No se exige mantener unas revoluciones concretas. Una vez estacionado pulsa Detener, espera el guardado y comprueba el Historial.

## Cómo leer los máximos

La componente de aceleración representa la potencia para ganar velocidad. La potencia total a las ruedas incluye resistencias modeladas. La potencia del motor requiere otras pruebas. Un pico observado puede durar menos de un segundo si el muestreo lo permite. El máximo validado supera los criterios de tiempo e incertidumbre. La potencia sostenida exige otra ventana estable. Lee el tiempo y la serie en el gráfico. Un cambio DSG puede interrumpir la aceleración y alterar la relación entre revoluciones y velocidad. Revisa el desfase de carga y los motivos de rechazo. No disponible indica pruebas insuficientes. 1 kW ≈ 1,36 CV.

## Tres sesiones reales de noviembre de 2026

21 de noviembre: 25,38 kW / 34,50 CV. 22: 42,03 kW / 57,15 CV. 23: 60,90 kW / 82,80 CV. Son tres máximos observados de la componente de aceleración. Ningún punto validado a las ruedas. El día 23, a 19,06 s y 79 km/h, la aceleración estimada fue de 1,68 m/s², intervalo de la componente 30,01–96,28 kW. La incertidumbre total a las ruedas fue del 66,44 % en ese instante. Otro punto a 20,12 s dio 100,61 CV estimados a las ruedas, intervalo 31,07–124,70 kW e incertidumbre del 68,51 %, superior al límite del 40 %. En el primer pico, los límites superiores del desfase respecto a la carga y al régimen fueron de 879 y 888 ms. Ambos superaron el límite de 650 ms para asociar lecturas. La potencia del motor quedó sin determinar. Un banco mide en condiciones controladas.

La antigüedad indica el tiempo transcurrido desde el instante asignado a la lectura de velocidad hasta su recepción. Con OBD, Guardian toma el punto medio entre la solicitud y la respuesta. El valor que sigue a ± es la mitad de ese intervalo, redondeada hacia arriba al milisegundo entero. Con GPS, la marca de tiempo procede de la lectura de posición. Si falta la precisión temporal, Guardian utiliza 50 ms. Para asociar el régimen o la carga también se tienen en cuenta el desfase entre lecturas y la incertidumbre temporal de la otra señal.

## Historial, exportación y problemas

En Performance → Historial, selecciona vehículo y hora. En Detalles revisa serie, fuente, unidad, intervalo y motivo de rechazo. CSV conserva observaciones y tiempos, PDF resume resultados. Elige un destino Android y vuelve a abrir el archivo. La ausencia de datos no equivale a cero. Con lecturas escasas revisa frecuencia real y conexión. Tras un corte guarda los datos disponibles, reconecta estacionado y comprueba el historial. Permisos en Ajustes Android → Aplicaciones → FLEETIQ. Elige con cuidado el destinatario de exportaciones con identificadores.

## Glosario

ECU: unidad de control. OBD: diagnóstico a bordo. PID: identificador de parámetro. DTC: código de avería. CAN: red de comunicación del vehículo. ELM327: interfaz entre teléfono y OBD. RPM: revoluciones por minuto. kW y CV: unidades de potencia. Nm: newton metro, unidad de par. EGR: recirculación de gases. DPF: filtro de partículas diésel. DSG: transmisión de doble embrague.

## Lecturas escasas y calidad de datos

En el CSV revisa tiempo, señal, fuente, valor y unidad. Para cada ventana compara límites y motivo de rechazo en el informe. Las señales de una fila pueden haberse adquirido en instantes distintos. El 23 de noviembre las revoluciones y velocidad OBD se leían a unos 0,89 Hz, la carga a 0,36 Hz y el pedal a 0,07 Hz. Ninguna de las diez ventanas tenía carga sincronizada aceptada. Compara la frecuencia real con la duración del pico. Las páginas ECU del Golf no admitían los PID de par 01 62, 01 63 y 01 8E. Estos datos no permiten determinar la potencia del motor.
