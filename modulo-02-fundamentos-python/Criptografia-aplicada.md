1. Teniendo en cuenta el concepto del cifrado asimétrico, la llave SSH privada no puede compartirse, porque de lo contrario se estaría poniendo en riesgo los datos que se encuentran cifrados, pues esta es la garantía para que quien tiene la clave púbica pueda de manera matemática verificar que se tiene la clave correspondiente a la pública. Se debe entender que lo que se cifra con una de las llaves se puede descifrar con la otra.

2. Mediante la utilización del siguiente comando (echo -n "password123" | sha256sum) se creó el hash para la contraseña de prueba “password123”, obteniendo el siguiente hash:
ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f.

Posteriormente se volvió a generar el hash de la misma palabra obteniendo el siguiente hash:
ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f. Comprobando la característica determinista del hashing, la cual indica que una misma entrada siempre producirá el mismo hash.

3. Nuevamente se utiliza el mismo comando (echo -n “alexander1409” | sha256sum), en esta oportunidad con otra palabra, obteniendo el siguiente hash:
7ca727b377e2e0ad47d330e4ab0db11ad2a19315a68bbdd14caf7e95930edbc2

Ahora y se le cambia la primera letra a la palabra, poniéndola en mayúscula y nuevamente se creó el hash, obteniendo el siguiente:
4bf8aec81f53ad59941f41679d3f2293c70acfaf3146fc9b2a297755c05738e1. Evidenciando la característica del efecto cascada, el cual indica que al cambiar solamente un dígito en la palabra, el hash cambia totalmente.

4. Un sistema, nunca debería guardar un hash sin salt (sin salar), pues cada vez que se crea un hash de una misma palabra, el resultado siempre será el mismo, en este sentido si un atacante crea una tabla arcoíris con con las palabras y su respectivo hash, al intentar ingresar a una base de datos que ha sido vulnerada podría obtener acceso, mientras que si se guarda con salt, a pesar de que el atacante tenga el hash de la palabra utilizada como contraseña, no logrará encontrar la coincidencia de la palabra y el salt aleatorio.
