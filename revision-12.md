# APLICADA 04:35 UTC: los 9 importantes y los 17 menores (textos, mascotas, plagas reguladas, iconos neutros y láminas).
# Revisión 12: frutales de los packs 55–58 (12 fichas)

Alcance: `/tmp/r12/fichas.txt` (12 registros con sus pies de lámina: pomera, perera, codonyer, cirerer, prunera, albercoquer, presseguer, nesprer, ametller, figuera, magraner, caquier) y las 12 láminas `lam_01.png`…`lam_12.png`, revisadas una a una.

Método: lectura campo por campo (`keys`, `conf`, `prec`, `cul`, `risk` y todo `huerto`) con criterio de fruticultura y toxicología. Contraste con EFSA, MAPA, AEP, IRTA, RHS, ASPCA y otras fuentes, casi siempre con WebSearch. Con WebFetch leí solo 4 páginas, antes de la orden de no usarlo: la nota de prensa de la EFSA, la página del MAPA sobre el fuego bacteriano, la ficha del IRTA sobre variedades de almendro y la hoja divulgativa del MAPA de 1986. Lo que no he podido confirmar va marcado como **«sin verificar»**.

Escala:
- **CRÍTICO**: puede causar daño.
- **IMPORTANTE**: dato inexacto con riesgo moderado, o un aviso que falta.
- **MENOR**: lo demás.

Resultado: **0 críticos, 9 importantes y 17 menores.**

## Lo que está bien

- **Almendra de albaricoque:** las cifras coinciden con la EFSA (dosis de referencia aguda de 20 µg/kg de peso). Un adulto puede comer 3 almendras pequeñas (370 mg) sin pasarse, y menos de media grande ya puede pasarse; en un niño pequeño, el límite es media almendra pequeña (60 mg). También está bien el aviso contra la «vitamina B17».
- **Amigdalina en pepitas y huesos:** el criterio es correcto y no alarma (unas pocas semillas tragadas enteras no son peligrosas). Los avisos de batidos con corazones, de licores caseros de níspero y de ramas marchitas de cerezo para el ganado son buenos.
- **Confusiones peligrosas bien resueltas:**
  - melocotonero frente a adelfa: alternas, aserradas y caducas frente a hojas de 3 en 3, enteras y perennes;
  - cerezo frente a laurel cerezo: olor a almendra amarga y racimos alargados;
  - higuera frente a ricino: hoja peltada, sin látex y cápsula con pinchos.
- **Látex de la higuera:** el aviso de fitofotodermatitis es completo (guantes, lavado, sol, ojos), con el «nunca para broncearse ni para verrugas».
- **Granado y caqui:**
  - granado: avisos de la corteza y la raíz;
  - caqui: aviso del fitobezoar (astringentes poco maduros, estómago operado).
- **Alergias:** LTP del melocotón en la piel y síndrome polen de abedul con las rosáceas.
- **Cultivo correcto:**
  - Marcos y portainjertos: M9/MM106, GF‑677, Gisela/Maxma, *P. mahaleb*, Marianna, membrillero para el peral con injerto intermedio para Williams, membrillero para el níspero.
  - Fructificación: lamburdas en pepita; ramitos de mayo; madera de un año en el melocotonero; brevas en madera del año anterior.
  - Poda en verano en cerezo y albaricoquero (goma).
  - Polinización: Lapins, Stella y Sweetheart, autofértiles; Conference, parcialmente partenocárpica; Marcona y Desmayo Largueta, autoincompatibles (en el MAPA, «Desmayo Largueta» y «Largueta» son sinónimos); Guara, Lauranne, Vairo, Marinada y Constantí, autofértiles (IRTA).
  - Roya del peral con sabinas; psila; avispilla y mancha ocre del almendro; lepra del melocotonero con cobre en la caída de la hoja y en el hinchado de yemas.
- **Figuras de calidad:** DOP Pera de Lleida, IGP Poma de Girona, DOP Melocotón de Calanda, DOP Nísperos Callosa d'En Sarrià, DOP Granada Mollar de Elche y DOP Kaki Ribera del Xúquer. Coinciden con el mapa de DOP/IGP de frutas del MAPA.
- **Teléfonos:** 91 562 04 20 en todos los `toxico` con riesgo de ingestión, y el 112 en albaricoquero y almendro.

---

## albercoquer

**I1. IMPORTANTE. `albercoquer.huerto.toxico` (y `prec`). El umbral para llamar no sirve para un niño**
- **Texto actual:** «Llama al 112 si hay síntomas; ante cualquier ingestión de varias almendras, al 91 562 04 20.»
- **Problema:** la propia ficha dice, bien, que en un niño pequeño ya es demasiado media almendra pequeña (EFSA). Pero el `toxico` solo manda llamar con «varias almendras». Unos padres cuyo hijo ha comido una o dos pueden no llamar, y los síntomas del cianuro pueden tardar en aparecer.
- **TEXTO NUEVO (`toxico`):**
  > ALMENDRA del hueso AMARGA, con mucha amigdalina (cianuro): no se come cruda. Síntomas de intoxicación: dolor de cabeza, mareo, vómitos, confusión, dificultad para respirar; pueden tardar unas horas en aparecer. Llama al 112 si hay síntomas. Si un NIÑO ha comido aunque sea UNA almendra de albaricoque, o un adulto más de 3 pequeñas, llama enseguida al 91 562 04 20, aunque esté bien.
- **Fuente:** EFSA, nota de prensa 160427.

**M8. MENOR. `albercoquer.huerto.variedades`. «Paviot (Rojo del Rosellón)»: equivalencia sin verificar**
- **Texto actual:** «… Mitger, Paviot (Rojo del Rosellón).»
- **Problema:** la Rouge du Roussillon es la variedad del Rosellón que figura en el pliego de la AOP «Abricots rouges du Roussillon». La Paviot aparece en los catálogos como variedad aparte, tardía y «en vía de desaparición» según Mercasa. No he encontrado ninguna fuente que diga que son la misma (**sin verificar**). Mejor no igualarlas.
- **TEXTO NUEVO:** «Búlida, Canino, Moniquí, Galta Roja, Mitger, Paviot y Rojo del Rosellón.»
- **Fuente:** Mercasa, *Albaricoque*; INAO, cahier des charges de los «Abricots rouges du Roussillon».

**M9. MENOR. `albercoquer.cul`. Amaretto «antiguamente»**
- **Texto actual:** «Con las almendras se hacía antiguamente el amaretto, después de quitarles el amargo en la industria.»
- **Problema:** se sigue haciendo hoy. Varias marcas aromatizan el amaretto con almendra de albaricoque tratada en la industria (**sin verificar** marca a marca). El «antiguamente» sugiere que ya no se hace, cuando lo que importa es que la industria la desamarga.
- **TEXTO NUEVO:** «El nombre científico armeniaca viene de Armenia, de donde los romanos creían que procedía; en realidad viene de Asia central y China. Algunos licores tipo amaretto se aromatizan con almendra de albaricoque, pero tratada en la industria para quitarle el cianuro: en casa no se puede hacer igual.»
- **Fuente:** Difford's Guide, *Amaretto liqueur*.

## ametller

**I2. IMPORTANTE. `ametller.prec` (y `huerto.toxico`). Falta el riesgo de atragantamiento en niños pequeños**
- **Texto actual (`prec`):** «Las almendras AMARGAS son tóxicas: si una amarga, escúpela. No las des a los niños ni las comas crudas en cantidad. Alergia a los frutos secos: puede ser grave.»
- **Problema:** la Asociación Española de Pediatría avisa de que los frutos secos enteros tienen alto riesgo de atragantamiento hasta los 3–6 años. Es la causa de accidente más probable con esta ficha, y no aparece.
- **TEXTO NUEVO (`prec`):**
  > Las almendras AMARGAS son tóxicas: si una amarga, escúpela y no comas más de ese árbol. No des almendras ENTERAS a menores de 6 años: se pueden atragantar; dáselas molidas o en crema. Alergia a los frutos secos: puede ser grave.
- **Añadir al final de `huerto.toxico`:** «Niños menores de 6 años: nunca almendras enteras (atragantamiento).»
- **Fuente:** AEP-En Familia, *5 verdades y 5 mitos sobre atragantamientos*.

**I3. IMPORTANTE. `ametller.cul`. La almendra amarga en repostería, contada como costumbre sin aviso**
- **Texto actual:** «La almendra amarga se usaba en pequeñas cantidades en repostería, siempre cocida y en dosis mínimas.»
- **Problema:** se lee como una receta. El horneado no elimina todo el cianuro, y la cantidad de amigdalina varía mucho de una almendra a otra; en casa no hay forma de dosificarla. Choca con el `prec` y el `toxico` de la misma ficha.
- **TEXTO NUEVO:** «La almendra amarga se usaba antes en repostería en cantidades mínimas; hoy se usa aroma de almendra amarga comercial, sin cianuro. No pongas almendras amargas en tus recetas.»
- **Fuente:** criterio toxicológico. La relación entre las almendras amargas y el cianuro está en la misma ficha y en la opinión de la EFSA sobre glucósidos cianogénicos (nota 160427).

**I4. IMPORTANTE. Lámina «Qué evitar» del almendro (rótulo «Almendra dulce: de árbol injertado») y `ametller.hab`. El injerto no garantiza almendra dulce**
- **Texto actual (lámina):** «Almendra dulce / de árbol injertado».
- **Problema:** el rótulo hace creer que todo almendro injertado es seguro. Pero el pie (franco de almendro) es un almendro de semilla. Si el injerto se seca y el árbol rebrota desde abajo, o si se dejan crecer chupones del pie, esas ramas pueden dar almendra amarga. Es un caso clásico en bancales abandonados. Que los francos de almendro puedan dar almendra amarga está **sin verificar** con fuente escrita, pero se sigue de la genética: el carácter amargo es recesivo y los francos salen de semilla.
- **TEXTO NUEVO (rótulo de la lámina):** «Almendra dulce / de variedad dulce conocida».
- **Añadir a `hab`:** «Ojo también con los almendros injertados viejos o abandonados: si las ramas han rebrotado del pie, por debajo del injerto, pueden dar almendras amargas.»
- **Fuente:** MAPA, Hoja Divulgativa 19/1986 (variedades de almendro). Criterio de fruticultura.

**I5. IMPORTANTE. `ametller.huerto.plagas`. Falta *Xylella fastidiosa***
- **Texto actual:** avispilla, mancha ocre, monilia y pulgón, heladas.
- **Problema:** *Xylella fastidiosa* es la plaga de cuarentena que más daño hace hoy al almendro en España (Baleares y Alicante). Según la Generalitat, Cataluña está libre (nota de prensa recogida por Agronews; fecha **sin verificar**). Precisamente por eso, avisar y no mover plantas es lo que importa.
- **TEXTO NUEVO (añadir como quinta línea):**
  > Xylella fastidiosa (bacteria de cuarentena, todavía no detectada en Cataluña): hojas que se secan desde el borde en verano y ramas que mueren sin causa clara. Avisa al Servei de Sanitat Vegetal de la Generalitat (por la oficina comarcal de Agricultura). No traigas plantas, estacas ni púas de injerto de Baleares ni de Alicante.
- **Fuentes:** CAIB, micrositio de *Xylella fastidiosa*; Agronews Castilla y León, «Cataluña asegura que está libre de la plaga Xylella fastidiosa»; MAPA, plan de contingencia de *Xylella fastidiosa*.

## caquier

**I6. IMPORTANTE. `caquier.huerto.variedades` y lámina «Qué evitar» (pie `evitar`). Sharon NO es una variedad no astringente**
- **Texto actual (`variedades`):** «Rojo Brillante (astringente), Hachiya (astringente), Fuyu y Sharon (no astringentes).»
- **Texto actual (pie `evitar`):** «… o elige variedades no astringentes (Fuyu, Sharon) o «persimon».»
- **Problema:** «Sharon» es una marca israelí de la variedad Triumph, que es ASTRINGENTE; se vende tratada después de cosecharla para quitarle la astringencia, igual que el Persimon. Mercasa la describe como «tratado para eliminar su astringencia». Quien plante un «Sharon» comerá frutos astringentes duros, justo lo que la ficha intenta evitar (fitobezoar).
- **TEXTO NUEVO (`variedades`):** «Rojo Brillante (astringente; tratado en almacén se vende como «persimon»), Hachiya y Triumph (astringentes; Triumph tratado se vende como «Sharon»), Fuyu y Jiro (no astringentes).»
- **TEXTO NUEVO (pie `evitar`, segunda parte):** «Cómelos bien maduros, o elige variedades no astringentes (Fuyu, Jiro) o fruta comprada como «persimon» o «Sharon», a la que ya se le ha quitado la astringencia.»
- **Fuentes:** Mercasa, *Caqui*; Frontiers in Genetics 2021 (Triumph entre los cultivares astringentes); UF/IFAS HS1483 (Fuyu y Jiro, no astringentes).

**M14. MENOR. `caquier.keys` y lámina «Flor». La flor no tiene 4 pétalos sueltos**
- **Texto actual:** «Flores pequeñas, de color crema, con 4 pétalos y un cáliz verde grande; mayo–junio». La lámina dibuja 4 pétalos separados en cruz.
- **Problema:** la corola del caqui es soldada, en forma de campanita o de urna, abierta en 4 lóbulos.
- **TEXTO NUEVO (`keys` y pie `flor`):** «Flores pequeñas de color crema, en forma de campanita abierta en 4 puntas, sobre un cáliz verde grande; mayo–junio.»
- **Lámina:** dibujar una campanita de 4 lóbulos en lugar de 4 pétalos libres.
- **Fuente:** criterio botánico (Ebenáceas, corola gamopétala).

## codonyer

**I7. IMPORTANTE. `codonyer.huerto.plagas`. Fuego bacteriano sin «avisa»**
- **Texto actual:** «Fuego bacteriano: también le afecta; poda por debajo y desinfecta la tijera.»
- **Problema:** *Cydonia* figura en la lista de huéspedes regulados de *Erwinia amylovora*. Casi toda Cataluña es zona protegida; quedan fuera Garrigues, Noguera, Pla d'Urgell, Segrià y Urgell. Las fichas de manzano y peral mandan avisar, y esta no.
- **TEXTO NUEVO:**
  > Fuego bacteriano (ramas, flores y frutitos que se secan como quemados, con la punta del brote doblada en gancho): es una enfermedad regulada. Poda bien por debajo, desinfecta la tijera, quema o entierra los restos y avisa al Servei de Sanitat Vegetal de la Generalitat.
- **Fuente:** MAPA, página sobre el fuego bacteriano.

**M4. MENOR. Lámina «Tallo» y «Raíz» del membrillero. Rótulos copiados de los árboles injertados**
- **Texto actual:** subtítulo del tallo, «Tronco leñoso; injertado», con la etiqueta «ramas tortuosas» señalando un tronco recto. Subtítulo de la raíz, «Leñosa: es la del portainjerto», con «unión del injerto».
- **Problema:** la ficha dice que se multiplica sobre todo por estaca o acodo y que es él quien hace de portainjerto. El pie de lámina dice «Arbusto o arbolito de ramas tortuosas, sin espinas» y «Raíz leñosa; se usa como portainjerto del peral». Lámina y pie se contradicen.
- **TEXTO NUEVO:**
  - subtítulo del tallo: «Arbolito de ramas tortuosas», con un dibujo de ramas torcidas;
  - subtítulo de la raíz: «Leñosa; sirve de portainjerto del peral», y quitar la etiqueta «unión del injerto».
- **Fuente:** coherencia interna.

## presseguer

**I8. IMPORTANTE. `presseguer.huerto.plagas`. Falta la sharka**
- **Texto actual:** lepra, pulgón, monilia y oídio, anarsia/grafolita/mosca.
- **Problema:** el melocotonero es uno de los principales huéspedes del virus de la sharka (*Plum pox virus*). Es una plaga regulada (no de cuarentena) en los viveros de la UE, y tiene programas de control en las comunidades autónomas. Las fichas de ciruelo y albaricoquero la citan; la de melocotonero no.
- **TEXTO NUEVO (añadir):**
  > Sharka, un virus que transmiten los pulgones: manchas y anillos claros en hojas y frutos, frutos deformes. No tiene cura: compra plantas con pasaporte fitosanitario y avisa al Servei de Sanitat Vegetal si la ves.
- **Fuentes:** EPPO Global Database, PPV000; Gobierno de Aragón, «Plagas vegetales: sharka».

**M10. MENOR. `presseguer.prec`. Faltan los cofactores de la alergia a LTP**
- **Texto actual:** «… en personas alérgicas puede dar picor de boca, urticaria e incluso reacciones graves.»
- **Problema:** en la alergia a la LTP, la reacción grave suele desencadenarse con cofactores: ejercicio después de comer, antiinflamatorios, alcohol. Es un dato práctico.
- **TEXTO NUEVO (añadir después de «reacciones graves»):** «Las reacciones graves son más probables si después de comerlo se hace ejercicio o se toman antiinflamatorios (como ibuprofeno) o alcohol. Pelarlo reduce el riesgo, pero no lo quita.»
- **Fuentes:** Clínica Universidad de Navarra, diccionario médico, «alergia al melocotón»; Pediatría Atención Primaria, revisión «Alergia alimentaria».

**M11. MENOR. `presseguer.huerto.variedades`. «Calanda» no es una variedad**
- **Texto actual:** «Melocotón amarillo (Baby Gold, Calanda) …»
- **Problema:** Calanda es la DOP; el tipo Calanda agrupa varias variedades tardías amarillas. Los nombres Jesca y Evaisa están **sin verificar** aquí.
- **TEXTO NUEVO:** «Melocotón amarillo (Baby Gold, tipo Calanda tardío), Royal Glory, Spring Lady; nectarinas (Big Top); paraguayos (UFO y otros).»
- **Fuente:** MAPA, mapa de DOP/IGP de frutas.

**M17. MENOR. `presseguer`, `perera` y `pomera`, `huerto.plagas`. Falta la chinche marmorada**
- **Problema:** *Halyomorpha halys* (bernat marbrejat) está establecida en Cataluña desde 2016 y daña sobre todo peral, manzano y melocotonero. La Generalitat ha creado un comité técnico para esta plaga.
- **TEXTO NUEVO (añadir en `perera`; también en `pomera` y `presseguer`):**
  > Chinche marmorada (Halyomorpha halys), un chinche marrón que pica los frutos y los deja deformes, con zonas duras y corchosas: redes antiinsectos y recoger las chinches a mano.
- **Fuentes:** IRTA, «The Brown Marmorated Stink Bug, seven years in Catalonia»; Nació Digital, comité técnico del bernat marbrejat; EPPO, distribución en España.

## nesprer

**I9. IMPORTANTE. `nesprer.huerto.plagas`. Falta el fuego bacteriano**
- **Problema:** *Eriobotrya* está en la lista de huéspedes regulados de *Erwinia amylovora*. El níspero de patio es muy frecuente en la costa catalana, que es zona protegida.
- **TEXTO NUEVO (sustituir la línea de golpes de sol por esta, o añadirla como quinta):**
  > Fuego bacteriano (ramas y racimos de flores que se secan como quemados): es una enfermedad regulada. Poda bien por debajo, desinfecta la tijera y avisa al Servei de Sanitat Vegetal de la Generalitat.
- **Fuente:** MAPA, página sobre el fuego bacteriano (lista de géneros huéspedes).

## pomera y perera

**M16. MENOR. `pomera.huerto.plagas` y `perera.huerto.plagas` (fuego bacteriano). «Avisa a Sanidad Vegetal» es vago, y falta el porqué**
- **Texto actual:** «… desinfecta la tijera y avisa a Sanidad Vegetal.»
- **Problema:** conviene decir a quién se avisa en Cataluña y explicar que casi toda Cataluña es zona protegida. Las comarcas de Lleida citadas en el `hab` del peral (Segrià, Pla d'Urgell, Noguera) están fuera de la zona protegida porque allí ya está establecida.
- **TEXTO NUEVO (cola común para manzano, peral, membrillero y níspero):**
  > … avisa al Servei de Sanitat Vegetal de la Generalitat (por la oficina comarcal de Agricultura). Casi toda Cataluña es zona protegida: compra los frutales con pasaporte fitosanitario y no traigas plantas ni púas de fuera.
- **Fuentes:** MAPA, página sobre el fuego bacteriano; Interempresas, foco de fuego bacteriano en Santa Coloma de Farners.

**M15. MENOR. `pomera.huerto.variedades` frente a `harv` y `cosecha`. La poma de Sant Joan madura en junio**
- **Texto actual:** «poma de Sant Joan (muy temprana)», con cosecha `[7,8,9,10]`.
- **Problema:** por su nombre, se cosecha hacia el 24 de junio, fuera del intervalo de la ficha.
- **TEXTO NUEVO:** añadir el 6 a `harv` y a `huerto.cosecha` (`[6,7,8,9,10]`), o cambiar el texto a «poma de Sant Joan (muy temprana, finales de junio)».
- **Fuente:** coherencia interna. La fecha exacta está **sin verificar**.

**M3. MENOR. Lámina «Hoja» del peral. Rótulo solapado**
- **Problema:** «BRILLANTE, dientes finos» se monta sobre el borde superior izquierdo de la hoja.
- **Corrección:** mover el rótulo hacia la izquierda o hacia arriba, fuera del contorno, con su línea guía.

## cirerer

**M5. MENOR. `cirerer.cul`. «cuas de cirera»**
- **Texto actual:** «Los rabillos (cuas de cirera) se guardaban secos …»
- **Problema:** en catalán, el plural de «cua» es «cues».
- **TEXTO NUEVO:** «Los rabillos (cues de cirera) se guardaban secos para hacer infusiones.»
- **Fuente:** ortografía catalana (plural de los nombres en -a: -es).

## prunera

**M6. MENOR. `prunera.huerto.polinizacion` (y `necesita`). No todas las Reina Claudia necesitan pareja**
- **Texto actual:** «… las japonesas y la Reina Claudia necesitan otra variedad compatible.»
- **Problema:** la Reina Claudia de Oullins, que la propia ficha cita, es autofértil (RHS). La que necesita polinizadora es la Reina Claudia verde. Entre las japonesas, Santa Rosa es en parte autofértil (**sin verificar** con fuente aquí).
- **TEXTO NUEVO:** «Muchas europeas son autofértiles (Stanley, d'Agen, Reina Claudia de Oullins); la Reina Claudia verde y casi todas las japonesas necesitan otra variedad compatible que florezca a la vez.»
- **Fuente:** RHS, «Prunus domestica 'Reine-Claude d'Oullins'».

**M7. MENOR. `prunera.huerto.pasos[3]`. Frase rota**
- **Texto actual:** «Aclara los frutos si hay demasiados: dejan de romper las ramas.»
- **TEXTO NUEVO:** «Aclara los frutos si hay demasiados: así no se rompen las ramas y las ciruelas engordan más.»

## figuera

**M12. MENOR. `figuera.huerto.polinizacion`. Los tipos de Esmirna no son «antiguos»**
- **Texto actual:** «Algunos tipos antiguos (de Esmirna) necesitan la avispilla …»
- **Problema:** «Esmirna» es un tipo de higuera, no una época. Hay variedades de este tipo, actuales y comerciales, que necesitan caprificación.
- **TEXTO NUEVO:** «Las higueras comunes dan higos sin polinizar. Las del tipo Esmirna necesitan la avispilla que vive en la higuera silvestre (cabrahígo); si no la hay cerca, los higos se caen pequeños.»
- **Fuente:** criterio de fruticultura.

## magraner

**M13. MENOR. `magraner.cul`. Etimología de Granada dudosa**
- **Texto actual:** «Dio nombre a la ciudad de Granada y aparece en su escudo.»
- **Problema:** lo más aceptado es que el nombre de la ciudad viene del árabe *Garnata* (*Igranata*), de origen prerromano o discutido, y que la granada del escudo es una asociación posterior por el parecido del nombre.
- **TEXTO NUEVO:** «La granada aparece en el escudo de la ciudad de Granada y en el de España, aunque el nombre de la ciudad viene probablemente del árabe Garnata y no de la fruta.»
- **Fuentes:** Toponhisp, «Granada»; El Debate, «El verdadero origen del nombre de Granada».

## Transversales

**M1. MENOR. `toxico` de pomera, perera, cirerer, prunera, albercoquer, presseguer, nesprer, figuera y caquier. Falta un aviso para mascotas**
- **Problema:**
  - La ASPCA clasifica como tóxicos para perros, gatos y caballos los tallos, las hojas y las semillas de los *Prunus* (cerezo, ciruelo, albaricoquero, melocotonero), por los glucósidos cianogénicos, sobre todo al marchitarse. También la higuera, por el látex y los psoralenos.
  - Los huesos enteros y las semillas de caqui obstruyen el intestino de los perros. Que la ASPCA lo diga para el caqui está **sin verificar**.
  - En un huerto con perro es un accidente frecuente.
- **TEXTO NUEVO (frase final para los *Prunus* y los de pepita):** «Perros y gatos: no dejes que muerdan huesos, pepitas ni ramas cortadas (cianuro y obstrucción intestinal); ante dudas, al veterinario.»
- **TEXTO NUEVO (higuera):** «Perros y gatos: las hojas y el látex les irritan la boca, el estómago y la piel.»
- **Fuentes:** ASPCA, fichas de *cherry*, *apricot*, *peach*, *plum* y *fig*.

**M2. MENOR. Láminas «Qué evitar» de perera, codonyer, prunera y nesprer. La cruz de «evitar» sobre plantas que no son peligrosas**
- **Problema:** el manzano, el membrillero japonés, el endrino y el níspero europeo llevan la cruz (✕) de «evitar», aunque los pies dicen «No es una confusión peligrosa» y los cuatro son comestibles o útiles. Se puede leer como «es tóxico».
- **Corrección:** en estas cuatro láminas, usar un icono neutro (por ejemplo, «≠» o un círculo gris) para la planta parecida, y reservar la ✕ roja para las confusiones peligrosas (laurel cerezo, adelfa, almendra amarga, corteza del granado, látex de la higuera, caquis astringentes).

---

## Fuentes

- EFSA, «Apricot kernels pose risk of cyanide poisoning» (nota 160427): https://www.efsa.europa.eu/en/press/news/160427
- MAPA, «Fuego bacteriano»: https://www.mapa.gob.es/es/agricultura/temas/sanidad-vegetal/organismos-nocivos/fuego-bacteriano/default.aspx
- Reglamento (UE) 2019/2072, anexo III (zonas protegidas): https://legislation.gov.uk/eur/2019/2072/annex/III/2019-11-28?view=plain
- Interempresas, «Cataluña detecta y actúa contra un foco de fuego bacteriano en una finca de perales de Santa Coloma de Farners»: https://www.interempresas.net/Horticola/188207-Cataluna-detecta-actua-foco-fuego-bacteriano-finca-perales-Santa-Coloma-Farners.html
- Mercasa, *Caqui*: https://www.mercasa.es/wp-content/uploads/2022/02/Caqui.pdf
- Frontiers in Genetics 2021 (cultivares astringentes, «Triumph»): https://frontiersin.org/articles/10.3389/fgene.2021.670929/full
- UF/IFAS HS1483 (Fuyu y Jiro, no astringentes): https://ask.ifas.ufl.edu/publication/HS1483
- Mercasa, *Albaricoque*: https://www.mercasa.es/media/productos/Albaricoque.pdf
- INAO, cahier des charges «Abricots rouges du Roussillon»: https://extranet.inao.gouv.fr/fichier/PNOCDCAbricotsRougesRoussillon.pdf
- Difford's Guide, «Amaretto liqueur»: https://www.diffordsguide.com/encyclopedia/122/bws/amaretto-liqueur
- AEP-En Familia, «5 verdades y 5 mitos sobre atragantamientos»: https://enfamilia.aeped.es/printpdf/noticias/5-verdades-5-mitos-sobre-atragantamientos
- MAPA, Hoja Divulgativa 19/1986 (variedades de almendro): https://www.mapa.gob.es/ministerio/pags/biblioteca/hojas/hd_1986_19.pdf
- IRTA, variedades de almendro: https://transferencia.irta.cat/wp-content/uploads/2020/03/VARIEDADES_-ALMENDRO_ESP_web.pdf
- CAIB, *Xylella fastidiosa*: https://www.caib.es/sites/xf/ca/xylella_fastidiosa/
- Agronews, «Cataluña asegura que está libre de la plaga Xylella fastidiosa»: https://www.agronewscastillayleon.com/cataluna-asegura-que-esta-libre-de-la-plaga-xylella-fastidiosa/
- MAPA, plan de contingencia de *Xylella fastidiosa*: https://servicio.mapama.gob.es/en/agricultura/temas/sanidad-vegetal/250115_pnc_xylella_fastidiosa_actualizacion_limpio_tcm38-584483.pdf
- EPPO, *Plum pox virus*: https://gd.eppo.int/taxon/PPV000/datasheet
- Gobierno de Aragón, «Plagas vegetales: sharka»: https://www.aragon.es/-/plagas-vegetales-sharka
- RHS, «Prunus domestica 'Reine-Claude d'Oullins'»: https://www.rhs.org.uk/plants/521275/prunus-domestica-reine-claude-doullins/details
- Clínica Universidad de Navarra, «Alergia al melocotón»: https://www.cun.es/diccionario-medico/terminos/alergia-melocoton
- Pediatría Atención Primaria, «Alergia alimentaria»: https://pap.es/files/1116-3758-pdf/009_RPAP_2122_Alergia_alimentaria.pdf
- IRTA, «The Brown Marmorated Stink Bug, seven years in Catalonia»: https://transferencia.irta.cat/en/activitats/the-brown-marmorated-stink-bug-seven-years-in-catalonia-situation-and-prospects/
- Nació Digital, comité técnico del bernat marbrejat: https://naciodigital.cat/lleida/societat/agricultura-crea-un-comite-tecnic-per-fer-front-a-la-plaga-del-bernat-marbrejat.html
- EPPO, *Halyomorpha halys* en España: https://gd.eppo.int/taxon/HALYHA/distribution/ES
- MAPA, mapa de DOP/IGP de frutas: https://www.mapa.gob.es/es/cartografia-y-sig/publicaciones/alimentacion/mapa_dop_igp_frutas
- Toponhisp, «Granada»: https://toponhisp.org/es/toponimia-de-larc-mediterrani/toponimo/granada
- El Debate, «El verdadero origen del nombre de Granada»: https://www.eldebate.com/espana/andalucia/20240805/verdadero-origen-nombre-granada-cns_177743.html
- ASPCA, *cherry*: https://www.aspca.org/pet-care/aspca-poison-control/toxic-and-non-toxic-plants/cherry
- ASPCA, *apricot*: https://www.aspca.org/pet-care/aspca-poison-control/toxic-and-non-toxic-plants/apricot
- ASPCA, *peach*: https://www.aspca.org/pet-care/aspca-poison-control/toxic-and-non-toxic-plants/peach
- ASPCA, *plum*: https://www.aspca.org/pet-care/aspca-poison-control/toxic-and-non-toxic-plants/plum
- ASPCA, *fig*: https://aspca.org/pet-care/animal-poison-control/toxic-and-non-toxic-plants/fig
