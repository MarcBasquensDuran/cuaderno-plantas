/* Packs de remedios del Cuaderno de plantas medicinales.
   Cada pack añade fichas de remedios (REM) y, a partir del pack 9, plantas nuevas (NEWPL). */
window.PACKS=[];window.REM={};window.NEWPL=[];

/* ===== Pack 1 ===== */
window.PACKS.push({n:1,fecha:'2026-12-10 22:30',titulo:'Las imprescindibles de la despensa',ids:['romani','farigola','camamilla'],nota:'Tres plantas que casi todo el mundo tiene a mano y que cubren digestión, catarros, piel y músculos.'});

window.REM['romani']={
resumen:'Digestiones pesadas y gases; cansancio muscular y articular, y manos y pies fríos (en fricciones y baños).',
dosis:{adulto:'Infusión: 1–2 g de hoja seca (1 cucharadita rasa ≈ 1–1,5 g) en 150 ml de agua, después de comer.',max:'6 g de hoja seca al día, unas 3 tazas.',ninos:'No recomendado en menores de 12 años, ni en infusión ni en baños.',duracion:'Uso puntual tras las comidas. Si las molestias siguen más de 2 semanas, consulta al médico.',inter:'Embarazo y lactancia: evita las dosis medicinales. Si tienes cálculos u obstrucción biliar o enfermedad del hígado, consulta antes. No lo apliques sobre piel herida o irritada.'},
recetas:[
{t:'Infusión digestiva',para:'Digestiones pesadas y gases',ing:['1 cucharadita rasa de hoja seca (o una ramita fresca de 5 cm)','150 ml de agua'],pasos:['Calienta el agua hasta que empiece a hervir y apaga.','Viértela sobre el romero y tapa la taza.','Deja reposar 10 minutos y cuela.','Tómala templada después de comer, hasta 3 veces al día.'],consejo:'Tapar es clave: retiene los aceites aromáticos, que son la parte activa. No la hiervas con la planta dentro.',conserva:'Recién hecha. Como mucho 24 h en la nevera.'},
{t:'Alcohol de romero',para:'Fricciones en músculos y articulaciones cansados, piernas pesadas',ing:['50 g de puntas floridas secas (o 100 g frescas, bien secas por fuera)','500 ml de alcohol de 70° de farmacia','Frasco de vidrio con tapa'],pasos:['Mete el romero en el frasco y cúbrelo del todo con el alcohol.','Cierra y guárdalo 3 semanas en un sitio oscuro, agitando cada día.','Filtra con una tela fina, exprime bien y embotella con etiqueta y fecha.','Aplica unas gotas frotando la zona 1–2 veces al día.'],consejo:'Solo uso externo. Nunca sobre heridas, mucosas ni en niños pequeños. Es inflamable: lejos del fuego.',conserva:'1–2 años bien cerrado y a oscuras.'},
{t:'Aceite de romero para masaje',para:'Masaje de espalda, piernas y cuero cabelludo',ing:['30 g de romero seco','300 ml de aceite de oliva'],pasos:['Pon el romero y el aceite en un tarro dentro de un cazo con agua (baño maría).','Calienta a fuego muy suave 2 horas sin que el aceite llegue a humear.','Deja enfriar, filtra y guarda en botella oscura.'],consejo:'Si prefieres sin calor, macéralo 4 semanas en un lugar templado agitando a menudo. Prueba primero en un trocito de piel.',conserva:'6–12 meses. Si huele a rancio, tíralo.'},
{t:'Baño de pies estimulante',para:'Pies fríos y cansancio al final del día',ing:['50 g de romero seco','1 litro de agua','Una palangana con agua a 35–38 °C'],pasos:['Hierve el romero en el litro de agua 5 minutos y deja reposar 15 tapado.','Cuela y añádelo a la palangana.','Mantén los pies 10–20 minutos y sécalos bien.'],consejo:'Mejor por la mañana o a media tarde: es estimulante. Evita baños completos si tienes problemas de corazón o de tensión, fiebre alta o heridas abiertas. No en menores de 12 años.',conserva:'Prepáralo en el momento.'}
],
sobre:{hay:'Con la hoja en infusión es muy difícil llegar a intoxicarse. El riesgo real es el aceite esencial ingerido, sobre todo en niños, y tomar cantidades muy grandes de planta durante días.',sintomas:'Dolor de estómago, náuseas, vómitos e irritación intestinal o renal. Con aceite esencial ingerido: somnolencia, confusión y convulsiones.',consecuencias:'El exceso de infusión da molestias que ceden en horas al dejarla. El aceite esencial ingerido puede ser grave.',hacer:['Deja de tomarlo enseguida.','Si solo hay molestias digestivas leves tras infusiones, bebe agua a sorbos y vigila.','Si alguien ha tragado aceite esencial, sobre todo un niño, llama ya al 91 562 04 20 (Información Toxicológica, 24 h). No provoques el vómito.','Si hay convulsiones, desmayo o dificultad para respirar: 112.'],frenar:'No hay antídoto: se suspende, se tratan los síntomas y se vigila. Ten a mano el frasco o la planta para decir qué y cuánto se tomó.'},
fuente:'Posología según la monografía de la EMA (HMPC) sobre hoja de romero: 2–6 g al día en infusión; consultar si los síntomas duran más de 2 semanas.'};

window.REM['farigola']={
resumen:'Tos con mucosidad y catarros; dolor de garganta (gargarismos); digestiones pesadas.',
dosis:{adulto:'1–2 g de planta seca por taza de 150 ml (1 cucharadita rasa ≈ 1 g), hasta 3–4 tazas al día.',max:'8 g de planta seca al día (4 tazas de 2 g).',ninos:'La EMA no recomienda la infusión en menores de 12 años (faltan datos). En niños, solo con consejo del pediatra.',duracion:'Si la tos dura más de 1 semana o aparece fiebre alta, ahogo o esputo con sangre, ve al médico.',inter:'Evítala si tienes alergia a otras labiadas (romero, orégano, menta). En embarazo y lactancia, solo como condimento, no como remedio.'},
recetas:[
{t:'Infusión para la tos',para:'Tos con mucosidad y catarro',ing:['1–2 cucharaditas rasas de farigola seca','150 ml de agua','1 cucharadita de miel (opcional)'],pasos:['Vierte el agua recién hervida sobre la farigola.','Tapa y deja reposar 10 minutos.','Cuela, deja templar y añade la miel.','Hasta 3 tazas al día, la última antes de dormir.'],consejo:'La miel calma la garganta, pero nunca a menores de 1 año. Tomarla caliente y a sorbos ayuda a soltar la mucosidad.',conserva:'Recién hecha.'},
{t:'Jarabe de farigola y miel',para:'Tos de catarro, para tenerlo listo varios días',ing:['20 g de farigola seca','250 ml de agua','250 g de miel'],pasos:['Prepara una infusión concentrada: agua hirviendo sobre la farigola, tapada 15 minutos.','Cuela exprimiendo bien.','Cuando esté tibia (por debajo de 40 °C), mezcla con la miel hasta disolverla.','Guarda en un frasco limpio en la nevera. Adultos: 1 cucharada sopera 3 veces al día. Nunca a menores de 1 año (la miel puede causar botulismo infantil) y, en menores de 12, solo con consejo del pediatra.'],consejo:'No calientes la miel: pierde aroma y propiedades. Usa siempre una cuchara limpia.',conserva:'2 semanas en la nevera. Si fermenta o hace burbujas, tíralo.'},
{t:'Gargarismos para la garganta',para:'Dolor e irritación de garganta y boca',ing:['2 cucharaditas de farigola seca','150 ml de agua'],pasos:['Prepara la infusión tapada 10 minutos y cuela.','Déjala templar.','Haz gárgaras 30 segundos, 3–4 veces al día, y escupe.'],consejo:'Puedes añadir una pizca de sal. Si el dolor dura más de una semana o hay placas y fiebre, al médico.',conserva:'Del día.'},
{t:'Vahos de farigola',para:'Nariz tapada y catarro',ing:['2 cucharadas de farigola seca','1 litro de agua recién hervida'],pasos:['Pon la planta en un bol grande y vierte el agua.','Cubre la cabeza con una toalla y respira el vapor a un palmo, 5–10 minutos.','Repite 2 veces al día.'],consejo:'Cierra los ojos. No en menores de 12 años ni si tienes asma sin consultar; cuidado con las quemaduras.',conserva:'Para usar en el momento.'}
],
sobre:{hay:'Con la infusión es rara. Su aceite esencial (rico en timol) sí es tóxico ingerido en cantidad.',sintomas:'Náuseas, vómitos, dolor abdominal y mareo. Con aceite esencial: irritación de boca y estómago, dolor de cabeza y, en casos graves, convulsiones. En alérgicos, ronchas o ahogo.',consecuencias:'Las molestias por exceso de infusión pasan al dejarla. El aceite esencial ingerido puede necesitar atención médica.',hacer:['Deja de tomarla.','Bebe agua a sorbos y vigila si solo hay molestias leves.','Si se ha tragado aceite esencial o el malestar es intenso: 91 562 04 20 (Información Toxicológica). No provoques el vómito.','Ahogo, hinchazón de cara o convulsiones: 112.'],frenar:'Suspender y tratar los síntomas. No hay antídoto específico.'},
fuente:'Posología según la monografía de la EMA (HMPC) sobre Thymi herba: 1–2 g en 150 ml, 3–4 veces al día; la infusión no se recomienda en menores de 12 años; consultar si dura más de 1 semana.'};

window.REM['camamilla']={
resumen:'Gases, hinchazón y pequeños espasmos digestivos; resfriado (vahos); boca y garganta irritadas; piel irritada y pequeñas heridas.',
dosis:{adulto:'Infusión: 1,5–4 g de flor seca (1–2 cucharadas) en 150 ml, 3–4 veces al día.',max:'16 g de flor seca al día (4 tazas de 4 g).',ninos:'Dosis de la EMA para molestias digestivas: de 6 meses a 2 años, 0,5–1 g; de 2 a 6 años, 1–1,5 g; de 6 a 12 años, 1,5–3 g; cada una 2–4 veces al día. En menores de 6 meses, no. En bebés, consulta antes al pediatra.',duracion:'Si los síntomas siguen más de 1 semana, consulta. Uso en piel: hasta 1 semana.',inter:'No la uses si tienes alergia a las compuestas (margarita, árnica, artemisa). Se han descrito interacciones con anticoagulantes como la warfarina: consulta si los tomas.'},
recetas:[
{t:'Infusión digestiva',para:'Gases, hinchazón y retortijones leves',ing:['1 cucharada de cabezuelas secas (2–3 g)','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre las flores.','Tapa y deja reposar 5–10 minutos.','Cuela y tómala templada después de comer o entre horas, hasta 3–4 al día.'],consejo:'Más de 10 minutos de reposo la vuelve amarga. Las flores enteras guardan mejor el aroma que el polvo de bolsita.',conserva:'Recién hecha.'},
{t:'Vahos para el resfriado',para:'Nariz tapada y garganta seca',ing:['2–3 cucharadas de flor seca','500 ml de agua recién hervida'],pasos:['Pon las flores en un bol y vierte el agua.','Cubre la cabeza con una toalla y respira el vapor a un palmo durante 10 minutos.','Hasta 2–3 veces al día.'],consejo:'Ojos cerrados y cuidado con quemarte. No en menores de 6 años.',conserva:'Para usar en el momento.'},
{t:'Enjuague para boca y encías',para:'Aftas, encías irritadas, garganta',ing:['1–2 cucharadas de flor seca','100 ml de agua'],pasos:['Prepara la infusión tapada 10 minutos y cuela.','Déjala templar.','Enjuaga o haz gárgaras varias veces al día.'],consejo:'Si una llaga no cura en 2 semanas, que la vea el médico o el dentista. En alérgicos puede dar reacción en la boca. En menores de 12 años, consulta antes.',conserva:'Del día.'},
{t:'Compresas para la piel irritada',para:'Rojeces, quemadura solar leve, pequeñas rozaduras',ing:['2 cucharadas de flor seca','200 ml de agua','Gasas limpias'],pasos:['Prepara una infusión concentrada, tapada 10 minutos, y cuela.','Déjala enfriar (en la nevera alivia más).','Empapa una gasa y déjala 10–15 minutos sobre la zona, 2–3 veces al día.'],consejo:'No la uses en los ojos: una infusión casera no es estéril. No sobre heridas profundas, grandes o infectadas. En menores de 12 años, consulta antes.',conserva:'Hasta 24 h en la nevera, tapada.'}
],
sobre:{hay:'Prácticamente no tiene sobredosis tóxica. El riesgo es la alergia, rara pero a veces grave, y vómitos si se toma muy concentrada y en gran cantidad.',sintomas:'Alergia: picor, ronchas, hinchazón de labios, lengua o párpados, dificultad para respirar. Exceso: náuseas o vómitos.',consecuencias:'El exceso pasa al dejarla. Una alergia grave (anafilaxia) es una urgencia.',hacer:['Deja de tomarla o de aplicarla.','Si el malestar es intenso, llama al 91 562 04 20 (Información Toxicológica, 24 h).','Ronchas leves: lava la zona con agua y vigila; si no ceden, consulta.','Hinchazón de cara, lengua o garganta, o falta de aire: 112 inmediatamente.'],frenar:'Retirar la planta. Una reacción alérgica grave se trata en urgencias; si ya tienes adrenalina recetada, úsala.'},
fuente:'Posología según la monografía de la EMA (HMPC) sobre flor de manzanilla: 1,5–4 g en 150 ml, 3–4 veces al día; consultar si los síntomas duran más de 1 semana; contraindicada en alergia a las compuestas.'};

/* ===== Pack 2 ===== */
window.PACKS.push({n:2,fecha:'2026-12-10 23:00',titulo:'Digestión, calma y piel',ids:['herba-sana','tarongina','calendula'],nota:'La menta para después de comer, la melisa para los nervios y el sueño, y la caléndula como botiquín de la piel.'});

window.REM['herba-sana']={
resumen:'Digestiones pesadas, gases y pequeños espasmos; aliento y boca frescos.',
dosis:{adulto:'Infusión: 1,5–3 g de hoja seca (1–2 cucharaditas) en 150 ml, 3 veces al día.',max:'9 g de hoja seca al día, unas 3 tazas.',ninos:'De 4 a 11 años, solo hierbabuena (M. spicata) de huerto: 1 g por taza, 2–3 veces al día y pocos días. La menta borda silvestre (M. suaveolens), solo adultos. Nunca en menores de 4 años, y nada de mentol ni aceite de menta en la cara o el pecho de bebés y niños pequeños.',duracion:'Si las molestias siguen más de 2 semanas, consulta al médico.',inter:'Puede empeorar el reflujo y la acidez. Con cálculos biliares, consulta. Embarazo y lactancia: como remedio no se recomienda por falta de datos; como condimento, sin problema.'},
recetas:[
{t:'Infusión digestiva',para:'Pesadez, gases y retortijones leves',ing:['1–2 cucharaditas de hoja seca (u 8–10 hojas frescas)','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre las hojas.','Tapa y deja reposar 5–10 minutos.','Cuela y tómala después de comer, hasta 3 al día.'],consejo:'Tapada conserva el mentol. Si tienes acidez o reflujo, mejor camamilla.',conserva:'Recién hecha; fría en la nevera hasta 24 h.'},
{t:'Té moruno de herba sana',para:'Sobremesa digestiva',ing:['1 cucharadita de té verde','Un manojo de herba sana fresca','250 ml de agua','Azúcar al gusto (opcional)'],pasos:['Escalda el té con un poco de agua caliente y tira esa primera agua.','Añade la herba sana y el resto del agua recién hervida.','Deja reposar 3–4 minutos y sirve.'],consejo:'El té verde lleva cafeína: no lo tomes por la noche ni lo des a niños.',conserva:'Recién hecho.'},
{t:'Enjuague para el aliento',para:'Mal aliento y boca pastosa',ing:['2 cucharaditas de hoja seca','150 ml de agua'],pasos:['Prepara la infusión tapada 10 minutos y cuela.','Deja templar.','Enjuaga 30 segundos y escupe, 2–3 veces al día.'],consejo:'Si el mal aliento persiste, puede venir de encías, dientes o estómago: que lo mire el dentista.',conserva:'Del día.'},
{t:'Herba sana seca para todo el año',para:'Tener reserva de calidad',ing:['Tallos de herba sana cortados antes de florecer'],pasos:['Corta por la mañana, cuando se ha secado el rocío.','Haz manojos pequeños y cuélgalos boca abajo a la sombra, en un sitio ventilado.','Cuando las hojas crujan (1–2 semanas), desmenúzalas y guárdalas en un tarro de vidrio con etiqueta y fecha.'],consejo:'No la seques al sol ni con calor: pierde el aroma. Guarda las hojas enteras y desmenúzalas al usarlas.',conserva:'Hasta 12 meses en un tarro bien cerrado y a oscuras.'}
],
sobre:{hay:'Con la hoja en infusión es muy rara. El peligro es el aceite esencial y el mentol concentrado, sobre todo en niños pequeños.',sintomas:'Exceso de infusión: ardor, acidez y náuseas. Aceite esencial tragado: vómitos, somnolencia y convulsiones. En bebés, el mentol en la cara puede cerrar la glotis y cortar la respiración.',consecuencias:'El exceso de infusión pasa al dejarla. El aceite esencial ingerido o el mentol en un bebé son una urgencia.',hacer:['Si hay dificultad para respirar, convulsiones o desmayo: 112 ya.','Deja de tomarla.','Si se ha tragado aceite esencial, sobre todo un niño, llama al 91 562 04 20 (Información Toxicológica). No provoques el vómito.','Molestias leves de estómago: agua a sorbos y vigilar.'],frenar:'Suspender y tratar los síntomas; no hay antídoto específico.'},
fuente:'La EMA tiene monografía de la menta piperita (Mentha x piperita), no de la herba sana; usamos sus cantidades como referencia prudente: 1,5–3 g por taza 3 veces al día en adultos, solo a partir de 4 años, y consulta si dura más de 2 semanas.'};

window.REM['tarongina']={
resumen:'Nervios, ansiedad leve y dificultad para dormir; digestiones nerviosas con gases.',
dosis:{adulto:'Infusión: 1,5–4,5 g de hoja seca (1–3 cucharaditas) en 150 ml, de 1 a 3 veces al día.',max:'13,5 g de hoja seca al día (3 tazas de 4,5 g).',ninos:'La EMA no la recomienda en menores de 12 años (faltan datos).',duracion:'Si los síntomas duran más de 2 semanas, consulta al médico.',inter:'Embarazo y lactancia: no recomendada (faltan datos). Puede sumar efecto a sedantes, somníferos y alcohol. Con medicación para el tiroides, consulta antes de tomarla seguido.'},
recetas:[
{t:'Infusión para la noche',para:'Nervios y dificultad para dormir',ing:['1–2 cucharaditas de hoja seca (o 8–10 hojas frescas)','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre las hojas.','Tapa y deja reposar 10 minutos.','Cuela y tómala 30–60 minutos antes de acostarte.'],consejo:'Fresca es mucho más aromática que seca. Combina bien con til·la. Si te da sueño, no conduzcas.',conserva:'Recién hecha.'},
{t:'Sobremesa de tarongina y herba sana',para:'Digestiones con nervios o gases',ing:['1 cucharadita de tarongina seca','1 cucharadita de herba sana seca','200 ml de agua'],pasos:['Pon las dos hierbas en la taza.','Vierte el agua recién hervida y tapa 8 minutos.','Cuela y tómala después de comer.'],consejo:'Sin la herba sana si tienes acidez o reflujo.',conserva:'Recién hecha.'},
{t:'Cubitos de tarongina fresca',para:'Tener el aroma fresco todo el año',ing:['Hojas frescas de tarongina','Agua','Cubitera'],pasos:['Lava y seca las hojas.','Pon 3–4 hojas en cada hueco de la cubitera y cúbrelas de agua.','Congela y guarda los cubitos en una bolsa con fecha. Para una infusión, echa un cubito en la taza con agua recién hervida.'],consejo:'Se conserva mucho mejor que seca, que pierde el aroma en pocos meses.',conserva:'3 meses en el congelador.'},
{t:'Secar tarongina sin perder aroma',para:'Reserva seca',ing:['Tallos cortados antes de florecer'],pasos:['Corta en un día seco y sécala enseguida: si espera, ennegrece.','Separa las hojas y extiéndelas en capa fina sobre papel, a la sombra y con corriente de aire.','En cuanto crujan, guárdalas en tarro de vidrio opaco.'],consejo:'Es de las plantas que más aroma pierde al secarse: mejor secas pequeñas cantidades y a menudo.',conserva:'6 meses con buen aroma.'}
],
sobre:{hay:'No se han descrito casos de sobredosis. Con mucha cantidad, o junto con sedantes o alcohol, puede dar mucho sueño.',sintomas:'Somnolencia, mareo y torpeza; raramente molestias digestivas o alergia.',consecuencias:'Riesgo de caídas o accidentes si se conduce o se manejan máquinas con sueño.',hacer:['Si hay dificultad para respirar, desmayo o no se le puede despertar: 112 ya.','Deja de tomarla y no conduzcas.','Si se ha mezclado con sedantes o alcohol y hay mucha somnolencia, llama al 91 562 04 20.'],frenar:'Suspender; el efecto desaparece en pocas horas.'},
fuente:'Posología según la monografía de la EMA (HMPC) sobre hoja de melisa: 1,5–4,5 g en 150 ml, 1–3 veces al día, desde 12 años; no recomendada en embarazo y lactancia; sin casos de sobredosis descritos.'};

window.REM['calendula']={
resumen:'Piel: rojeces, irritaciones, rozaduras, pequeñas heridas y quemaduras leves. Boca y garganta irritadas, en enjuagues.',
dosis:{adulto:'Solo uso externo: infusión de 1–2 g de flor (1–2 cucharaditas) en 150 ml para compresas o enjuagues, 2–4 veces al día.',max:'No se toma: la EMA solo la recoge para uso en piel y boca.',ninos:'En compresas y pomadas, a partir de 6 años: prueba antes en un trocito de piel. Enjuagues y gárgaras, a partir de 12 años.',duracion:'Si no mejora en 1 semana o empeora, consulta.',inter:'No la uses si tienes alergia a las compuestas (margarita, manzanilla, árnica). Nunca sobre heridas profundas, infectadas o quemaduras grandes.'},
recetas:[
{t:'Compresas de caléndula',para:'Rojeces, rozaduras y quemadura solar leve',ing:['1–2 cucharaditas de flor seca','150 ml de agua','Gasas limpias'],pasos:['Vierte el agua recién hervida sobre las flores y tapa 10 minutos.','Cuela y deja templar.','Empapa una gasa y déjala 10–15 minutos sobre la zona, 2–4 veces al día.'],consejo:'Usa una gasa nueva cada vez. No en los ojos.',conserva:'Hasta 24 h en la nevera, tapada.'},
{t:'Aceite de caléndula',para:'Piel seca, irritada o agrietada',ing:['30 g de flores secas','300 ml de aceite de oliva','Frasco de vidrio limpio y seco'],pasos:['Mete las flores en el frasco y cúbrelas del todo con el aceite.','Ciérralo y déjalo 3–4 semanas en un sitio templado, agitando cada día.','Filtra con una tela, exprime y guárdalo en botella oscura con etiqueta «uso externo» y fecha.'],consejo:'Siempre con flores bien secas: con flor fresca puede enmohecer. Si huele a rancio o aparece moho, tíralo.',conserva:'12 meses en sitio fresco y oscuro.'},
{t:'Pomada de caléndula',para:'Rozaduras, labios y manos agrietadas',ing:['100 ml de aceite de caléndula','10–12 g de cera de abeja','Tarritos limpios'],pasos:['Calienta el aceite y la cera al baño maría hasta que la cera se funda.','Remueve bien y retira del fuego.','Vierte en los tarritos, deja enfriar destapado y luego cierra y etiqueta.'],consejo:'Con más cera queda más dura (para labios); con menos, más untuosa. Aplica con las manos limpias o una espátula.',conserva:'12 meses lejos del calor.'},
{t:'Enjuague para encías y garganta',para:'Encías irritadas, pequeñas llagas',ing:['1–2 cucharaditas de flor seca','150 ml de agua'],pasos:['Prepara la infusión tapada 10 minutos y cuela.','Deja templar.','Enjuaga o haz gárgaras 30 segundos y escupe, 3–4 veces al día.'],consejo:'Si una llaga no cura en 2 semanas, que la vea el médico o el dentista.',conserva:'Del día.'}
],
sobre:{hay:'Al usarse en la piel no tiene sobredosis. El riesgo es la alergia de contacto, sobre todo en alérgicos a las compuestas. Si alguien traga un poco de aceite o pomada por error, no suele ser grave.',sintomas:'Picor, enrojecimiento, ronchas o eccema donde se aplicó; muy raramente reacción en todo el cuerpo.',consecuencias:'La reacción local cede al retirarla; una reacción generalizada es una urgencia.',hacer:['Si hay hinchazón de cara o garganta o dificultad para respirar: 112 ya.','Lava la zona con agua y jabón y no vuelvas a usarla.','Si un niño se ha tragado una cantidad grande, llama al 91 562 04 20.'],frenar:'Retirar el producto; la alergia leve puede necesitar una crema que indique el farmacéutico.'},
fuente:'Según la monografía de la EMA (HMPC) sobre flor de caléndula: uso externo, 1–2 g en 150 ml para compresas, 2–4 veces al día; contraindicada en alergia a las compuestas; consultar si dura más de 1 semana.'};

/* ===== Pack 3 ===== */
window.PACKS.push({n:3,fecha:'2026-12-10 23:30',titulo:'Las del camino: tos, garganta y depurar',ids:['malva','plantatge','ortiga'],nota:'Tres plantas que crecen en cualquier margen: dos suavizantes para la tos y la garganta, y la ortiga, diurética y verdura de primavera.'});

window.REM['malva']={
resumen:'Garganta y boca irritadas con tos seca; molestias digestivas leves. En la piel, para calmar irritaciones.',
dosis:{adulto:'Infusión de flor u hoja: 1–2 g (1–2 cucharaditas) en 250 ml, 2–3 veces al día.',max:'Unos 5 g al día.',ninos:'La EMA no ha establecido su uso en menores de 12 años: consulta al pediatra.',duracion:'Garganta y tos: si dura más de 1 semana, consulta. Molestias digestivas: más de 2 semanas, consulta. Si aparece fiebre, ahogo o flemas con pus, al médico.',inter:'Embarazo y lactancia: no recomendada por falta de datos. Sus mucílagos pueden frenar la absorción de medicamentos: tómala al menos 1 hora separada de ellos.'},
recetas:[
{t:'Infusión de flor para la garganta',para:'Tos seca e irritación de garganta',ing:['1–2 cucharaditas de flor seca','250 ml de agua'],pasos:['Vierte el agua recién hervida sobre las flores.','Tapa y deja reposar 10 minutos.','Cuela y tómala templada a sorbos, 2–3 veces al día.'],consejo:'Sale azul y se vuelve rosa con unas gotas de limón: es normal. Se puede endulzar con miel (nunca a menores de 1 año).',conserva:'Recién hecha.'},
{t:'Macerado en frío de hoja',para:'Molestias digestivas leves y estómago irritado',ing:['2 cucharaditas de hoja seca','250 ml de agua fría'],pasos:['Pon la hoja en el agua fría y déjala 2–3 horas.','Cuela apretando un poco: el líquido queda algo espeso.','Entíbialo si quieres y tómalo en 2 veces.'],consejo:'En frío se extraen más mucílagos, que son lo que suaviza.',conserva:'24 h en la nevera.'},
{t:'Gargarismos de malva',para:'Garganta y encías irritadas',ing:['2 cucharaditas de flor u hoja seca','200 ml de agua'],pasos:['Prepara la infusión tapada 10 minutos y cuela.','Déjala templar.','Haz gárgaras o enjuagues varias veces al día y escupe.'],consejo:'Combina bien con farigola para la garganta (en adultos).',conserva:'Del día.'},
{t:'Cataplasma de hojas',para:'Piel irritada o enrojecida',ing:['Un puñado de hojas frescas limpias','Agua','Una gasa'],pasos:['Escalda las hojas 1 minuto en agua hirviendo.','Escúrrelas, aplástalas con un tenedor y deja que se templen.','Ponlas sobre la piel envueltas en una gasa 15 minutos.'],consejo:'Comprueba la temperatura en la muñeca antes. No sobre heridas abiertas ni infectadas.',conserva:'En el momento.'}
],
sobre:{hay:'No se han descrito casos de sobredosis. En gran cantidad, los mucílagos pueden dar molestias digestivas.',sintomas:'Hinchazón, gases o heces blandas. Si se ha comido mucha hoja fresca de sitios abonados o contaminados, puede llevar nitratos.',consecuencias:'Leves y pasajeras al dejarla.',hacer:['Deja de tomarla.','Si hay hinchazón de cara o dificultad para respirar: 112.','Bebe agua y vigila; cede en horas.','Si alguien ha comido una gran cantidad de hoja recogida en cunetas o solares sucios y se encuentra mal, llama al 91 562 04 20.'],frenar:'Suspender; no necesita tratamiento.'},
fuente:'Posología según la monografía de la EMA (HMPC) sobre flor de malva: 1–2 g en 250 ml, 2–3 veces al día (unos 5 g al día); no establecida en menores de 12 años; no recomendada en embarazo y lactancia; sin sobredosis descritas.'};

window.REM['plantatge']={
resumen:'Tos e irritación de garganta y boca; picaduras y pequeñas heridas (uso externo).',
dosis:{adulto:'Infusión: 2 g de hoja seca (unas 2 cucharaditas rasas) en 150 ml, 2–3 veces al día.',max:'4–6 g de hoja seca al día.',ninos:'La EMA no recomienda la infusión por boca en menores de 12 años; para niños hay preparados de farmacia con dosis propias: pregunta al pediatra.',duracion:'Si la tos dura más de 1 semana, o hay fiebre, ahogo o flemas con pus, al médico.',inter:'Embarazo y lactancia: no recomendado por falta de datos. Sus mucílagos pueden frenar la absorción de medicamentos: sepáralo 1 hora.'},
recetas:[
{t:'Infusión para la tos',para:'Tos seca o irritativa',ing:['2 cucharaditas rasas de hoja seca','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre la hoja.','Tapa y deja reposar 10 minutos.','Cuela y tómala templada, 2–3 veces al día.'],consejo:'Combina bien con malva o farigola. Si al recolectar dudas de la planta, no la uses: lee las confusiones de la ficha.',conserva:'Recién hecha.'},
{t:'Jarabe de plantatge',para:'Tos de catarro',ing:['10 g de hoja seca (o 30 g fresca picada)','250 ml de agua','250 g de miel'],pasos:['Prepara una infusión concentrada tapada 15 minutos y cuela exprimiendo.','Cuando esté tibia (menos de 40 °C), mezcla con la miel.','Guarda en frasco limpio en la nevera. Adultos: 1 cucharada sopera 3 veces al día.'],consejo:'Nunca a menores de 1 año (la miel puede causar botulismo infantil). En niños, solo con consejo del pediatra.',conserva:'2 semanas en la nevera. Si fermenta, tíralo.'},
{t:'Hoja machacada para picaduras',para:'Picaduras de mosquito, ortiga o abeja (ya sin aguijón)',ing:['2–3 hojas frescas y limpias'],pasos:['Lava las hojas.','Aplástalas con un mortero o entre los dedos hasta que suelten jugo.','Ponlas sobre la picadura 10–15 minutos.'],consejo:'Mejor aplastar que masticar, por higiene. Si hay hinchazón de cara o dificultad para respirar tras una picadura, es una urgencia: 112.',conserva:'En el momento.'},
{t:'Gargarismos de plantatge',para:'Garganta y boca irritadas',ing:['2–3 cucharaditas de hoja seca','150 ml de agua'],pasos:['Prepara la infusión tapada 10 minutos y cuela.','Deja templar.','Haz gárgaras 3–4 veces al día y escupe.'],consejo:'Si la garganta duele mucho, con fiebre alta o placas, que la vea el médico.',conserva:'Del día.'}
],
sobre:{hay:'No se conocen intoxicaciones por la hoja de llantén. El peligro real es recoger por error otra planta de roseta, como la dedalera o el cólquico.',sintomas:'Exceso: hinchazón o gases. Si en realidad era dedalera: náuseas, vómitos, visión amarillenta, pulso lento o irregular. Si era cólquico: vómitos y diarrea intensos horas después.',consecuencias:'El llantén en sí no da problemas. Una confusión con dedalera o cólquico es grave y puede ser mortal.',hacer:['Si hay pulso muy lento o irregular, desmayo o vómitos intensos tras tomar una planta de roseta: 112 ya.','Deja de tomarla y guarda un trozo de la planta.','Llama al 91 562 04 20 aunque no haya síntomas si dudas de qué planta era. No provoques el vómito.'],frenar:'El exceso de llantén no necesita tratamiento. Las intoxicaciones por confusión se tratan en el hospital.'},
fuente:'Posología según la monografía de la EMA (HMPC) sobre hoja de llantén menor (revisión de 2025): 2 g en 150 ml, 2–3 veces al día (4–6 g al día) en adolescentes y adultos.'};

window.REM['ortiga']={
resumen:'Aumentar la orina en molestias urinarias leves; verdura silvestre nutritiva; abono para el huerto.',
dosis:{adulto:'Infusión: 2–4 g de hoja seca (2–3 cucharaditas) en 150 ml, 3–4 veces al día, bebiendo además mucha agua.',max:'8–12 g de hoja seca al día.',ninos:'No recomendada como remedio en menores de 12 años. Como verdura cocinada, sin problema.',duracion:'Si las molestias urinarias duran más de 1 semana, o hay fiebre, dolor, escozor fuerte o sangre en la orina, al médico.',inter:'No la tomes como diurético si te han indicado beber poco por problemas de corazón o riñón, ni en embarazo o lactancia. Con diuréticos o medicación de la tensión, consulta. Comida en cantidad aporta vitamina K (anticoagulantes).'},
recetas:[
{t:'Infusión de ortiga',para:'Retención leve de líquidos y molestias urinarias leves',ing:['2–3 cucharaditas de hoja seca','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre la hoja.','Tapa y deja reposar 10 minutos.','Cuela y tómala 3–4 veces al día, y bebe además unos 2 litros de agua.'],consejo:'La hoja seca ya no pica. Sin agua abundante no tiene sentido como diurético.',conserva:'Recién hecha.'},
{t:'Ortigas como verdura',para:'Tortillas, cremas y rellenos',ing:['Un bol de puntas tiernas (4–6 hojas de arriba)','Guantes','Agua y sal'],pasos:['Con guantes, corta solo las puntas tiernas, antes de que florezca.','Escáldalas 1–2 minutos en agua hirviendo con sal: pierden el picor.','Escúrrelas, pícalas y úsalas como espinacas.'],consejo:'Las hojas viejas o de plantas con flor son duras y menos agradables. No las recojas junto a campos tratados ni donde pasan perros.',conserva:'Escaldadas, 2 días en la nevera o 3 meses congeladas.'},
{t:'Ortiga seca para infusiones',para:'Reserva de todo el año',ing:['Puntas de ortiga antes de florecer','Guantes'],pasos:['Córtalas con guantes en un día seco.','Cuélgalas en manojos o extiéndelas en capa fina a la sombra y con aire.','Cuando crujan (1–2 semanas), desmenuza las hojas sin los tallos y guárdalas en tarro.'],consejo:'Una vez secas no pican, pero manipúlalas con guantes hasta entonces.',conserva:'12 meses en tarro cerrado y a oscuras.'},
{t:'Purín de ortiga para el huerto',para:'Abono líquido (NO se toma)',ing:['1 kg de ortigas frescas','10 litros de agua de lluvia','Cubo de plástico con tapa (no metálico)'],pasos:['Trocea las ortigas y cúbrelas con el agua.','Tapa sin cerrar del todo y remueve cada día durante 1–2 semanas, hasta que deje de hacer espuma.','Cuela y diluye 1 parte de purín en 10 de agua para regar al pie de las plantas.'],consejo:'Huele muy mal: déjalo lejos de la casa. Etiqueta el recipiente como «NO COMESTIBLE» y mantenlo fuera del alcance de niños y animales.',conserva:'Varios meses en un bidón cerrado y a la sombra.'}
],
sobre:{hay:'Como planta, la ortiga no es tóxica. Lo más habitual son las picaduras al tocarla y, si se toma mucho como diurético, molestias o mareo.',sintomas:'Al tocarla: ardor, picor y ronchas que duran unas horas. Si se toma en exceso: molestias de estómago, mucha orina y, en personas con tensión baja o diuréticos, mareo.',consecuencias:'Las picaduras pasan solas. El exceso de diurético puede deshidratar, sobre todo a personas mayores.',hacer:['Si tras tocarla o tomarla hay hinchazón de cara o dificultad para respirar: 112 ya.','Si el malestar es intenso, llama al 91 562 04 20 (Información Toxicológica, 24 h).','Picadura: no frotes; quita los pelos con cinta adhesiva, lava con agua fría y jabón y aplica frío.','Exceso como diurético: déjala, bebe agua y, si hay mareo intenso o confusión, consulta.'],frenar:'Suspender y rehidratarse; las picaduras ceden en horas.'},
fuente:'Posología según la monografía de la EMA (HMPC) sobre hoja de ortiga: 2–4 g por taza, 3–6 veces al día (8–12 g al día) en adolescentes y adultos; no usar cuando se debe reducir la ingesta de líquidos.'};

/* ===== Pack 4 ===== */
window.PACKS.push({n:4,fecha:'2026-12-11 00:00',titulo:'Boca, sueño y resfriados',ids:['salvia','espigol','sauc'],nota:'La salvia para la boca y la digestión, el espliego para dormir y relajarse, y la flor de saúco para los primeros síntomas del resfriado.'});

window.REM['salvia']={
resumen:'Digestiones pesadas con ardor o hinchazón; inflamación de boca y garganta (gárgaras); exceso de sudor; pequeñas irritaciones de piel.',
dosis:{adulto:'Digestión: 1–2 g de hoja seca (1–2 cucharaditas) en 150 ml, 3 veces al día. Gárgaras: 2,5 g en 100 ml, 3 veces al día.',max:'6 g de hoja seca al día (3 tazas de 2 g). No más de 2 semanas seguidas (boca y garganta: 1 semana).',ninos:'Solo adultos: la EMA no ha establecido su uso en menores de 18 años.',duracion:'Digestión y piel: consulta si dura más de 2 semanas. Boca y garganta: más de 1 semana. Sudor: con salvia casera, 1 taza al día y no más de 2 semanas seguidas; para tratamientos largos, pide un preparado de farmacia con la tuyona controlada.',inter:'No en embarazo, lactancia (reduce la leche) ni epilepsia. Contiene tuyona (salvia común) o alcanfor (salvia silvestre), tóxicos para el sistema nervioso en exceso: respeta las cantidades.'},
recetas:[
{t:'Infusión digestiva de salvia',para:'Ardor, pesadez e hinchazón',ing:['1 cucharadita de hoja seca (1–2 g)','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre la hoja.','Tapa y deja reposar 5–10 minutos.','Cuela y tómala después de comer, hasta 3 al día.'],consejo:'Es amarga: puedes añadir una rodaja de limón. No la tomes más de 2 semanas seguidas.',conserva:'Recién hecha.'},
{t:'Gárgaras para boca y garganta',para:'Encías inflamadas, aftas, dolor de garganta',ing:['1 cucharada rasa de hoja seca (unos 2,5 g)','100 ml de agua'],pasos:['Vierte el agua recién hervida sobre la hoja, tapa y deja 10 minutos.','Cuela y deja templar.','Haz gárgaras o enjuagues 30 segundos, 3 veces al día, y escupe.'],consejo:'No hace falta tragarla. Si hay fiebre alta, placas o no mejora en 1 semana, al médico.',conserva:'Del día.'},
{t:'Infusión para el exceso de sudor',para:'Sudoración excesiva (por ejemplo, sofocos)',ing:['1 cucharadita colmada de hoja seca (unos 2 g)','150 ml de agua'],pasos:['Prepara la infusión tapada 10 minutos.','Cuela y déjala enfriar: se toma tibia o fría.','Una taza al día, no más de 2 semanas seguidas.'],consejo:'Si el sudor nocturno es nuevo y va con fiebre o pérdida de peso, consúltalo antes: puede tener otras causas.',conserva:'24 h en la nevera.'},
{t:'Compresas de salvia',para:'Pequeñas irritaciones de la piel',ing:['2 cucharaditas de hoja seca','150 ml de agua','Gasas limpias'],pasos:['Prepara la infusión tapada 10 minutos y cuela.','Deja enfriar.','Aplica con una gasa 10 minutos, 2–3 veces al día.'],consejo:'No sobre heridas abiertas ni en los ojos.',conserva:'24 h en la nevera.'}
],
sobre:{hay:'Con la hoja en infusión no se han descrito sobredosis. Sí con el aceite esencial: el equivalente a más de 15 g de hoja ha causado convulsiones.',sintomas:'Calor, pulso rápido, mareo y, en casos graves, convulsiones parecidas a las epilépticas.',consecuencias:'Puede ser grave, sobre todo en niños y personas con epilepsia.',hacer:['Si hay convulsiones, desmayo o pulso muy rápido: 112 ya. Si convulsiona, aparta objetos y ponla de lado cuando pare; no le metas nada en la boca.','Deja de tomarla.','Si alguien ha tomado aceite esencial o mucha cantidad de planta, llama al 91 562 04 20. No provoques el vómito.'],frenar:'Suspender; las convulsiones se tratan en urgencias.'},
fuente:'Según la monografía de la EMA (HMPC) sobre hoja de salvia común (revisión 1): 1–2 g en 150 ml 3 veces al día; gárgaras de 2,5 g en 100 ml; solo adultos; no recomendada en embarazo y lactancia. La salvia silvestre catalana (S. lavandulifolia) no tiene monografía propia: aplicamos las mismas cantidades con prudencia.'};

window.REM['espigol']={
resumen:'Estrés leve, cansancio mental y dificultad para dormir. En uso externo, picaduras y ambientador.',
dosis:{adulto:'Infusión: 1–2 g de flor seca (1–2 cucharaditas rasas) en 150 ml, 3 veces al día; para dormir, la última antes de acostarte.',max:'6 g de flor seca al día (3 tazas de 2 g).',ninos:'No recomendada en menores de 12 años.',duracion:'Si el insomnio o el estrés siguen o empeoran, consulta al médico.',inter:'Embarazo y lactancia: no recomendada. Puede sumar efecto a sedantes y alcohol. Para infusiones, mejor la lavanda de montaña (L. angustifolia); el barballó (L. latifolia) tiene más alcanfor.'},
recetas:[
{t:'Infusión para dormir',para:'Nervios y dificultad para dormir',ing:['1 cucharadita rasa de flor seca','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre las flores.','Tapa y deja reposar 5–10 minutos.','Cuela y tómala 30 minutos antes de acostarte.'],consejo:'Mucha cantidad la vuelve jabonosa y amarga. Combina bien con tarongina o til·la.',conserva:'Recién hecha.'},
{t:'Saquitos de espliego',para:'Almohada, armarios y antipolillas',ing:['Flores secas de espliego','Saquitos de tela fina'],pasos:['Desgrana las espigas secas frotándolas sobre un papel.','Llena los saquitos a dos tercios y ciérralos.','Ponlos en armarios o cerca de la almohada; apriétalos un poco para renovar el olor.'],consejo:'Fuera del alcance de niños pequeños y mascotas, que podrían comérselos.',conserva:'Unos 6 meses de olor; luego cambia las flores.'},
{t:'Alcohol de espliego',para:'Picaduras y fricciones (uso externo)',ing:['50 g de flor seca','500 ml de alcohol de 70°','Frasco de vidrio'],pasos:['Cubre las flores con el alcohol y cierra.','Déjalo 3 semanas a oscuras, agitando cada día.','Filtra, embotella y etiqueta «uso externo». Aplica unas gotas sobre la picadura.'],consejo:'No sobre heridas, mucosas ni en niños pequeños. Inflamable.',conserva:'1–2 años bien cerrado.'},
{t:'Baño de pies relajante',para:'Final de un día cansado',ing:['2 cucharadas de flor seca','1 litro de agua','Palangana con agua a 35–38 °C'],pasos:['Prepara una infusión con el litro de agua, tapada 10 minutos, y cuela.','Añádela a la palangana.','Pies dentro 10–15 minutos; sécalos bien.'],consejo:'Prueba la temperatura con el codo. No con heridas abiertas en los pies.',conserva:'En el momento.'}
],
sobre:{hay:'Con la flor en infusión no se han descrito sobredosis. El aceite esencial sí es tóxico si se traga, sobre todo en niños.',sintomas:'Infusión en exceso: náuseas, dolor de cabeza o mucho sueño. Aceite esencial tragado: vómitos, somnolencia intensa, confusión y, en niños, dificultad para respirar.',consecuencias:'El exceso de infusión pasa en horas. El aceite tragado por un niño es una urgencia.',hacer:['Si hay dificultad para respirar, convulsiones o no se le puede despertar: 112 ya.','Deja de tomarla y no conduzcas si tienes sueño.','Si se ha tragado aceite esencial o un saquito, llama al 91 562 04 20. No provoques el vómito.'],frenar:'Suspender y vigilar; el efecto sedante desaparece en pocas horas.'},
fuente:'Posología según la monografía de la EMA (HMPC) sobre flor de lavanda (L. angustifolia): 1–2 g en 150 ml, 3 veces al día, desde 12 años; no recomendada en embarazo y lactancia; sin sobredosis descritas.'};

window.REM['sauc']={
resumen:'Primeros síntomas del resfriado (flor). Las bayas maduras y cocidas, en mermeladas y jarabes.',
dosis:{adulto:'Infusión de flor: 2–5 g de flor seca (1–2 cucharadas) en 150 ml, 3 veces al día, bien caliente.',max:'15 g de flor seca al día (3 tazas de 5 g).',ninos:'La flor, solo a partir de 12 años.',duracion:'Si el resfriado empeora o dura más de 1 semana, o hay fiebre alta o ahogo, al médico.',inter:'Embarazo y lactancia: no recomendada como remedio por falta de datos. Las bayas, nunca crudas ni verdes.'},
recetas:[
{t:'Infusión de flor para el resfriado',para:'Primeros síntomas: escalofríos, malestar, nariz',ing:['1–2 cucharadas de flor seca','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre la flor.','Tapa y deja reposar 10 minutos.','Cuela y tómala bien caliente, hasta 3 al día; la última, metido en la cama y abrigado.'],consejo:'Combina bien con til·la o farigola (adultos). Hace sudar: bebe agua.',conserva:'Recién hecha.'},
{t:'Refresco de flor de saúco',para:'Bebida tradicional de primavera',ing:['15 ramilletes de flor recién abierta','1,5 litros de agua','1 kg de azúcar','2 limones en rodajas'],pasos:['Sacude los ramilletes (no los laves) y corta las florecillas: quita todos los rabillos verdes.','Disuelve el azúcar en el agua caliente, deja enfriar y añade flores y limón.','Tapa con un paño, deja 24–48 h en sitio fresco removiendo, cuela con tela y embotella en botellas escaldadas. Se toma diluido en agua.'],consejo:'Los rabillos y partes verdes son tóxicos: quítalos todos. Asegúrate de que es saúco (hoja de 5–7 folíolos, arbusto) y no èvol.',conserva:'2–3 semanas en la nevera; congelado, meses.'},
{t:'Mermelada de bayas de saúco',para:'Despensa de otoño',ing:['1 kg de bayas negras y maduras, sin rabillos','500 g de azúcar','Zumo de 1 limón'],pasos:['Desgrana las bayas con un tenedor y tira las verdes, rojas y todos los rabillos.','Cuécelas con el azúcar y el limón a fuego medio al menos 20 minutos, removiendo.','Pásalas por un pasapurés para quitar semillas, envasa en caliente en tarros escaldados y tápalos boca abajo.'],consejo:'Cocer bien es imprescindible: las bayas crudas dan vómitos. Las semillas también es mejor retirarlas.',conserva:'1 año cerrada; abierta, 3 semanas en la nevera.'},
{t:'Buñuelos de flor de saúco',para:'Receta de temporada',ing:['8 ramilletes de flor','100 g de harina','150 ml de leche o agua con gas','1 huevo','Aceite para freír'],pasos:['Prepara una masa con harina, huevo y leche.','Coge cada ramillete por el tallo, mójalo en la masa y fríelo hasta que se dore.','Corta el tallo grueso antes de comer y espolvorea azúcar.'],consejo:'No te comas el tallo ni los rabillos.',conserva:'Recién hechos.'}
],
sobre:{hay:'Con la flor en infusión no se han descrito sobredosis. La intoxicación viene de comer bayas crudas o verdes, hojas, tallos o corteza, o de confundirlo con el èvol.',sintomas:'Náuseas, vómitos, diarrea, dolor de barriga y mareo, a veces horas después.',consecuencias:'Suele ser leve y pasa en un día, pero en niños o con mucha cantidad puede deshidratar.',hacer:['Si hay mucha somnolencia, dificultad para respirar o vómitos que no paran: 112.','Deja de comer o tomar el preparado y guarda una muestra.','Llama al 91 562 04 20 e indica qué parte y cuánto. No provoques el vómito.','Bebe agua a sorbos para no deshidratarte.'],frenar:'Retirar el alimento; la mayoría de casos se resuelven con hidratación.'},
fuente:'Posología según la monografía de la EMA (HMPC) sobre flor de saúco: 2–5 g por taza, 3 veces al día, en mayores de 12 años; consultar si dura más de 1 semana.'};

/* ===== Pack 5 ===== */
window.PACKS.push({n:5,fecha:'2026-12-11 00:30',titulo:'Gases, hígado y nervios',ids:['fonoll','dent-lleo','tiller'],nota:'El hinojo para los gases (con la regla de oro del olor a anís), el diente de león para la digestión y la orina, y la tila de siempre.'});

window.REM['fonoll']={
resumen:'Gases, hinchazón y pequeños espasmos digestivos; tos de catarro (como coadyuvante).',
dosis:{adulto:'Infusión: 1,5 g de semillas (1 cucharadita rasa), machacadas justo antes, en 250 ml, 3 veces al día.',max:'4,5 g de semillas al día. No más de 2 semanas seguidas.',ninos:'En niños de 4 a 12 años, solo un preparado de farmacia para niños (con el estragol controlado), siguiendo el prospecto y menos de 1 semana. La semilla silvestre recogida, no. Nunca en menores de 4 años.',duracion:'Adultos: máximo 2 semanas. Niños: menos de 1 semana. Si no mejora, consulta.',inter:'No en embarazo ni lactancia (su anetol pasa a la leche). No si tienes alergia a las umbelíferas (anís, apio, eneldo, cilantro, alcaravea) o al polen de artemisa. Nunca el aceite esencial.'},
recetas:[
{t:'Infusión de semillas para los gases',para:'Gases, hinchazón, digestión pesada',ing:['1 cucharadita rasa de semillas secas (1,5 g)','250 ml de agua'],pasos:['Machaca un poco las semillas en un mortero justo antes: así sueltan el aroma.','Vierte el agua recién hervida, tapa y deja 10–15 minutos.','Cuela y tómala después de comer, hasta 3 al día.'],consejo:'Usa solo semillas de plantas que hayas identificado sin duda por el olor a anís. Las de herbolario son una alternativa segura.',conserva:'Recién hecha.'},
{t:'Semillas para todo el año',para:'Tener reserva segura',ing:['Umbelas con las semillas ya formadas y empezando a secar'],pasos:['Huele cada planta antes de cortar: tiene que oler claramente a anís.','Corta las umbelas y mételas boca abajo en una bolsa de papel; cuélgala a la sombra 1–2 semanas.','Sacude la bolsa, limpia las semillas de restos y guárdalas enteras en un tarro.'],consejo:'No mezcles umbelas de plantas distintas en la misma bolsa. Etiqueta con fecha y lugar.',conserva:'1–2 años enteras, en tarro cerrado y a oscuras.'},
{t:'Aceitunas aliñadas con fonoll',para:'Despensa tradicional',ing:['1 kg de aceitunas ya endulzadas (sin amargor)','Unas ramas de fonoll','Farigola, 3 dientes de ajo, piel de naranja','Salmuera: 1 litro de agua con 80 g de sal'],pasos:['Pon las aceitunas en un tarro grande con el fonoll, la farigola, el ajo y la piel de naranja.','Cúbrelas con la salmuera fría.','Ciérralo y espera 1–2 semanas antes de comerlas.'],consejo:'Las aceitunas deben ir siempre cubiertas por la salmuera. Si aparece moho o mal olor, tíralas.',conserva:'Unos meses en sitio fresco; una vez abiertas, en la nevera.'},
{t:'Infusión infantil (4–12 años)',para:'Solo con hinojo de farmacia para uso infantil, nunca con semilla silvestre',ing:['1 g de semillas (media cucharadita rasa)','100 ml de agua'],pasos:['Machaca las semillas y vierte el agua recién hervida.','Tapa 10–15 minutos y cuela.','Dala templada, hasta 3 veces al día, menos de una semana.'],consejo:'Nunca a menores de 4 años. Si hay dolor fuerte, fiebre, vómitos o el niño no mejora, al pediatra.',conserva:'Recién hecha.'}
],
sobre:{hay:'Con las semillas en infusión no se han descrito sobredosis. El aceite esencial sí es peligroso. Y el gran riesgo es confundirlo con la cicuta o la cañaheja.',sintomas:'Aceite esencial: náuseas, vómitos, convulsiones. Cicuta: hormigueo en la boca, babeo, vómitos, temblores y debilidad que sube por las piernas hasta paralizar la respiración. Cañaheja: hemorragias.',consecuencias:'La intoxicación por cicuta es mortal si no se trata a tiempo.',hacer:['Si tras comer una umbelífera hay hormigueo en la boca, debilidad, temblores o dificultad para respirar: 112 ya. Di que sospechas cicuta.','No provoques el vómito. Guarda un trozo de la planta.','Si solo hay dudas sobre qué planta era, llama al 91 562 04 20 aunque no haya síntomas.'],frenar:'La intoxicación por cicuta no tiene antídoto: en el hospital se sostiene la respiración hasta que pasa. Por eso hay que llamar enseguida.'},
fuente:'Posología según la monografía de la EMA (HMPC) sobre fruto de hinojo dulce (revisión 1, 2024): adultos 1,5 g en 250 ml, 3 veces al día, máximo 2 semanas; niños de 4 a 12 años 1 g en 100 ml, 3 veces al día, menos de 1 semana; no en embarazo y lactancia.'};

window.REM['dent-lleo']={
resumen:'Digestiones pesadas y poco apetito; aumentar la orina en molestias urinarias leves. Las hojas tiernas, verdura de primavera.',
dosis:{adulto:'Decocción de raíz: 1–5 g (1 cucharadita a 1 cucharada) en 150 ml, 2–3 veces al día.',max:'15 g de raíz seca al día (3 tazas de 5 g).',ninos:'No recomendada como remedio en menores de 12 años. Las hojas en ensalada, como alimento, sin problema.',duracion:'Si las molestias duran más de 2 semanas, consulta. En molestias urinarias, al médico si hay fiebre, escozor fuerte, espasmos o sangre.',inter:'No con cálculos u obstrucción biliar, enfermedad del hígado o vesícula, ni si te han indicado beber poco. No en embarazo ni lactancia. Contraindicada con alergia a las compuestas. Con diuréticos o litio, consulta.'},
recetas:[
{t:'Decocción de raíz',para:'Digestión pesada y poco apetito',ing:['1 cucharadita de raíz seca troceada (2–3 g)','150 ml de agua'],pasos:['Pon la raíz en el agua fría y lleva a ebullición.','Hierve 5 minutos a fuego bajo y deja reposar 10 tapado.','Cuela y tómala antes de comer, 2–3 veces al día.'],consejo:'Es amarga: ese amargor es el que abre el apetito. Bebe además agua suficiente.',conserva:'24 h en la nevera.'},
{t:'Ensalada de hojas tiernas',para:'Verdura de finales de invierno y primavera',ing:['Un puñado de hojas jóvenes, antes de que florezca','Aceite, vinagre y sal','Huevo duro o nueces (opcional)'],pasos:['Recoge las hojas del centro de la roseta, las más pequeñas y tiernas.','Lávalas bien y córtalas finas.','Alíñalas y deja reposar 5 minutos para que se suavice el amargor.'],consejo:'Lejos de céspedes tratados, cunetas y zonas de perros. Si amargan mucho, tapa la planta unos días antes con una maceta del revés.',conserva:'Recién hecha.'},
{t:'Café de raíz tostada',para:'Bebida caliente sin cafeína',ing:['Raíces de otoño, limpias y troceadas pequeñas'],pasos:['Sécalas al aire unos días.','Tuéstalas en una sartén sin aceite o al horno a 180 °C, removiendo, hasta que estén marrón oscuro y huelan a café (unos 20 minutos).','Muélelas y prepáralas como café: 1 cucharadita por taza.'],consejo:'Tiene las mismas precauciones que la raíz: no con problemas de vesícula ni hígado.',conserva:'Tostada y molida, 3 meses en tarro cerrado.'},
{t:'Raíz seca para todo el año',para:'Reserva para decocciones',ing:['Raíces de otoño'],pasos:['Cava con una azada para sacar la raíz entera.','Lávala con un cepillo y córtala en rodajas de 1 cm.','Sécala extendida a la sombra con aire, o en el horno a la mínima temperatura con la puerta entreabierta, hasta que se parta seca.'],consejo:'Recoge solo donde haya muchas plantas y en terrenos limpios.',conserva:'12–24 meses en tarro cerrado.'}
],
sobre:{hay:'No se han descrito casos de sobredosis. Puede dar molestias digestivas o reacciones alérgicas.',sintomas:'Ardor de estómago, diarrea o mucha orina. En alérgicos a las compuestas: picor, ronchas o hinchazón. Con problemas de vesícula: dolor en la parte alta derecha del abdomen.',consecuencias:'Leves al dejarla, salvo un cólico biliar o una alergia fuerte.',hacer:['Si hay hinchazón de cara o garganta, ahogo, o dolor abdominal fuerte con fiebre: 112.','Si el malestar es intenso, llama al 91 562 04 20 (Información Toxicológica, 24 h).','Deja de tomarla.','Molestias leves: bebe agua y vigila. Si persisten, consulta.'],frenar:'Suspender; un cólico biliar se trata en urgencias.'},
fuente:'Posología según la monografía de la EMA (HMPC) sobre raíz de diente de león (2021): 1–5 g en 150 ml, 2–3 veces al día; no en menores de 12 años, embarazo y lactancia; no recomendada en enfermedades biliares o del hígado ni cuando se debe beber poco.'};

window.REM['tiller']={
resumen:'Primeros síntomas del resfriado; nervios leves y dificultad para dormir.',
dosis:{adulto:'Infusión: 1,5 g de flor seca (1 cucharada) en 150 ml, 2–4 veces al día.',max:'6 g de flor seca al día (4 tazas de 1,5 g).',ninos:'Resfriado, de 4 a 12 años: 1 g en 150 ml, 2–4 veces al día. Para nervios y sueño, no en menores de 12 años. Nunca en menores de 4 años.',duracion:'Resfriado: si empeora o dura más de 1 semana, o hay fiebre alta, al médico. Nervios: si siguen 2 semanas, consulta.',inter:'Puede sumar efecto a sedantes y somníferos. Embarazo y lactancia: no recomendada como remedio por falta de datos.'},
recetas:[
{t:'Tila para dormir',para:'Nervios e inquietud por la noche',ing:['1 cucharada de flor seca con su bráctea','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre la flor.','Tapa y deja 10 minutos.','Cuela y tómala media hora antes de acostarte.'],consejo:'Combina bien con tarongina o espígol. Si te da sueño, no conduzcas.',conserva:'Recién hecha.'},
{t:'Tila caliente para el resfriado',para:'Escalofríos y malestar del inicio del resfriado',ing:['1 cucharada de flor seca','1 cucharada de flor de saúco seca (opcional, adultos)','200 ml de agua','Miel (opcional)'],pasos:['Vierte el agua recién hervida sobre las flores.','Tapa 10 minutos y cuela.','Tómala muy caliente, abrigado, hasta 3 al día.'],consejo:'Hace sudar: bebe agua. La miel nunca a menores de 1 año.',conserva:'Recién hecha.'},
{t:'Tila para niños (4–12 años)',para:'Resfriado en niños (para los nervios, solo desde 12 años)',ing:['1 cucharadita colmada de flor seca (1 g)','150 ml de agua'],pasos:['Prepara la infusión tapada 10 minutos.','Cuela y déjala templar.','Dásela hasta 2–4 veces al día.'],consejo:'Nunca a menores de 4 años. Si hay fiebre alta, decaimiento o dificultad para respirar, al pediatra.',conserva:'Recién hecha.'},
{t:'Secar la flor de til·ler',para:'Reserva de todo el año',ing:['Ramilletes con su bráctea, recién abiertos'],pasos:['Recoge en un día seco, de árboles lejos del tráfico.','Extiéndelos en capa fina sobre papel o rejilla, a la sombra y con aire.','Cuando crujan (unos 7–10 días), guárdalos enteros en un tarro.'],consejo:'Las flores viejas o pardas pierden propiedades: descártalas.',conserva:'12 meses en tarro cerrado y a oscuras.'}
],
sobre:{hay:'No se han descrito sobredosis. Lo que puede pasar con mucha cantidad, o junto con sedantes, es sueño excesivo.',sintomas:'Somnolencia, mareo y torpeza; raramente molestias de estómago o alergia.',consecuencias:'Riesgo de caídas o accidentes si se conduce con sueño.',hacer:['Si no se le puede despertar o respira mal: 112.','Deja de tomarla y no conduzcas.','Si se ha mezclado con somníferos o alcohol y hay mucha somnolencia, llama al 91 562 04 20.'],frenar:'Suspender; el efecto pasa en pocas horas.'},
fuente:'Posología según la monografía de la EMA (HMPC) sobre flor de tilo: adultos 1,5 g en 150 ml, 2–4 veces al día; niños de 4 a 12 años, 1 g en 150 ml, 2–4 veces al día; no recomendada en menores de 4 años.'};

/* ===== Pack 6 ===== */
window.PACKS.push({n:6,fecha:'2026-12-11 01:00',titulo:'Aromáticas de monte y la milenrama',ids:['orenga','sajolida','milfulles'],nota:'Dos aromáticas de cocina que también sirven de digestivo, y la milenrama, amarga para el estómago y útil en pequeñas heridas. Las dos primeras no tienen monografía europea propia: dosis prudentes y cortas.'});

window.REM['orenga']={
resumen:'Digestiones pesadas y sensación de llenado; tos de resfriado. Sobre todo, condimento.',
dosis:{adulto:'Infusión: 1 cucharadita de planta seca (1–2 g) en 150 ml, hasta 3 veces al día.',max:'6 g de planta seca al día (3 tazas de 2 g).',ninos:'Como remedio, solo adultos. Como condimento, sin problema.',duracion:'Tos: si dura más de 1 semana, al médico. Digestión: más de 2 semanas, consulta.',inter:'No como remedio en embarazo ni lactancia. Evítala si tienes alergia a las labiadas (menta, tomillo, romero). El aceite esencial de orégano es muy irritante: nunca por boca ni puro en la piel.'},
recetas:[
{t:'Infusión digestiva de orenga',para:'Pesadez y llenado después de comer',ing:['1 cucharadita de orenga seca','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre la planta.','Tapa y deja reposar 5–10 minutos.','Cuela y tómala después de comer, hasta 3 al día.'],consejo:'Es intensa: si te resulta fuerte, mézclala a partes iguales con herba sana.',conserva:'Recién hecha.'},
{t:'Infusión para la tos de resfriado',para:'Tos con catarro',ing:['1 cucharadita de orenga seca','1 cucharadita de farigola seca','200 ml de agua','Miel (opcional)'],pasos:['Pon las dos plantas en la taza y vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala caliente, hasta 3 al día.'],consejo:'La miel nunca a menores de 1 año. Solo adultos.',conserva:'Recién hecha.'},
{t:'Orenga seca para la cocina',para:'Condimento de todo el año',ing:['Tallos floridos cortados en verano'],pasos:['Haz manojos pequeños y cuélgalos boca abajo a la sombra.','Cuando crujan, frota los manojos sobre un papel para soltar hojas y flores.','Quita los tallos y guarda lo desmenuzado en tarros.'],consejo:'Seca huele más que fresca: úsala con moderación en tomates, carnes y legumbres.',conserva:'12 meses en tarro cerrado.'},
{t:'Aceite de cocina aromatizado (seguro)',para:'Aliñar ensaladas y pan',ing:['2 cucharadas de orenga SECA','250 ml de aceite de oliva'],pasos:['Usa solo planta seca: la fresca en aceite puede causar botulismo.','Mete la orenga en una botella limpia y seca y cúbrela con el aceite.','Déjala 1–2 semanas antes de usar, en la nevera.'],consejo:'Si notas burbujas, olor raro o turbidez, tíralo sin probarlo.',conserva:'1 mes en la nevera.'}
],
sobre:{hay:'Con la planta en infusión o como condimento no se conocen intoxicaciones. El aceite esencial sí es peligroso: es muy irritante y tóxico si se toma.',sintomas:'Infusión en exceso: ardor de estómago o náuseas. Aceite esencial: quemazón en boca y estómago, vómitos y, en niños, somnolencia o convulsiones.',consecuencias:'El exceso de infusión es leve. El aceite tragado por un niño es una urgencia.',hacer:['Si hay convulsiones, desmayo o dificultad para respirar: 112 ya.','Deja de tomarla.','Si se ha tragado aceite esencial, llama al 91 562 04 20. No provoques el vómito.'],frenar:'Suspender; las molestias leves pasan solas.'},
fuente:'No hay monografía de la EMA para el orégano común. Usamos como referencia prudente la del díctamo de Creta (Origanum dictamnus): solo adultos, tos hasta 1 semana y digestión hasta 2 semanas.'};

window.REM['sajolida']={
resumen:'Gases y digestiones pesadas; condimento que hace más digestivas las legumbres.',
dosis:{adulto:'Infusión: 1 cucharadita rasa de planta seca (1 g) en 150 ml, después de comer, hasta 2–3 veces al día.',max:'3 g de planta seca al día (3 tazas de 1 g), pocos días seguidos.',ninos:'Como remedio, solo adultos. Como condimento, sin problema.',duracion:'Uso puntual. Si las molestias duran más de 1 semana, consulta.',inter:'No como remedio en embarazo ni lactancia. Evítala si tienes alergia a las labiadas. Su aceite esencial (carvacrol, timol) es muy irritante: nunca por boca ni puro en la piel.'},
recetas:[
{t:'Infusión de sajolida',para:'Gases y pesadez',ing:['1 cucharadita rasa de sajolida seca','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre la planta.','Tapa y deja 5–8 minutos.','Cuela y tómala después de comer.'],consejo:'Es de sabor fuerte y picante: no la dejes más tiempo o amargará.',conserva:'Recién hecha.'},
{t:'Legumbres con sajolida',para:'Que los garbanzos y las lentejas sienten mejor',ing:['Una ramita de sajolida por cada 250 g de legumbre seca'],pasos:['Añade la ramita al agua de cocción desde el principio.','Cuece como siempre.','Retírala antes de servir.'],consejo:'Es el uso más práctico y seguro de la planta.',conserva:'El plato, como cualquier guiso.'},
{t:'Aliño de aceitunas con sajolida',para:'Despensa',ing:['1 kg de aceitunas ya endulzadas','2–3 ramitas de sajolida, farigola y fonoll','Piel de naranja y ajo','Salmuera de 1 litro de agua con 80 g de sal'],pasos:['Pon las aceitunas con las hierbas en un tarro grande.','Cúbrelas con la salmuera fría.','Espera 1–2 semanas antes de comerlas.'],consejo:'Siempre cubiertas por la salmuera; si hay moho o mal olor, tíralas.',conserva:'Meses en sitio fresco; abiertas, en la nevera.'},
{t:'Sajolida seca',para:'Condimento de todo el año',ing:['Puntas floridas de septiembre'],pasos:['Corta sin arrancar y haz manojos pequeños.','Cuélgalos a la sombra y con aire 1–2 semanas.','Desgrana las hojas y flores y guárdalas en tarro.'],consejo:'Recoge solo en manchas abundantes y deja la base leñosa.',conserva:'12 meses en tarro cerrado.'}
],
sobre:{hay:'Como condimento o en infusión suave no se conocen intoxicaciones. El aceite esencial sí es tóxico y muy irritante.',sintomas:'Infusión en exceso: ardor y náuseas. Aceite esencial: quemaduras en la boca, vómitos, dolor abdominal y, en niños, convulsiones.',consecuencias:'El exceso de infusión es leve. El aceite tragado es una urgencia, sobre todo en niños.',hacer:['Si hay convulsiones, desmayo o dificultad para respirar: 112 ya.','Deja de tomarla.','Si se ha tragado aceite esencial, llama al 91 562 04 20. No provoques el vómito; si hay quemazón en la boca, enjuaga con agua.'],frenar:'Suspender; las molestias leves pasan en horas.'},
fuente:'No hay monografía de la EMA para la ajedrea: dosis tradicionales prudentes, solo adultos y uso corto.'};

window.REM['milfulles']={
resumen:'Digestiones pesadas, falta de apetito y pequeños espasmos; pequeñas heridas y rozaduras (uso externo).',
dosis:{adulto:'Infusión: 2–4 g de sumidad seca (1–2 cucharaditas colmadas) en 150 ml, hasta 3 veces al día, antes o entre comidas.',max:'12 g de sumidad seca al día (3 tazas de 4 g). No más de 2 semanas seguidas.',ninos:'No en menores de 12 años (la monografía de la flor no lo recomienda en menores de 18).',duracion:'Si las molestias duran más de 2 semanas, consulta.',inter:'Contraindicada con alergia a las compuestas (margarita, manzanilla, árnica, artemisa). No en embarazo ni lactancia. Puede dar fotosensibilidad en la piel.'},
recetas:[
{t:'Infusión amarga para el estómago',para:'Pesadez, poco apetito, espasmos leves',ing:['1–2 cucharaditas colmadas de sumidad seca','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre la planta.','Tapa y deja 10 minutos.','Cuela y tómala media hora antes de comer o entre comidas, hasta 3 al día.'],consejo:'Es amarga a propósito: el amargor estimula la digestión. No la endulces mucho.',conserva:'Recién hecha.'},
{t:'Compresas para pequeñas heridas',para:'Rozaduras y cortes pequeños ya limpios',ing:['2 cucharaditas de sumidad seca','150 ml de agua','Gasas limpias'],pasos:['Prepara la infusión tapada 10 minutos y cuela con filtro fino.','Déjala enfriar.','Aplica una gasa empapada 10 minutos, 2–3 veces al día, y deja secar al aire.'],consejo:'Lava antes la herida con agua y jabón. No en heridas profundas, infectadas o que sangren mucho. Evita el sol en la zona.',conserva:'24 h en la nevera.'},
{t:'Baño de asiento',para:'Molestias leves de la zona íntima o hemorroides (uso tradicional)',ing:['100 g de sumidad seca','2 litros de agua para la infusión, que se añade a unos 20 litros de agua del barreño','Barreño'],pasos:['Prepara una infusión con el agua, tapada 20 minutos, y cuela.','Échala en el barreño con agua templada (35–38 °C).','Siéntate 10–15 minutos y sécate con suavidad.'],consejo:'Si hay sangrado, dolor fuerte o no mejora en una semana, al médico.',conserva:'En el momento.'},
{t:'Milfulles seca',para:'Reserva',ing:['Sumidades en plena flor'],pasos:['Comprueba bien la identificación: cabezuelas tipo margarita, no sombrillas.','Corta unos 20 cm desde la punta y cuelga en manojos a la sombra.','Cuando crujan, trocea y guarda en tarro.'],consejo:'Nunca recojas «milenrama» junto a umbelíferas de flor blanca sin haberla identificado planta a planta.',conserva:'12 meses.'}
],
sobre:{hay:'No se han descrito sobredosis con la milenrama. Los riesgos reales son la alergia y, sobre todo, confundirla con cicuta o enantes.',sintomas:'Alergia: picor, ronchas, hinchazón. Con sol: manchas o quemaduras en la piel donde se aplicó. Si en realidad era cicuta: hormigueo en la boca, babeo, vómitos, temblores y debilidad que sube.',consecuencias:'La alergia leve pasa al dejarla. Una confusión con cicuta es mortal sin tratamiento rápido.',hacer:['Si hay hinchazón de cara o garganta, dificultad para respirar, temblores o debilidad tras tomar una planta de flor blanca: 112 ya. Di que sospechas cicuta.','No provoques el vómito y guarda un trozo de la planta.','Reacción leve en la piel: lava, evita el sol y no vuelvas a usarla.','Si solo dudas de qué planta era, llama al 91 562 04 20 (Información Toxicológica, 24 h) aunque no haya síntomas.'],frenar:'Suspender. La intoxicación por cicuta se trata en el hospital sosteniendo la respiración.'},
fuente:'Según la monografía de la EMA (HMPC) sobre sumidad de milenrama: infusión de 2–4 g por taza para molestias digestivas y compresas para pequeñas heridas; consultar si dura más de 2 semanas; contraindicada con alergia a las compuestas. La de la flor no la recomienda en menores de 18 años.'};

/* ===== Pack 7 ===== */
window.PACKS.push({n:7,fecha:'2026-12-11 01:30',titulo:'Otoño en el seto y digestivos de montaña',ids:['gavarrer','marrubi','te-roca'],nota:'Los escaramujos (más alimento que medicina), el marrubio para la tos y el té de roca, el digestivo del Pirineo. Las dos primeras tienen referencias europeas; el té de roca, solo uso tradicional.'});

window.REM['gavarrer']={
resumen:'Temporada de catarros, como fuente de vitamina C y alimento; mermeladas y sopas.',
dosis:{adulto:'Infusión: 2–2,5 g de cáscara seca (1 cucharada) en 150 ml, 2–3 veces al día. Como alimento, sin límite especial.',max:'Unos 10 g de cáscara seca al día (4 tazas de 2,5 g).',ninos:'Como alimento (mermelada, sopa), a partir de la edad de comer fruta. La infusión, a partir de 1 año, colada con filtro fino para quitar todos los pelos.',duracion:'Es un alimento: no hay límite de días. Si el catarro dura más de 1 semana o hay fiebre alta, al médico.',inter:'Si tienes cálculos renales, consulta antes de tomarlo a diario en grandes cantidades. Siempre sin pelos ni semillas.'},
recetas:[
{t:'Infusión de escaramujo',para:'Catarros y temporada de frío',ing:['1 cucharada de cáscara seca, sin pelos ni semillas','150 ml de agua'],pasos:['Pon la cáscara en el agua fría y lleva a ebullición.','Hierve 5 minutos a fuego bajo y deja reposar 10 tapado.','Cuela con un filtro fino o tela (por si queda algún pelito) y tómala templada.'],consejo:'Hervida pierde parte de la vitamina C, pero gana sabor; para más vitamina, la mermelada cruda o el puré.',conserva:'Recién hecha.'},
{t:'Limpiar y secar los tapaculs',para:'Reserva de todo el invierno',ing:['Escaramujos maduros, mejor tras las primeras heladas','Guantes finos'],pasos:['Corta los dos extremos (rabito y corona).','Ábrelos por la mitad y vacíalos con una cucharilla: fuera semillas y todos los pelos.','Enjuaga las cáscaras y sécalas en capa fina a la sombra o en el horno a 50 °C con la puerta entreabierta.'],consejo:'Los pelos irritan mucho la piel y la garganta: usa guantes y no te frotes los ojos.',conserva:'12 meses en tarro cerrado.'},
{t:'Mermelada de escaramujo',para:'Despensa',ing:['1 kg de escaramujos limpios (sin semillas ni pelos)','Agua para cubrir','Azúcar: el 60 % del peso del puré','Zumo de 1 limón'],pasos:['Cuece las cáscaras cubiertas de agua 20–30 minutos hasta que estén blandas.','Pásalas por el pasapurés fino y pesa el puré.','Añade el azúcar y el limón, cuece 15 minutos removiendo y envasa en caliente en tarros escaldados.'],consejo:'El pasapurés fino retiene cualquier pelo que quede.',conserva:'1 año cerrada; abierta, 3 semanas en la nevera.'},
{t:'Sopa sueca de escaramujo',para:'Postre o merienda caliente',ing:['100 g de cáscara seca','1 litro de agua','2 cucharadas de azúcar o miel','1 cucharada de maicena'],pasos:['Remoja la cáscara 2 horas y cuécela en la misma agua 30 minutos.','Tritura, cuela con filtro fino y vuelve a calentar.','Endulza, espesa con la maicena disuelta en agua fría y sirve caliente o fría.'],consejo:'La miel, nunca a menores de 1 año.',conserva:'3 días en la nevera.'}
],
sobre:{hay:'No es tóxico. El problema son los pelos del interior y, en cantidades muy grandes, molestias digestivas.',sintomas:'Pelos: picor fuerte en la piel, escozor de garganta o tos irritativa si se tragan. Exceso: diarrea o ardor.',consecuencias:'Leves y pasajeras.',hacer:['Si tras tragar pelos hay dificultad para respirar: 112.','Si el malestar es intenso, llama al 91 562 04 20 (Información Toxicológica, 24 h).','Pelos en la piel: quítalos con cinta adhesiva y lava con agua.','Escozor de garganta: bebe agua y come algo blando (pan, plátano).'],frenar:'Retirar y esperar; pasa en horas.'},
fuente:'No hay monografía de la EMA para el escaramujo; ESCOP lo recoge para catarros. Dosis tradicionales de infusión; como alimento, sin límite especial.'};

window.REM['marrubi']={
resumen:'Tos con mucosidad del resfriado (expectorante); digestión pesada, gases y falta de apetito.',
dosis:{adulto:'Infusión: 1–2 g de sumidad seca (1 cucharadita colmada) en 150–250 ml, hasta 3 veces al día.',max:'Unos 4,5 g al día, 3 tazas.',ninos:'Solo a partir de 12 años.',duracion:'Tos: si dura más de 1 semana, al médico. Digestión y apetito: más de 2 semanas, consulta.',inter:'No en embarazo ni lactancia. Con úlcera de estómago, problemas de vesícula o cálculos biliares, consulta antes. Puede bajar el azúcar: precaución con medicación para la diabetes.'},
recetas:[
{t:'Infusión de marrubio para la tos',para:'Tos con flemas',ing:['1 cucharadita colmada de sumidad seca','200 ml de agua','1 cucharadita de miel (opcional)'],pasos:['Vierte el agua recién hervida sobre la planta.','Tapa y deja 10 minutos.','Cuela, endulza y tómala caliente a sorbos, hasta 3 al día.'],consejo:'Es muy amarga: la miel ayuda (nunca a menores de 1 año). Si hay fiebre alta, ahogo o flemas verdes con sangre, al médico.',conserva:'Recién hecha.'},
{t:'Amargo para abrir el apetito',para:'Falta de apetito y pesadez',ing:['1 cucharadita rasa de sumidad seca','150 ml de agua'],pasos:['Prepara la infusión tapada 10 minutos.','Cuela.','Toma media taza 30 minutos antes de comer.'],consejo:'Sin endulzar: el amargor es el que trabaja.',conserva:'Recién hecha.'},
{t:'Caramelos de marrubio',para:'Garganta y tos, a la antigua',ing:['2 cucharadas de sumidad seca','250 ml de agua','400 g de azúcar','1 cucharada de miel','Bandeja con papel de horno'],pasos:['Prepara una infusión fuerte tapada 15 minutos y cuela.','Cuece la infusión con el azúcar y la miel a fuego medio, sin remover, hasta que una gota en agua fría quede dura y quebradiza (unos 150 °C).','Vierte en gotitas sobre el papel, deja enfriar y guárdalos espolvoreados de azúcar.'],consejo:'Cuidado: el azúcar fundido quema mucho. No son para niños pequeños (riesgo de atragantarse) ni para menores de 12 años. La miel, nunca a menores de 1 año.',conserva:'2–3 meses en lata cerrada y seca.'},
{t:'Marrubio seco',para:'Reserva',ing:['Puntas floridas al inicio de la floración'],pasos:['Confirma que es marrubio: blanquecino, lanudo, flores blancas (el malrubí negre tiene flores rosadas y huele mal).','Cuelga en manojos a la sombra.','Cuando crujan, trocea y guarda en tarro.'],consejo:'Recógelo lejos de caminos con tráfico y corrales tratados.',conserva:'12 meses.'}
],
sobre:{hay:'No se han descrito sobredosis. En gran cantidad puede dar molestias digestivas.',sintomas:'Ardor, diarrea, náuseas. En personas con diabetes medicada, bajada de azúcar: sudor frío, temblor, confusión.',consecuencias:'Leves al dejarlo, salvo una bajada de azúcar.',hacer:['Si hay confusión, desmayo o convulsiones (posible bajada de azúcar): 112. Si está consciente y traga bien, dale azúcar o zumo.','Si el malestar es intenso o se ha tomado mucha cantidad, llama al 91 562 04 20 (Información Toxicológica, 24 h). No provoques el vómito.','Deja de tomarlo.','Molestias leves: agua y dieta blanda.'],frenar:'Suspender; la bajada de azúcar se corrige con azúcar rápido.'},
fuente:'Según la monografía de la EMA (HMPC) sobre marrubio: expectorante en la tos del resfriado (hasta 1 semana) y para digestiones pesadas y falta de apetito (hasta 2 semanas); solo a partir de 12 años; precaución en enfermedades biliares.'};

window.REM['te-roca']={
resumen:'Digestivo de sobremesa tradicional del Pirineo y Prepirineo.',
dosis:{adulto:'Infusión: 3–4 tallos (1–2 g) en 200 ml, una taza después de comer.',max:'4 g de planta seca al día (2 tazas de 2 g).',ninos:'No: no hay datos de seguridad.',duracion:'Uso ocasional. Si las molestias digestivas duran más de 2 semanas, consulta.',inter:'No en embarazo ni lactancia (sin datos). Evítalo si tienes alergia a las compuestas.'},
recetas:[
{t:'Té de roca de sobremesa',para:'Después de una comida copiosa',ing:['3–4 tallos secos','200 ml de agua'],pasos:['Pon los tallos en el agua fría y lleva a ebullición.','Apaga y deja reposar 5 minutos tapado.','Cuela y tómalo solo o con un poco de miel.'],consejo:'Es una planta escasa: recoge poco, de muchas matas distintas, y sin arrancar. La miel, nunca a menores de 1 año.',conserva:'Recién hecho.'},
{t:'Té de roca con menta',para:'Digestivo refrescante',ing:['2 tallos de té de roca','3–4 hojas de herba sana','200 ml de agua'],pasos:['Pon todo en la tetera.','Vierte el agua recién hervida y tapa 5 minutos.','Cuela y sirve.'],consejo:'Sin la menta si tienes reflujo.',conserva:'Recién hecho.'},
{t:'Secar y guardar el té de roca',para:'Reserva de todo el año',ing:['Tallos floridos de verano'],pasos:['Corta solo algunos tallos de cada mata, con tijeras.','Haz manojitos y cuélgalos a la sombra.','Guárdalos enteros en tarro: se desmenuzan al usarlos.'],consejo:'Respeta los espacios protegidos: en algunos parques la recolección está regulada.',conserva:'12–18 meses, conserva bien el aroma.'}
],
sobre:{hay:'No hay casos descritos, pero tampoco estudios de seguridad: por eso, uso ocasional.',sintomas:'Posibles: molestias de estómago o alergia (picor, ronchas) en alérgicos a las compuestas.',consecuencias:'Probablemente leves.',hacer:['Si hay hinchazón de cara o garganta o dificultad para respirar: 112.','Deja de tomarlo.','Si las molestias no pasan, llama al 91 562 04 20 o consulta.'],frenar:'Suspender.'},
fuente:'Sin monografía de la EMA ni estudios de seguridad: dosis tradicional prudente y solo uso ocasional en adultos.'};

/* ===== Pack 8 ===== */
window.PACKS.push({n:8,fecha:'2026-12-11 02:00',titulo:'Las de precaución alta',ids:['perico','arc-blanc','cua-cavall'],nota:'Tres plantas útiles pero delicadas. Del hipérico solo damos uso externo; del espino albar, nada por boca sin el médico; de la cola de caballo, curas cortas y con mucha agua.'});

window.REM['perico']={
resumen:'Solo uso externo: pequeñas quemaduras, golpes, piel irritada y pequeñas heridas, con el oli de pericó.',
dosis:{adulto:'Aceite sobre la piel: una capa fina 2–3 veces al día en la zona afectada.',max:'No se toma. Por boca, solo un preparado de farmacia indicado por un médico.',ninos:'En la piel de niños, solo con consejo médico y en zonas pequeñas.',duracion:'Si no mejora en 1 semana o empeora, consulta.',inter:'Por boca interacciona con muchísimos medicamentos (anticonceptivos, anticoagulantes, antidepresivos, inmunosupresores, antirretrovirales, digoxina y otros): no lo tomes por tu cuenta. En la piel provoca fotosensibilidad: no tomes el sol ni rayos UVA en la zona tratada.'},
recetas:[
{t:'Oli de pericó (aceite rojo)',para:'Quemaduras leves ya frías, golpes y piel irritada',ing:['Un puñado grande de flores y botones recién abiertos','Aceite de oliva para cubrirlos (unos 250 ml)','Frasco de vidrio transparente y gasa'],pasos:['Recoge las flores en un día soleado y déjalas orear 4–6 horas en un paño para que pierdan humedad.','Mételas en el frasco y cúbrelas del todo con el aceite. Tapa la boca con una gasa sujeta con goma los primeros 3–4 días para que salga la humedad.','Ciérralo y déjalo al sol 4–6 semanas, agitando de vez en cuando, hasta que el aceite esté rojo.','Filtra con una tela, deja reposar un día y trasvasa sin el agua que se haya quedado en el fondo. Etiqueta: «uso externo · no comestible».'],consejo:'Si aparece moho, burbujas u olor agrio, tíralo. Nunca sobre quemaduras grandes, con ampollas abiertas o en la cara de niños. Después de aplicarlo, nada de sol en esa zona.',conserva:'12 meses en botella oscura, en sitio fresco.'},
{t:'Bálsamo de pericó',para:'Piel seca, rozaduras y pequeños golpes',ing:['100 ml de oli de pericó ya filtrado','10–12 g de cera de abeja','Tarritos limpios'],pasos:['Funde la cera con el aceite al baño maría, sin que llegue a hervir.','Remueve, retira del fuego y vierte en los tarritos.','Deja enfriar destapado, cierra y etiqueta «uso externo».'],consejo:'El mismo aviso de sol: no expongas la zona tratada.',conserva:'12 meses, lejos del calor.'},
{t:'Recolección de Sant Joan',para:'Tradición y reserva para el aceite',ing:['Puntas floridas'],pasos:['Comprueba la planta: tallo con dos líneas en relieve y sin alas, puntitos translúcidos en las hojas y dedos rojos al frotar la flor.','Corta solo las puntas floridas, sin arrancar.','Úsalas el mismo día para el aceite, o sécalas a la sombra para ramos y decoración.'],consejo:'No hagas infusiones para tomar: por boca es cuestión de médico.',conserva:'Seca, 12 meses (solo decorativa o para aceite con planta seca).'}
],
sobre:{hay:'En la piel, el problema es la fotosensibilidad. Por boca, más que una sobredosis, el peligro son las interacciones: puede anular anticonceptivos, anticoagulantes o trasplantes, o causar síndrome serotoninérgico con antidepresivos.',sintomas:'Piel: enrojecimiento, ampollas o quemazón al sol en la zona tratada. Por boca con antidepresivos: agitación, sudor, temblor, fiebre, pulso rápido, confusión.',consecuencias:'La reacción al sol es como una quemadura. Las interacciones pueden ser graves (embarazos no deseados, trombosis, rechazo de un trasplante, síndrome serotoninérgico).',hacer:['Si hay agitación intensa, fiebre alta, rigidez o confusión tras tomar hipérico con otros medicamentos: 112.','Si lo has tomado por boca junto con medicamentos, déjalo y díselo cuanto antes a tu médico o farmacéutico, aunque no notes nada.','Reacción al sol en la piel: cubre la zona, frío local y no vuelvas a aplicarlo antes de exponerte.','Si un niño se ha bebido el aceite, llama al 91 562 04 20.'],frenar:'Suspender; las interacciones pueden durar 1–2 semanas después de dejarlo, así que avisa siempre a tu médico.'},
fuente:'La EMA recoge el aceite de hipérico para uso en la piel (pequeñas inflamaciones, heridas y quemaduras leves) y advierte de la fotosensibilidad; el uso por boca se reserva a extractos de farmacia por sus interacciones.'};

window.REM['arc-blanc']={
resumen:'Palpitaciones pasajeras de origen nervioso en adultos, siempre después de que un médico haya descartado un problema de corazón; nervios leves y sueño.',
dosis:{adulto:'Solo con el visto bueno del médico: usa preferiblemente un preparado de farmacia, que trae la dosis. No te automediques si tienes cualquier síntoma del corazón.',max:'El que indique el prospecto o el médico.',ninos:'Para palpitaciones, solo adultos. Para nervios y sueño, a partir de 12 años y con consejo.',duracion:'Si los síntomas duran más de 2 semanas o empeoran, al médico.',inter:'Interacciona con digoxina, betabloqueantes, antihipertensivos y nitratos. No en embarazo ni lactancia. Dolor en el pecho, ahogo, desmayo o palpitaciones fuertes son una urgencia: 112.'},
recetas:[
{t:'Lista para llevar al médico',para:'Antes de usar espino albar por las palpitaciones',ing:['Esta ficha','La lista de tus medicamentos'],pasos:['Apunta cuándo te pasan las palpitaciones, cuánto duran y si van con dolor, mareo o ahogo.','Pide al médico que descarte un problema de corazón.','Pregúntale si puedes tomar espino albar con tu medicación y en qué presentación y dosis.'],consejo:'Si te dice que sí, una presentación de farmacia garantiza la dosis.',conserva:'—'},
{t:'Secar flores y hojas',para:'Reserva, para usar solo con consejo',ing:['Ramitas con flores recién abiertas y hojas'],pasos:['Recoge en primavera, en un día seco, sin arrancar ramas.','Extiende en capa fina a la sombra con aire.','Cuando crujan, guárdalas en tarro con etiqueta y fecha.'],consejo:'Comprueba la planta: hojas con 3–7 lóbulos, espinas y flores blancas tras salir las hojas (el endrino florece antes de tenerlas).',conserva:'12 meses.'},
{t:'Jalea de frutos de espino',para:'Dulce de otoño',ing:['1 kg de frutos rojos maduros','Agua para cubrir','Azúcar: el 70 % del peso del zumo','Zumo de 1 limón'],pasos:['Cuece los frutos cubiertos de agua 30 minutos y aplástalos.','Cuela con una tela sin apretar mucho, para no pasar las semillas.','Cuece el zumo con el azúcar y el limón 15–20 minutos y envasa en caliente.'],consejo:'No comas las semillas, y con moderación si tomas medicación del corazón.',conserva:'1 año cerrada; abierta, 3 semanas en la nevera.'}
],
sobre:{hay:'Con dosis normales no se han descrito intoxicaciones graves. El riesgo real está en sumarlo a medicamentos del corazón o la tensión, y en retrasar el diagnóstico de un problema cardíaco.',sintomas:'Mareo, bajada de tensión, pulso lento, náuseas, sensación de desmayo.',consecuencias:'Con medicación cardíaca puede bajar demasiado la tensión o el pulso.',hacer:['Dolor en el pecho, ahogo, desmayo o pulso muy lento o muy rápido: 112 ya.','Deja de tomarlo y túmbate con las piernas en alto si te mareas.','Si lo has tomado con medicación del corazón, llama al 91 562 04 20 o a tu médico.'],frenar:'Suspender; los efectos ceden en horas, pero cualquier síntoma del corazón debe valorarlo un médico.'},
fuente:'Según la monografía de la EMA (HMPC) sobre hoja y flor de espino albar: para molestias cardíacas nerviosas pasajeras solo en adultos y tras descartar enfermedad, y para estrés leve y sueño desde 12 años; consultar si dura más de 2 semanas. No damos dosis caseras por sus interacciones.'};

window.REM['cua-cavall']={
resumen:'Aumentar la orina para «limpiar» las vías urinarias en molestias leves; pequeñas heridas superficiales (uso externo).',
dosis:{adulto:'Infusión: 2–3 g de planta seca (1 cucharada) en 150 ml, 3 veces al día, bebiendo además mucha agua.',max:'6–9 g al día.',ninos:'No en menores de 12 años.',duracion:'Máximo 1 semana sin consejo. Si hay fiebre, escozor fuerte, espasmos o sangre en la orina, al médico.',inter:'No si te han indicado beber poco (problemas de corazón o riñón), ni en embarazo o lactancia. Con diuréticos o litio, consulta. Comprueba que es E. arvense: la de pantano es tóxica.'},
recetas:[
{t:'Infusión diurética',para:'Molestias urinarias leves, con mucha agua',ing:['1 cucharada de planta seca','150 ml de agua'],pasos:['Pon la planta en agua fría y lleva a ebullición.','Hierve 5 minutos y deja reposar 10 tapado.','Cuela y tómala 3 veces al día; bebe además unos 2 litros de agua.'],consejo:'Sin agua abundante no sirve y puede deshidratar. No más de 1 semana.',conserva:'Recién hecha.'},
{t:'Compresas para pequeñas heridas',para:'Rozaduras y cortes superficiales ya limpios',ing:['2 cucharadas de planta seca','250 ml de agua','Gasas limpias'],pasos:['Hierve la planta 10 minutos y cuela con filtro fino.','Deja enfriar.','Aplica una gasa empapada 10 minutos, 2–3 veces al día.'],consejo:'Lava antes la herida con agua y jabón. No en heridas profundas o infectadas.',conserva:'24 h en la nevera.'},
{t:'Recoger y secar sin confundirla',para:'Reserva',ing:['Tallos verdes estériles de primavera'],pasos:['Comprueba en cada mata que los tallos verdes no llevan cono en la punta y que el primer segmento de las ramitas es más largo que la vaina del tallo.','Corta por encima del suelo, sin arrancar.','Seca en capa fina a la sombra y guarda en tarro.'],consejo:'Si dudas entre cola de caballo de campo y de pantano, no la uses.',conserva:'12 meses.'}
],
sobre:{hay:'Con la cola de caballo de campo no se han descrito intoxicaciones a dosis normales, pero tomada mucho tiempo puede hacer perder potasio y vitamina B1. La de pantano (E. palustre) sí es tóxica.',sintomas:'Uso prolongado: debilidad, calambres, cansancio, palpitaciones (falta de potasio). Cola de caballo de pantano: debilidad muscular, temblores y alteraciones del pulso.',consecuencias:'La falta de potasio puede alterar el ritmo del corazón, sobre todo con diuréticos o medicación cardíaca.',hacer:['Palpitaciones fuertes, gran debilidad o desmayo: 112.','Deja de tomarla y guarda una muestra de la planta.','Llama al 91 562 04 20 o a tu médico, sobre todo si tomas diuréticos o medicación del corazón.'],frenar:'Suspender; el médico puede necesitar reponer potasio.'},
fuente:'Según la monografía de la EMA (HMPC) sobre cola de caballo: desde 12 años, para aumentar la orina en molestias urinarias leves y como apoyo en heridas superficiales; no usar cuando se debe reducir la ingesta de líquidos.'};

/* ===== Pack 9: poleo + plantas nuevas (valeriana, laurel) ===== */
window.NEWPL.push(
{id:'valeriana',ca:'Valeriana',es:'Valeriana',sci:'Valeriana officinalis',fam:'Caprifoliáceas (Valerianáceas)',col:'#f2d4e0',risk:2,tags:['rel'],parts:'Raíz',harv:[3,9,10],flor:[6,7,8],
hab:'Prados húmedos, orillas de ríos y bosques frescos de montaña, sobre todo en el Pirineo y el Prepirineo. Se cultiva con facilidad.',
keys:['Planta alta, de 0,5 a 1,5 m, con tallo hueco y estriado','Hojas opuestas, divididas en 7–21 folíolos lanceolados y dentados','Flores pequeñas, rosadas o blancas, en ramilletes redondeados en la punta, con olor dulce','La raíz seca huele fuerte y desagradable (a queso o pies) y atrae a los gatos'],
conf:'La valeriana roja de muros y roquedos (Centranthus ruber) tiene flores rojas y hojas enteras: no es la medicinal. Cuidado con las umbelíferas de flor blanca y hojas divididas (cicuta, enantes): la valeriana tiene hojas opuestas con folíolos y flores en ramilletes, no en sombrillas, y la raíz huele inconfundible. Si dudas, compra la raíz en farmacia o herbolario.',
rec:'Raíz de plantas de al menos 2 años, en otoño (o a principios de primavera). Lávala con cepillo, trocéala y sécala a la sombra o a menos de 40 °C. Mejor de plantas cultivadas: en la naturaleza es escasa.',
prep:'Infusión o maceración de raíz seca, 30–60 minutos antes de dormir. Baño relajante.',
uses:'Nervios leves y dificultad para dormir.',
cult:'Semisombra, suelo fresco, fértil y húmedo. Semillas en primavera o división de mata en otoño. Rebrota cada año.',
cul:'Su nombre viene del latín valere, «estar sano». Su olor atrae a los gatos casi tanto como la nébeda.',
prec:'Da sueño: no conduzcas ni manejes máquinas. No la mezcles con alcohol, sedantes ni somníferos. No en menores de 12 años, embarazo ni lactancia. Puede dar molestias de estómago.',
prob:['nervios','sueno'],ci:{emb:'x',lact:'x',nin:'x',sed:'x',hig:'p',antid:'p'},
tr:{porte:['hierba'],flor:['rosa','blanca'],umb:['si','no'],hoja:['compuesta'],olor:['no','si'],cuad:['no'],def:['no'],hab:['humedo','bosque','cultivada']}},
{id:'llorer',ca:'Llorer',es:'Laurel',sci:'Laurus nobilis',fam:'Lauráceas',col:'#e5d27a',risk:2,tags:['dig','coc'],parts:'Hojas',harv:[1,2,3,4,5,6,7,8,9,10,11,12],flor:[3,4],
hab:'Cultivado en huertos y jardines de toda Cataluña; asilvestrado en barrancos húmedos y zonas litorales.',
keys:['Arbusto o árbol perenne de 2–10 m','Hojas lanceoladas y coriáceas, de 5–10 cm, con el borde ENTERO y algo ondulado, sin dientes','Al partir una hoja huele intensamente a laurel de cocina','Flores pequeñas amarillentas en grupitos en primavera; frutos negros como aceitunas pequeñas'],
conf:'PELIGRO: el llorer-cirer o laurel cerezo (Prunus laurocerasus), muy plantado en setos, tiene hojas más grandes con el borde finamente dentado, dos puntitos (glándulas) en el envés junto a la base y, al partirlas, huele a almendra amarga: contiene cianuro. La adelfa o baladre (Nerium oleander) tiene hojas estrechas en grupos de tres, sin olor, y flores rosas o blancas vistosas: es mortal. Regla: olor clásico a laurel de cocina al partir la hoja (nunca a almendra amarga) y envés sin puntitos junto a la base. El borde dentado ayuda, pero algunos laureles cerezo casi no tienen dientes. El laurel de Portugal (Prunus lusitanica), de rabillos rojizos, también es tóxico. Si dudas, no la uses.',
rec:'Coge hojas adultas, sanas y bien verdes, de un laurel que conozcas (mejor de jardín propio). Sécalas a la sombra entre dos papeles para que no se ricen.',
prep:'Infusión de 1–2 hojas por taza después de comer. Condimento en legumbres, guisos y escabeches.',
uses:'Digestivo y contra los gases; condimento.',
cult:'Sol o semisombra, cualquier suelo bien drenado; aguanta bien la poda y la maceta. Por esquejes o semillas. Hay pies macho y hembra: solo las hembras dan frutos.',
cul:'Con sus ramas se coronaba a los vencedores (de ahí «laureado»). En Cataluña se llevan ramas de llorer a bendecir el Diumenge de Rams junto con los palmones.',
prec:'Como condimento, sin problema: retira siempre las hojas enteras del plato, porque son duras y cortantes. Como remedio, solo adultos y de forma ocasional; no en embarazo ni lactancia. El aceite de sus frutos o su esencia pueden irritar la piel.',
prob:['digestion','gases'],ci:{emb:'x',lact:'x',nin:'x',ado:'x'},
tr:{porte:['arbol','arbusto'],flor:['amarilla'],umb:['no'],hoja:['entera'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada','bosque','humedo']}}
);
window.PACKS.push({n:9,fecha:'2026-12-11 02:30',titulo:'El poleo y dos nuevas: valeriana y laurel',ids:['poliol','valeriana','llorer'],nota:'Cerramos las 25 plantas con el poleo (para usarlo poco o nada) y empiezan las nuevas: la valeriana para dormir y el laurel, con su confusión peligrosa con el laurel cerezo y la adelfa.'});

window.REM['poliol']={
resumen:'Tradicionalmente digestivo y contra los gases. Hoy se desaconseja tomarlo: hay alternativas más seguras. En casa, como repelente.',
dosis:{adulto:'Mejor no tomarlo. Si aun así se toma: solo adultos sanos, ½ cucharadita en 150 ml, máximo 1 taza al día y no más de 2–3 días.',max:'1 taza al día de ½ cucharadita (unos 0,5 g de hoja seca), 2–3 días como mucho.',ninos:'Nunca: se han descrito muertes de lactantes por infusiones caseras de poleo.',duracion:'Máximo 2–3 días.',inter:'Nunca en embarazo (es abortivo), lactancia o enfermedad del hígado, ni con alcohol ni con medicamentos que cargan el hígado (por ejemplo, paracetamol en dosis altas). El aceite esencial, jamás.'},
recetas:[
{t:'Sustituto seguro: herba sana y farigola',para:'Gases y pesadez, sin los riesgos del poleo',ing:['1 cucharadita de herba sana seca','½ cucharadita de farigola seca','200 ml de agua'],pasos:['Vierte el agua recién hervida sobre las hierbas.','Tapa 5–10 minutos y cuela.','Tómala después de comer.'],consejo:'Es la alternativa que recomendamos en lugar del poleo (en adultos).',conserva:'Recién hecha.'},
{t:'Infusión ocasional de poleo (solo adultos sanos)',para:'Si aun así quieres tomarlo',ing:['½ cucharadita rasa de poleo seco','150 ml de agua'],pasos:['Vierte el agua recién hervida, tapa 5 minutos y cuela.','Toma una sola taza en el día.','No repitas más de 2–3 días.'],consejo:'Nunca en embarazo, lactancia, niños ni si bebes alcohol o tienes el hígado delicado.',conserva:'Recién hecha.'},
{t:'Saquitos repelentes',para:'Polillas y bichos en armarios y despensa',ing:['Poleo seco','Saquitos de tela'],pasos:['Llena los saquitos con el poleo seco.','Ciérralos bien.','Ponlos en los armarios y cámbialos cada 3 meses.'],consejo:'Fuera del alcance de niños y mascotas: es tóxico para perros y gatos. Nunca lo apliques en la piel de los animales.',conserva:'3 meses de olor.'}
],
sobre:{hay:'Sí. La pulegona del poleo daña el hígado. El aceite esencial puede matar en pequeñas cantidades, y la infusión concentrada o repetida también ha causado fallos de hígado, sobre todo en bebés.',sintomas:'Primeras horas: náuseas, vómitos, dolor de barriga, mareo, somnolencia o agitación, a veces convulsiones. A los 1–3 días: piel u ojos amarillos, orina oscura, sangrados, confusión (fallo del hígado).',consecuencias:'Puede ser mortal, y el daño del hígado puede aparecer cuando ya parece que la persona está bien.',hacer:['Si alguien ha tomado aceite esencial de poleo, aunque esté bien, o hay convulsiones o somnolencia: 112 ya.','Si un bebé o un niño ha tomado infusión de poleo: urgencias ya, aunque no tenga síntomas.','En adultos con molestias tras la infusión: llama al 91 562 04 20. No provoques el vómito.','Guarda el envase o la planta para enseñarlo.'],frenar:'En el hospital, si se actúa pronto, a veces se usa acetilcisteína para proteger el hígado. Por eso hay que ir sin esperar a que aparezcan síntomas.'},
fuente:'La EMA ha publicado una declaración específica sobre la pulegona y el mentofurano, tóxicos para el hígado. Hay casos publicados de fallo hepático en lactantes por infusiones caseras de poleo (Bakerink y cols., Pediatrics, 1996).'};

window.REM['valeriana']={
resumen:'Nervios leves y dificultad para dormir.',
dosis:{adulto:'Infusión: 1–3 g de raíz seca (½–1 cucharadita) en 150 ml, hasta 3 veces al día; para dormir, una taza 30–60 minutos antes de acostarte.',max:'9 g de raíz seca al día (3 tazas de 3 g).',ninos:'No en menores de 12 años.',duracion:'El efecto sobre el sueño suele notarse al cabo de unos días. Si los nervios o el insomnio siguen o empeoran tras 2 semanas, consulta.',inter:'No conduzcas ni manejes máquinas. No la mezcles con alcohol, sedantes ni somníferos. No en embarazo ni lactancia.'},
recetas:[
{t:'Infusión para dormir',para:'Insomnio leve y nervios',ing:['½–1 cucharadita de raíz seca troceada','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre la raíz.','Tapa y deja 10–15 minutos.','Cuela y tómala 30–60 minutos antes de acostarte.'],consejo:'Su olor es fuerte: mézclala con tarongina, herba sana o un poco de miel (nunca a menores de 1 año).',conserva:'Recién hecha.'},
{t:'Maceración en frío',para:'Menos olor y un sabor más suave',ing:['1 cucharadita de raíz seca troceada','200 ml de agua fría'],pasos:['Deja la raíz en el agua fría toda la noche (8–12 horas).','Cuela por la mañana y guárdala en la nevera.','Por la noche, entíbiala y tómala antes de dormir.'],consejo:'Se tolera mejor en el estómago.',conserva:'24 h en la nevera.'},
{t:'Baño relajante de valeriana',para:'Tensión y dificultad para conciliar el sueño',ing:['100 g de raíz seca','2 litros de agua','Bañera a 35–38 °C'],pasos:['Hierve la raíz en el agua 10 minutos y deja reposar 15 tapado.','Cuela y añádelo al agua del baño.','Báñate 15–20 minutos y ve directo a la cama.'],consejo:'Agua a 34–37 °C, 10–20 minutos, como mucho un baño al día. No con heridas abiertas o problemas de piel extensos, fiebre alta, infecciones fuertes, problemas de corazón o de circulación.',conserva:'En el momento.'},
{t:'Secar la raíz',para:'Reserva',ing:['Raíces de plantas de 2 años, en otoño'],pasos:['Lávalas con cepillo y trocéalas.','Sécalas a la sombra o en el horno a menos de 40 °C con la puerta entreabierta.','Guárdalas en tarro bien cerrado: el olor se escapa (y atrae a los gatos).'],consejo:'Es mejor cultivarla en el huerto que arrancarla en el monte.',conserva:'12–18 meses.'}
],
sobre:{hay:'Una sobredosis grande (unos 20 g de raíz de una vez) ha dado síntomas leves que se resolvieron en un día. El riesgo mayor es mezclarla con alcohol, sedantes o somníferos, o conducir con sueño.',sintomas:'Cansancio, mareo, dolor de barriga, opresión en el pecho, temblor en las manos y pupilas dilatadas.',consecuencias:'Suele ser leve, pero con alcohol o somníferos puede deprimir la respiración.',hacer:['Si no se le puede despertar o respira mal: 112.','Deja de tomarla y no conduzcas.','Si ha tomado mucha cantidad o la ha mezclado con alcohol o pastillas, llama al 91 562 04 20.'],frenar:'Suspender; los síntomas ceden en menos de 24 horas.'},
fuente:'Según la EMA (HMPC), la raíz de valeriana en infusión es de uso tradicional para nervios leves y sueño desde 12 años; consultar si sigue tras 2 semanas; no conducir. Sobredosis descrita de unos 20 g con síntomas leves.'};

window.REM['llorer']={
resumen:'Digestivo y contra los gases después de comer; condimento.',
dosis:{adulto:'Infusión: 1–2 hojas secas (0,5–1 g) en 200 ml, después de comer, hasta 2 veces al día.',max:'2 g de hoja seca al día (2 tazas de 1 g), de forma ocasional.',ninos:'Como condimento, sí (retirando la hoja). Como remedio, no.',duracion:'Uso puntual. Si las molestias duran más de 2 semanas, consulta.',inter:'No como remedio en embarazo ni lactancia. Antes de nada, comprueba que es laurel y no laurel cerezo ni adelfa.'},
recetas:[
{t:'Infusión digestiva de laurel',para:'Pesadez y gases tras una comida copiosa',ing:['1–2 hojas secas de laurel','200 ml de agua','Una tira de piel de limón (opcional)'],pasos:['Parte las hojas en trozos y ponlas con la piel de limón.','Vierte el agua recién hervida y tapa 10 minutos.','Cuela y tómala después de comer.'],consejo:'Parte una hoja y huélela antes de usar: debe oler a laurel de cocina, nunca a almendra amarga.',conserva:'Recién hecha.'},
{t:'Laurel en legumbres y guisos',para:'Cocina más digestiva',ing:['1–2 hojas por olla'],pasos:['Añade las hojas al principio de la cocción.','Retíralas antes de servir.'],consejo:'No te comas la hoja: es dura y puede herir la garganta.',conserva:'Como el guiso.'},
{t:'Aceite de laurel para masaje',para:'Músculos cansados (uso externo)',ing:['20 hojas secas troceadas','250 ml de aceite de oliva'],pasos:['Cubre las hojas con el aceite en un frasco.','Déjalo 3–4 semanas en sitio templado, agitando a menudo.','Filtra y etiqueta «uso externo».'],consejo:'Prueba antes en un trocito de piel: puede irritar. Solo con hoja seca.',conserva:'12 meses.'},
{t:'Secar las hojas',para:'Reserva para cocina e infusiones',ing:['Hojas adultas sanas'],pasos:['Límpialas con un paño.','Sécalas a la sombra entre dos papeles con un poco de peso para que no se rícen.','Guárdalas en tarro cuando estén secas pero aún verdes.'],consejo:'Las hojas muy viejas o marrones pierden aroma.',conserva:'12 meses.'}
],
sobre:{hay:'El laurel de cocina no es tóxico en las cantidades normales. Los peligros son confundirlo con el laurel cerezo (cianuro) o con la adelfa (mortal), y tragar una hoja entera.',sintomas:'Laurel cerezo: dolor de cabeza, mareo, ahogo, aliento a almendra amarga, confusión y convulsiones, a veces en minutos. Adelfa: vómitos, diarrea, pulso lento o irregular, mareo y desmayo. Hoja entera tragada: dolor al tragar o en el pecho.',consecuencias:'Las dos confusiones pueden ser mortales.',hacer:['Si sospechas laurel cerezo o adelfa, o hay ahogo, convulsiones, pulso muy lento o desmayo: 112 ya.','No provoques el vómito. Guarda la planta o la hoja.','Si hay dudas sobre qué planta era, llama al 91 562 04 20 aunque no haya síntomas.'],frenar:'Las dos intoxicaciones tienen tratamiento en el hospital (antídoto del cianuro; anticuerpos para la adelfa): llamar enseguida es lo que salva.'},
fuente:'No hay monografía de la EMA para el laurel: dosis tradicionales prudentes. La confusión con el laurel cerezo está documentada (Malaspina y cols., Toxins, 2022).'};

/* ===== Pack 10: plantas nuevas de huerto y terraza ===== */
window.NEWPL.push(
{id:'marialluisa',ca:'Marialluïsa',es:'Hierba luisa',sci:'Aloysia citrodora (Lippia citriodora)',fam:'Verbenáceas',col:'#e9e1f2',risk:1,tags:['rel','dig'],parts:'Hojas',harv:[6,7,8,9],flor:[7,8,9],
hab:'Arbusto cultivado en huertos, patios y jardines de toda Cataluña; de origen sudamericano, no crece silvestre.',
keys:['Arbusto de 1–3 m que pierde la hoja en invierno','Hojas estrechas y alargadas, en grupos de 3 en cada nudo','Al frotarlas huelen intensamente a limón','Flores diminutas blanco-lila en espigas finas a finales de verano'],
conf:'Se distingue por las hojas de tres en tres con fuerte olor a limón. La tarongina (melisa) también huele a limón, pero es una hierba baja de hojas anchas y dentadas, de dos en dos.',
rec:'Corta ramitas en verano, antes o durante la floración, y separa las hojas. Sécalas a la sombra: conservan muy bien el aroma.',
prep:'Infusión de hojas, después de comer o antes de dormir.',
uses:'Digestiones pesadas, nervios leves y dificultad para dormir.',
cult:'Sol, suelo drenante y abrigo del frío: con heladas fuertes, en maceta que se pueda proteger. Por esquejes en primavera. Poda corta a finales de invierno.',
cul:'Llegó de América y se hizo imprescindible en las masías: es una de las hierbas habituales de la ratafía catalana.',
prec:'Puede dar sueño: si te pasa, no conduzcas. Segura en dosis normales en adultos. Como remedio, no en menores de 12 años, embarazo ni lactancia. Puede irritar el estómago si se toma muy concentrada.',
prob:['digestion','nervios','sueno'],ci:{emb:'x',lact:'x',nin:'x',sed:'p'},
tr:{porte:['arbusto'],flor:['blanca','lila'],umb:['no'],hoja:['lineal','entera'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada']}},
{id:'aloe',ca:'Àloe vera',es:'Aloe vera (sábila)',sci:'Aloe vera (A. barbadensis)',fam:'Asfodeláceas',col:'#f2b53c',risk:2,tags:['piel'],parts:'Gel transparente del interior de la hoja (solo uso externo)',harv:[1,2,3,4,5,6,7,8,9,10,11,12],flor:[1,2,3],
hab:'Cultivada en macetas y jardines; en la costa catalana se ve asilvestrada en algunos taludes soleados.',
keys:['Roseta de hojas gruesas, carnosas y verde grisáceo, con dientecillos blandos en el borde','Al cortar la hoja: un gel transparente dentro y un jugo amarillo justo bajo la piel','Espiga de flores amarillas tubulares en invierno o primavera','Sin tallo o con tallo muy corto'],
conf:'La pita o agave (Agave americana), muy común en la costa, es mucho más grande, de hojas rígidas con espinas duras en el borde y la punta; su jugo irrita mucho la piel. Hay otros aloes de jardín (como Aloe arborescens) que no son la aloe vera: usa solo plantas que sepas que lo son.',
rec:'Corta una hoja exterior, adulta, por la base. Déjala de pie 10–15 minutos para que escurra el jugo amarillo (látex) y tíralo. Luego pela la hoja y saca solo el gel transparente.',
prep:'Gel fresco aplicado sobre la piel; gel conservado en la nevera.',
uses:'Quemaduras leves y quemadura solar, piel irritada y pequeñas rozaduras (uso externo).',
cult:'Sol o mucha luz, sustrato de cactus muy drenante y poco riego (dejar secar la tierra entre riegos). Protegerla de heladas. Se multiplica por los hijuelos que salen a su alrededor.',
cul:'Se ha usado desde la Antigüedad para las quemaduras; en muchas casas hay una maceta en la cocina.',
prec:'Solo uso externo. No te bebas el jugo ni comas la hoja: el látex amarillo es un laxante fuerte e irritante (la UE prohibió en 2021 los alimentos con estos compuestos). No sobre heridas profundas o quemaduras grandes. Prueba antes en un trocito de piel: puede dar alergia.',
prob:['quemaduras','piel'],ci:{emb:'p',lact:'p'},
tr:{porte:['roseta'],flor:['amarilla','naranja'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['espinas','no'],hab:['cultivada','seco']}},
{id:'alfabrega',ca:'Alfàbrega',es:'Albahaca',sci:'Ocimum basilicum',fam:'Lamiáceas',col:'#f4f0f6',risk:1,tags:['dig','coc'],parts:'Hojas',harv:[6,7,8,9],flor:[7,8,9],
hab:'Cultivada en huertos y macetas en verano; no crece silvestre.',
keys:['Hierba anual de 20–60 cm, tallo cuadrado','Hojas opuestas, ovaladas, brillantes y algo abombadas','Olor dulce e intenso al tocarla','Flores pequeñas blancas o rosadas en espigas por pisos'],
conf:'Inconfundible por el olor. No hay confusiones tóxicas habituales.',
rec:'Pellizca las puntas de los tallos antes de que florezca: así la planta ramifica y da más hojas. Mejor fresca que seca.',
prep:'Fresca en la cocina; infusión de hojas después de comer.',
uses:'Digestiones pesadas y gases; condimento.',
cult:'Sol, calor, riego regular sin encharcar. Siembra en primavera cuando ya no hiela; muere con el primer frío. Quita las flores para alargar la cosecha.',
cul:'Es tradición tener una maceta de alfàbrega en la ventana o el balcón en verano: se dice que su olor ahuyenta los mosquitos.',
prec:'En la cocina, sin problema. Como remedio, solo adultos y de forma ocasional: contiene estragol, por lo que la EMA pide reducir su uso medicinal en niños, embarazo y lactancia. El aceite esencial, nunca por boca.',
prob:['digestion','gases'],ci:{emb:'x',lact:'x',nin:'x',ado:'x',lab:'x'},
tr:{porte:['hierba'],flor:['blanca','rosa'],umb:['no'],hoja:['entera'],olor:['si'],cuad:['si'],def:['no'],hab:['cultivada']}}
);
window.PACKS.push({n:10,fecha:'2026-12-11 03:00',titulo:'Del huerto y la terraza',ids:['marialluisa','aloe','alfabrega'],nota:'Tres plantas que no se recogen en el monte sino que se cultivan: la hierba luisa para la digestión y el sueño, el aloe solo por fuera, y la albahaca, más cocina que remedio.'});

window.REM['marialluisa']={
resumen:'Digestiones pesadas, nervios leves y dificultad para dormir.',
dosis:{adulto:'Infusión: 1–1,5 g de hoja seca (1–2 cucharaditas) en 150 ml. Para dormir, media hora antes de acostarte; para la digestión, después de comer, hasta 3 al día.',max:'4,5 g de hoja seca al día (3 tazas de 1,5 g).',ninos:'No recomendada como remedio en menores de 12 años.',duracion:'Si los síntomas duran más de 2 semanas, consulta.',inter:'Puede dar sueño: si te pasa, no conduzcas. Embarazo y lactancia: no recomendada como remedio por falta de datos.'},
recetas:[
{t:'Infusión de sobremesa',para:'Pesadez y gases',ing:['1–2 cucharaditas de hoja seca (o 6–8 hojas frescas)','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre las hojas.','Tapa y deja 5–10 minutos.','Cuela y tómala después de comer.'],consejo:'Combina muy bien con herba sana o con una rodaja de limón.',conserva:'Recién hecha; fría, 24 h en la nevera.'},
{t:'Infusión para dormir',para:'Nervios y dificultad para conciliar el sueño',ing:['1 cucharadita de hoja seca','½ cucharadita de tarongina o til·la (opcional)','150 ml de agua'],pasos:['Prepara la infusión tapada 10 minutos.','Cuela.','Tómala media hora antes de acostarte.'],consejo:'Sola ya relaja; con tarongina o tila, un poco más.',conserva:'Recién hecha.'},
{t:'Limonada de hierba luisa',para:'Bebida fresca de verano',ing:['Un puñado de hojas frescas','1 litro de agua','Zumo de 2 limones','Miel o azúcar al gusto'],pasos:['Prepara una infusión con el agua recién hervida y las hojas, tapada 10 minutos.','Cuela, endulza y deja enfriar.','Añade el zumo de limón y sirve con hielo.'],consejo:'La miel, nunca a menores de 1 año.',conserva:'3 días en la nevera.'},
{t:'Secar la hierba luisa',para:'Reserva de invierno (la planta pierde las hojas)',ing:['Ramitas cortadas a finales de verano'],pasos:['Cuélgalas en manojos a la sombra.','A la semana, separa las hojas de los tallos.','Guárdalas enteras en tarro.'],consejo:'Aprovecha la poda de otoño para secar una buena reserva.',conserva:'12 meses, conserva muy bien el aroma.'}
],
sobre:{hay:'No se han descrito sobredosis. Muy concentrada puede irritar el estómago.',sintomas:'Ardor, náuseas o somnolencia.',consecuencias:'Leves y pasajeras.',hacer:['Si hay dificultad para respirar, hinchazón de cara o labios o desmayo: 112.','Deja de tomarla y bebe agua a sorbos.','Si un niño ha tomado mucha cantidad o los síntomas no mejoran: 91 562 04 20.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre hoja de hierba luisa (2020): infusión para estrés leve, sueño y molestias digestivas en adolescentes y adultos; no recomendada en embarazo y lactancia.'};

window.REM['aloe']={
resumen:'Solo uso externo: quemaduras leves y quemadura solar, piel irritada y pequeñas rozaduras.',
dosis:{adulto:'Una capa fina de gel sobre la piel limpia, 2–3 veces al día.',max:'No se toma por boca.',ninos:'En la piel de niños, prueba antes en un trocito; no en bebés sin consejo del pediatra.',duracion:'Si una quemadura no mejora en 2–3 días, se infecta o hace ampollas grandes, al médico.',inter:'No te bebas el jugo ni comas la hoja: el látex amarillo es un laxante muy fuerte y la UE prohibió en 2021 los alimentos con estos compuestos. En embarazo y lactancia, solo en la piel.'},
recetas:[
{t:'Gel fresco para quemaduras',para:'Quemadura leve ya enfriada o quemadura solar',ing:['Una hoja exterior de aloe vera'],pasos:['Primero enfría la quemadura bajo agua del grifo 10–20 minutos.','Corta la hoja, déjala de pie 10–15 minutos para que escurra el jugo amarillo y tíralo; enjuaga la hoja.','Pela la piel verde con un cuchillo y aplica solo el gel transparente en capa fina.'],consejo:'Nunca en quemaduras grandes, profundas, en la cara de niños o con ampollas rotas: eso necesita médico. Si escuece o enrojece más, lávalo y no lo uses.',conserva:'El trozo de hoja abierto, 2–3 días en la nevera envuelto en film.'},
{t:'Gel de aloe para la nevera',para:'Tenerlo listo varios días',ing:['2 hojas grandes','Unas gotas de zumo de limón','Tarrito de vidrio limpio'],pasos:['Escurre el látex de las hojas como se explica arriba y pélalas.','Tritura el gel con unas gotas de limón.','Guárdalo en el tarrito, en la nevera.'],consejo:'Frío alivia más. Sin conservantes se estropea pronto: si cambia de color u olor, tíralo.',conserva:'1 semana en la nevera; en cubitos, 1 mes congelado.'},
{t:'Cuidar y multiplicar la planta',para:'Tener aloe siempre',ing:['Maceta con sustrato de cactus','Hijuelos de la planta madre'],pasos:['Separa los hijuelos que salen junto a la planta cuando tengan 4–5 hojas.','Deja secar la herida un día y plántalos.','Riega poco: solo cuando la tierra esté seca.'],consejo:'El exceso de riego la pudre. En invierno, protégela de las heladas.',conserva:'—'}
],
sobre:{hay:'El gel en la piel no tiene sobredosis. El peligro es tomar el jugo o la hoja entera, por el látex laxante.',sintomas:'Por boca: retortijones fuertes, diarrea, a veces con sangre, y pérdida de potasio (debilidad, calambres, palpitaciones). En la piel: picor o enrojecimiento en alérgicos.',consecuencias:'Tomado varios días puede deshidratar y alterar el ritmo del corazón por falta de potasio, sobre todo en niños, mayores o con medicación del corazón.',hacer:['Si hay sangre en las heces, gran debilidad o palpitaciones: 112.','Deja de tomarlo y bebe líquidos con sales (suero oral de farmacia).','Si un niño se ha comido una hoja o bebido el jugo, llama al 91 562 04 20. No provoques el vómito.','Reacción en la piel: lava con agua y no lo vuelvas a usar.'],frenar:'Suspender y rehidratarse; el médico repone el potasio si hace falta.'},
fuente:'Aloe vera para uso externo. El látex (jugo amarillo) es laxante y la UE prohibió en 2021 los alimentos con derivados hidroxiantracénicos del aloe (Reglamento UE 2021/468).'};

window.REM['alfabrega']={
resumen:'Digestiones pesadas y gases; sobre todo, condimento.',
dosis:{adulto:'Infusión ocasional: 1 cucharadita de hoja seca (o 6–8 hojas frescas) en 150 ml, después de comer, como mucho 2 al día y unos pocos días.',max:'2 g de hoja seca al día (2 tazas de 1 g), uso ocasional.',ninos:'Como alimento, sí. Como remedio, no (por el estragol).',duracion:'Unos días. Si las molestias duran más de 1 semana, consulta.',inter:'Como remedio, no en embarazo ni lactancia (estragol). Evítala si tienes alergia a las labiadas. El aceite esencial, nunca por boca.'},
recetas:[
{t:'Infusión de sobremesa',para:'Pesadez y gases',ing:['6–8 hojas frescas o 1 cucharadita seca','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre las hojas.','Tapa y deja 5 minutos.','Cuela y tómala después de comer.'],consejo:'Uso ocasional en adultos. Combina con herba sana.',conserva:'Recién hecha.'},
{t:'Pesto clásico',para:'Cocina',ing:['50 g de hojas frescas','30 g de piñones','1 diente de ajo','50 g de queso parmesano rallado','100 ml de aceite de oliva','Sal'],pasos:['Tritura las hojas con el ajo y los piñones.','Añade el queso y, poco a poco, el aceite.','Sala al gusto.'],consejo:'Guárdalo cubierto de una capa de aceite y en la nevera.',conserva:'3–4 días en la nevera; 3 meses congelado en cubitos.'},
{t:'Conservar la albahaca',para:'Tener aroma fuera de temporada',ing:['Hojas frescas','Aceite de oliva','Cubitera'],pasos:['Pica las hojas.','Repártelas en la cubitera y cúbrelas de aceite.','Congela y guarda los cubitos en una bolsa con fecha.'],consejo:'Mejor que secarla: seca pierde casi todo el aroma. No hagas aceite de albahaca fresca a temperatura ambiente (riesgo de botulismo).',conserva:'3 meses congelada.'}
],
sobre:{hay:'Como alimento no hay riesgo. El aceite esencial sí es tóxico si se toma.',sintomas:'Aceite esencial: náuseas, vómitos, somnolencia; en niños, convulsiones. Infusión en exceso: molestias de estómago.',consecuencias:'El exceso de infusión es leve; el aceite esencial tragado es una urgencia en niños.',hacer:['Si hay convulsiones, desmayo o dificultad para respirar: 112.','Deja de tomarla.','Si alguien ha tragado aceite esencial, llama al 91 562 04 20. No provoques el vómito.'],frenar:'Suspender.'},
fuente:'No hay monografía de la EMA para la albahaca. La EMA recomienda reducir la exposición medicinal al estragol en niños, embarazo y lactancia.'};

/* ===== Pack 11: olivo, cardo mariano, agrimonia ===== */
window.NEWPL.push(
{id:'olivera',ca:'Olivera',es:'Olivo (hoja)',sci:'Olea europaea',fam:'Oleáceas',col:'#e8e6c9',risk:2,tags:['diu'],parts:'Hojas',harv:[1,2,3,11,12],flor:[4,5,6],
hab:'Cultivada en toda la Cataluña mediterránea; el acebuche (ullastre), su forma silvestre, en matorrales de costa.',
keys:['Árbol de tronco retorcido, perenne','Hojas estrechas y lanceoladas, verde grisáceo arriba y plateadas debajo, de dos en dos','Flores pequeñas blanquecinas en racimos en primavera','Frutos: las aceitunas'],
conf:'Se reconoce por sus hojas pequeñas (3–8 cm), de dos en dos y plateadas por debajo. La adelfa (baladre), mortal y muy plantada, tiene hojas mucho más largas (10–20 cm), verdes por las dos caras y de tres en tres: no la confundas en jardines.',
rec:'Aprovecha las hojas de la poda de invierno, de árboles no tratados con fitosanitarios. Sécalas a la sombra.',
prep:'Decocción de hoja seca.',
uses:'Retención leve de líquidos (tras descartar el médico otras causas).',
cult:'Sol pleno, suelo drenante, muy resistente a la sequía. Poda de formación en invierno.',
cul:'Símbolo del Mediterráneo; las ramas de olivo, como las de llorer, se bendicen el Diumenge de Rams.',
prec:'Solo adultos y no más de 1 semana sin consejo. Puede bajar la tensión y el azúcar: precaución con medicación para la tensión o la diabetes. No en embarazo ni lactancia. Si te han indicado beber poco, no la uses.',
prob:['liquidos'],ci:{emb:'x',lact:'x',nin:'x',cor:'p',diab:'p',ren:'x',diur:'p',ado:'x'},
tr:{porte:['arbol'],flor:['blanca'],umb:['no'],hoja:['entera','lineal'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada','seco']}},
{id:'card-maria',ca:'Card marià',es:'Cardo mariano',sci:'Silybum marianum',fam:'Asteráceas',col:'#b56bbf',risk:2,tags:['dig'],parts:'Frutos (semillas)',harv:[7,8],flor:[5,6,7],
hab:'Márgenes de caminos, solares, campos abandonados y alrededores de corrales, en zonas bajas y secas.',
keys:['Cardo grande de 0,5–1,5 m','Hojas grandes, brillantes, con las nervaduras manchadas de blanco como mármol y espinas en el borde','Cabezuelas grandes púrpura rodeadas de brácteas con espinas fuertes','Frutos negros o pardos brillantes con un vilano blanco'],
conf:'PELIGRO: el cardo de liga (Carlina gummifera, antes Atractylis), muy raro o ausente en Cataluña pero frecuente en Valencia, Baleares y el sur, es una roseta de hojas espinosas pegada al suelo, sin tallo, con una cabezuela rosada en el centro; su raíz es mortal. El card marià tiene tallo alto cuando florece, pero el primer año y en primavera también es una roseta pegada al suelo: entonces la única clave fiable son las hojas brillantes jaspeadas de BLANCO a lo largo de los nervios. Sin ese jaspeado, no es card marià. Otros cardos (Onopordum, Cirsium) no tienen esas manchas blancas.',
rec:'Con guantes gruesos, corta las cabezuelas cuando están secas y empiezan a soltar el vilano; sacúdelas en una bolsa y separa las semillas. Tamízalas para quitar pelos y restos.',
prep:'Semillas machacadas en decocción.',
uses:'Digestiones pesadas y sensación de hartazgo, como apoyo a la función del hígado.',
cult:'Sol, cualquier suelo; bianual. Siembra en otoño y se resiembra sola. Con espinas: lejos de zonas de paso.',
cul:'Su nombre recuerda la leyenda de que las manchas blancas de sus hojas son gotas de leche de la Virgen María.',
prec:'Solo adultos. Antes de usarlo para molestias digestivas o del hígado, que el médico descarte una enfermedad. Contraindicado con alergia a las compuestas. No en embarazo ni lactancia. Puede ablandar las heces.',
prob:['digestion'],ci:{emb:'x',lact:'x',nin:'x',comp:'x',hig:'p',ado:'x'},
tr:{porte:['hierba'],flor:['lila','rosa'],umb:['no'],hoja:['lobulada'],olor:['no'],cuad:['no'],def:['espinas'],hab:['ruderal']}},
{id:'agrimonia',ca:'Agrimònia',es:'Agrimonia',sci:'Agrimonia eupatoria',fam:'Rosáceas',col:'#f2c41a',risk:1,tags:['dig','piel'],parts:'Sumidades floridas',harv:[6,7,8],flor:[6,7,8],
hab:'Márgenes de caminos y bosques, prados y ribazos, de zonas bajas a la montaña media.',
keys:['Planta de 30–100 cm, peluda','Hojas compuestas, con folíolos grandes y dentados alternando con otros diminutos','Espigas largas y finas de flores amarillas de 5 pétalos','Frutos con ganchitos que se enganchan a la ropa'],
conf:'No la confundas por el nombre con el eupatori o canyamera (Eupatorium cannabinum), de flores rosadas en ramilletes y lugares húmedos: es tóxico para el hígado. La agrimonia tiene espigas amarillas y frutos con ganchitos.',
rec:'Corta las sumidades en flor en verano y sécalas a la sombra en manojos.',
prep:'Infusión para tomar, gargarismos y compresas.',
uses:'Diarrea leve; gargarismos para boca y garganta; compresas para pequeñas heridas e irritaciones.',
cult:'Sol o semisombra, suelo normal. Por semilla o división; perenne y rústica.',
cul:'Fue una hierba de botiquín muy popular para las heridas; su nombre se ha relacionado con el rey Mitrídates Eupátor.',
prec:'Solo a partir de 12 años. Si la diarrea dura más de 3 días, o hay fiebre, sangre o mucho decaimiento, al médico. No en embarazo ni lactancia como remedio. Por sus taninos, sepárala de otros medicamentos.',
prob:['diarrea','boca','garganta','heridas','piel'],ci:{emb:'x',lact:'x',nin:'x',med:'p'},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['compuesta'],olor:['no','si'],cuad:['no'],def:['no'],hab:['bosque','ruderal']}}
);
window.PACKS.push({n:11,fecha:'2026-12-11 03:30',titulo:'Olivo, cardo mariano y agrimonia',ids:['olivera','card-maria','agrimonia'],nota:'Tres plantas del paisaje mediterráneo: la hoja de olivo para la retención leve, el cardo mariano para la digestión pesada (con su confusión mortal con el cardo de liga) y la agrimonia, astringente.'});

window.REM['olivera']={
resumen:'Retención leve de líquidos, después de que el médico haya descartado otras causas.',
dosis:{adulto:'Decocción: 1 cucharada de hoja seca troceada (unos 3–4 g) en 250 ml, 2–3 veces al día, bebiendo además agua suficiente.',max:'12 g de hoja seca al día (3 tazas de 4 g).',ninos:'Solo adultos.',duracion:'Si la retención dura más de 1 semana o empeora, al médico.',inter:'Puede sumar efecto a la medicación para la tensión y la diabetes. No si te han indicado beber poco (corazón o riñón). No en embarazo ni lactancia.'},
recetas:[
{t:'Decocción de hoja de olivo',para:'Retención leve de líquidos',ing:['1 cucharada de hoja seca troceada','250 ml de agua'],pasos:['Pon la hoja en el agua fría y lleva a ebullición.','Hierve 5–10 minutos a fuego bajo y deja reposar 10 tapado.','Cuela y tómala hasta 3 veces al día.'],consejo:'Es muy amarga. Si tomas pastillas para la tensión, controla la tensión estos días.',conserva:'24 h en la nevera.'},
{t:'Secar las hojas de la poda',para:'Reserva',ing:['Ramitas de la poda de invierno'],pasos:['Usa solo árboles no tratados con fitosanitarios.','Separa las hojas sanas y sécalas a la sombra en capa fina.','Cuando crujan, trocéalas y guárdalas en tarro.'],consejo:'Lava antes las hojas si hay polvo de camino.',conserva:'12 meses.'}
],
sobre:{hay:'No se han descrito intoxicaciones. Con mucha cantidad o con medicación puede bajar demasiado la tensión o el azúcar.',sintomas:'Mareo al levantarse, debilidad, sudor frío o temblor; molestias de estómago.',consecuencias:'Caídas por mareo; bajada de azúcar en diabéticos medicados.',hacer:['Si hay desmayo, confusión o convulsiones: 112. Si está consciente y es diabético, dale azúcar.','Si el malestar es intenso o se ha tomado mucha cantidad, llama al 91 562 04 20 (Información Toxicológica, 24 h). No provoques el vómito.','Deja de tomarla y túmbate si te mareas.','Si tomas medicación para la tensión o la diabetes, coméntalo con tu médico.'],frenar:'Suspender; los efectos ceden en horas.'},
fuente:'Según la EMA (HMPC), la hoja de olivo es de uso tradicional para favorecer la eliminación de agua en la retención leve, solo en adultos, tras descartar enfermedades graves y consultando si dura más de 1 semana.'};

window.REM['card-maria']={
resumen:'Digestiones pesadas y sensación de hartazgo; apoyo a la función del hígado, después de que el médico descarte una enfermedad.',
dosis:{adulto:'Decocción: 1 cucharadita de semillas recién machacadas (unos 3 g) en 150 ml, 3 veces al día, 30 minutos antes de comer.',max:'10 g de semillas al día (3 tazas de 3–3,5 g).',ninos:'Solo adultos.',duracion:'Si las molestias duran más de 2 semanas, consulta. Nunca en lugar de un diagnóstico si hay ictericia (piel amarilla), dolor fuerte o fiebre.',inter:'Contraindicado con alergia a las compuestas. No en embarazo ni lactancia. Puede ablandar las heces.'},
recetas:[
{t:'Decocción de semillas',para:'Pesadez y digestión lenta',ing:['1 cucharadita de semillas','150 ml de agua'],pasos:['Machaca las semillas en un mortero justo antes.','Hiérvelas en el agua 5 minutos y deja reposar 10 tapado.','Cuela y tómala antes de las comidas.'],consejo:'Sus principios pasan poco al agua: la infusión es suave. Para algo más eficaz, el médico o farmacéutico pueden indicar un preparado estandarizado.',conserva:'Recién hecha.'},
{t:'Recoger las semillas sin pincharse',para:'Reserva',ing:['Cabezuelas secas de verano','Guantes gruesos','Bolsa de papel'],pasos:['Comprueba la planta: alta, con hojas manchadas de blanco.','Corta las cabezuelas secas y sacúdelas dentro de la bolsa.','Separa las semillas de los pelos con un colador y sécalas unos días.'],consejo:'Nunca recojas raíces de cardos de roseta pegada al suelo: puede ser el cardo de liga, mortal.',conserva:'Enteras, 2 años en tarro.'},
{t:'Pencas tiernas en la cocina',para:'Verdura de primavera',ing:['Hojas jóvenes de primavera','Guantes'],pasos:['Corta las hojas jóvenes y quítales las espinas con tijeras.','Pela el nervio central y córtalo en trozos.','Cuécelos como las pencas de acelga.'],consejo:'Solo de plantas con todas las hojas jaspeadas de blanco. Nunca de rosetas sin manchas blancas, ni la raíz de ningún cardo.',conserva:'Como cualquier verdura.'}
],
sobre:{hay:'No se han descrito sobredosis graves. Puede dar diarrea leve, molestias de estómago, dolor de cabeza o alergia. El gran peligro es confundirlo con el cardo de liga.',sintomas:'Card marià: heces blandas, náuseas, picor o ronchas. Cardo de liga (Atractylis): vómitos, dolor abdominal, convulsiones, bajada de azúcar y fallo del hígado y los riñones, a veces en pocas horas.',consecuencias:'El exceso de card marià es leve. El cardo de liga es mortal.',hacer:['Si sospechas cardo de liga o hay vómitos intensos, convulsiones o somnolencia: 112 ya.','No provoques el vómito y guarda la planta.','Alergia leve o diarrea: deja de tomarlo y bebe agua.','Si solo dudas de qué planta era, llama al 91 562 04 20 (Información Toxicológica, 24 h) aunque no haya síntomas.'],frenar:'El cardo de liga no tiene antídoto: se trata en el hospital; llamar pronto salva vidas.'},
fuente:'Según la EMA (HMPC), el fruto de cardo mariano es de uso tradicional para las digestiones pesadas y apoyar la función hepática tras descartar enfermedad grave; puede dar alergia, dolor de cabeza y molestias digestivas.'};

window.REM['agrimonia']={
resumen:'Diarrea leve; gargarismos para boca y garganta; compresas para pequeñas heridas y piel irritada.',
dosis:{adulto:'Infusión: 2–3 g de sumidad seca (1–2 cucharaditas) en 250 ml, hasta 3 veces al día. Gargarismos y compresas: el doble de concentrada.',max:'9 g de sumidad seca al día (3 tazas de 3 g).',ninos:'Solo a partir de 12 años.',duracion:'Diarrea: si dura más de 3 días, al médico. Boca, garganta o piel: si dura más de 1 semana, consulta.',inter:'Por sus taninos, tómala separada al menos 1 hora de otros medicamentos. No en embarazo ni lactancia como remedio.'},
recetas:[
{t:'Infusión para la diarrea leve',para:'Diarrea sin fiebre ni sangre',ing:['1–2 cucharaditas de sumidad seca','250 ml de agua'],pasos:['Vierte el agua recién hervida sobre la planta.','Tapa y deja 10 minutos.','Cuela y tómala a sorbos, hasta 3 al día.'],consejo:'Lo más importante en una diarrea es beber: suero oral de farmacia o agua con sales. Si hay fiebre, sangre, mucho decaimiento o dura más de 3 días, al médico.',conserva:'Recién hecha.'},
{t:'Gargarismos de agrimonia',para:'Garganta irritada, encías, aftas',ing:['1 cucharada de sumidad seca','200 ml de agua'],pasos:['Prepara una infusión concentrada, tapada 10 minutos.','Cuela y deja templar.','Haz gárgaras 3–4 veces al día y escupe.'],consejo:'Es astringente: deja la boca seca un rato, es normal.',conserva:'Del día.'},
{t:'Compresas para la piel',para:'Pequeñas heridas e irritaciones',ing:['1 cucharada de sumidad seca','200 ml de agua','Gasas limpias'],pasos:['Prepara la infusión concentrada y cuela con filtro fino.','Déjala enfriar.','Aplica una gasa empapada 10 minutos, 2–3 veces al día.'],consejo:'Limpia antes la herida con agua y jabón. No en heridas profundas o infectadas.',conserva:'24 h en la nevera.'}
],
sobre:{hay:'No se han descrito sobredosis ni efectos adversos. En mucha cantidad, los taninos pueden estreñir o irritar el estómago.',sintomas:'Estreñimiento, ardor o náuseas. Si en realidad era eupatori: daño del hígado días o semanas después (cansancio, piel amarilla).',consecuencias:'Leves al dejarla; la confusión con eupatori es seria.',hacer:['Deja de tomarla.','Si hay hinchazón de cara o dificultad para respirar: 112.','Molestias leves: agua y dieta blanda.','Si sospechas que era eupatori, llama al 91 562 04 20 aunque no haya síntomas.'],frenar:'Suspender.'},
fuente:'Según la EMA (HMPC), la agrimonia es de uso tradicional por boca para la diarrea leve, en gargarismos para boca y garganta y en la piel para pequeñas heridas, desde 12 años; consultar si la diarrea dura más de 3 días o lo demás más de 1 semana.'};

/* ===== Pack 12: bardana, fumaria, lúpulo ===== */
window.NEWPL.push(
{id:'bardana',ca:'Bardana (llapassa)',es:'Bardana',sci:'Arctium lappa, A. minus',fam:'Asteráceas',col:'#b56bbf',risk:2,tags:['dig','diu'],parts:'Raíz',harv:[9,10],flor:[7,8],
hab:'Márgenes de caminos, bordes de bosque húmedo, solares y alrededores de masías, sobre todo en la montaña media.',
keys:['Planta grande (1–2 m) el segundo año; el primero solo una roseta','Hojas basales enormes, en forma de corazón, verdes arriba y blanquecinas y algodonosas debajo','Cabezuelas púrpura rodeadas de brácteas con ganchos que se pegan a la ropa (los «llapassots»)','Raíz larga y gruesa, marrón por fuera y blanca por dentro'],
conf:'PELIGRO: se han descrito intoxicaciones por «té de bardana» contaminado con raíz de belladona (Atropa belladonna), mortal. Recoge la raíz solo de plantas que hayas visto con sus hojas blanquecinas por debajo y sus cabezuelas con ganchos. Y la roseta de la dedalera (Digitalis), muy tóxica, también tiene el envés blanquecino y peludo: ese rasgo solo NO basta. La bardana reúne a la vez: hojas ENORMES (30–50 cm) con la base en forma de CORAZÓN, un rabillo largo y grueso y, cerca, tallos secos del año anterior con llapassots. La dedalera tiene hojas más estrechas que se van estrechando hacia el rabillo, sin base de corazón; la belladona, hojas ovaladas verdes por las dos caras y bayas negras brillantes. Si no ves todas las claves de la bardana, no arranques la raíz: cómprala.',
rec:'Raíz de plantas de primer año (solo roseta, sin tallo floral) en otoño, y solo en un sitio donde hayas visto bardana florida con llapassots el verano anterior. Comprueba en cada roseta las hojas enormes con base de corazón y envés blanquecino. Cava hondo, lava, corta en rodajas y seca. Si dudas, compra la raíz.',
prep:'Decocción de raíz seca.',
uses:'Falta de apetito; tradicionalmente, depurativa y diurética.',
cult:'Sol o semisombra, suelo profundo y fresco. Siembra en primavera; la raíz se cosecha ese mismo otoño.',
cul:'Sus cabezuelas con ganchos inspiraron el velcro. En Japón la raíz se come como verdura (gobo).',
prec:'Solo adultos. Contraindicada con alergia a las compuestas. No en embarazo ni lactancia. Puede bajar el azúcar: precaución con medicación para la diabetes.',
prob:['digestion','liquidos'],ci:{emb:'x',lact:'x',nin:'x',comp:'x',diab:'p',ado:'x',diur:'p'},
tr:{porte:['hierba'],flor:['lila','rosa'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['ruderal','bosque']}},
{id:'fumaria',ca:'Fumària (fumaterra)',es:'Fumaria',sci:'Fumaria officinalis',fam:'Papaveráceas',col:'#d88ab5',risk:2,tags:['dig'],parts:'Sumidades floridas',harv:[4,5,6],flor:[3,4,5,6],
hab:'Campos de cultivo, huertos, viñas y márgenes, en zonas bajas y medias.',
keys:['Hierba anual, delicada, de 10–50 cm, verde azulado','Hojas muy divididas en segmentos finos y planos, como de perejil fino','Racimos de flores pequeñas y alargadas, rosadas con la punta púrpura oscura','Frutos como bolitas verdes de una semilla'],
conf:'Otras fumarias (F. capreolata, F. parviflora) son parecidas y se han usado igual, pero la monografía es de F. officinalis. Por las hojas divididas, no la confundas con umbelíferas de flor blanca: la fumaria tiene racimos de florecillas rosadas, no sombrillas.',
rec:'Corta la planta florida en primavera y sécala a la sombra.',
prep:'Infusión de la planta seca.',
uses:'Digestiones pesadas y molestias por mal flujo de la bilis.',
cult:'Crece sola en huertos; no hace falta cultivarla.',
cul:'Su nombre (fumus terrae, «humo de la tierra») viene de su color gris azulado y de que, al arrancarla, se decía que olía a humo.',
prec:'Solo adultos y en curas cortas. No con obstrucción de vías biliares, cálculos o enfermedad del hígado sin consejo médico. No en embarazo ni lactancia. Contiene alcaloides: no superes la dosis.',
prob:['digestion'],ci:{emb:'x',lact:'x',nin:'x',ado:'x',hig:'x'},
tr:{porte:['hierba'],flor:['rosa','lila'],umb:['no'],hoja:['dividida'],olor:['no'],cuad:['no'],def:['no'],hab:['ruderal','cultivada']}},
{id:'llupol',ca:'Llúpol',es:'Lúpulo',sci:'Humulus lupulus',fam:'Cannabáceas',col:'#c8dc8c',risk:2,tags:['rel'],parts:'Conos (inflorescencias femeninas)',harv:[8,9],flor:[7,8],
hab:'Trepadora de riberas, setos y bosques de ribera húmedos; también cultivada.',
keys:['Trepadora que se enrolla en sentido horario, sin zarcillos, con tallos ásperos llenos de pelos en gancho','Hojas opuestas, con 3–5 lóbulos y borde dentado, ásperas','Plantas hembra con «conos» verde amarillento de escamas papiráceas','Polvo amarillo y pegajoso dentro de los conos, de olor intenso'],
conf:'PELIGRO: la carbassina o nueza (Bryonia dioica), muy tóxica, trepa por los mismos setos: tiene zarcillos en espiral, hojas alternas, flores verdosas de 5 pétalos y bayas ROJAS; su raíz es enorme. El lúpulo no tiene zarcillos (se enrosca el tallo) ni bayas, sino conos. La nueza negra (Dioscorea communis), también tóxica, se enrosca igual en los setos, pero tiene hojas enteras en forma de corazón, brillantes, y bayas rojas.',
rec:'Recoge los conos a finales de verano, cuando están secos al tacto y el polvo amarillo es abundante. Sécalos rápido a la sombra y guárdalos en frascos opacos: pierden propiedades con la luz.',
prep:'Infusión de conos; saquito para la almohada.',
uses:'Nervios leves y dificultad para dormir.',
cult:'Sol, suelo fresco y fértil, y un soporte alto para trepar. Por esquejes de rizoma en primavera; necesita plantas hembra para tener conos.',
cul:'Es el aroma y el amargor de la cerveza. Los recolectores de lúpulo tenían fama de quedarse dormidos en el campo.',
prec:'Da sueño: no conduzcas. No con alcohol, sedantes ni somníferos. Solo a partir de 12 años; no en embarazo ni lactancia. Tiene sustancias de efecto parecido a los estrógenos: evítalo si tienes un cáncer o una enfermedad dependiente de hormonas.',
prob:['nervios','sueno'],ci:{emb:'x',lact:'x',nin:'x',sed:'x'},
tr:{porte:['hierba'],flor:['verde'],umb:['no'],hoja:['lobulada'],olor:['si','no'],cuad:['no'],def:['no'],hab:['humedo','bosque','cultivada']}}
);
window.PACKS.push({n:12,fecha:'2026-12-11 04:00',titulo:'Bardana, fumaria y lúpulo',ids:['bardana','fumaria','llupol'],nota:'Dos amargas para la digestión y el lúpulo para dormir. Las tres tienen una confusión seria que conviene conocer: belladona, umbelíferas y carbassina.'});

window.REM['bardana']={
resumen:'Falta de apetito; tradicionalmente, como depurativa y para aumentar la orina.',
dosis:{adulto:'Decocción: 1 cucharadita de raíz seca troceada (2–3 g) en 150 ml, 2–3 veces al día, antes de comer.',max:'9 g de raíz seca al día (3 tazas de 3 g).',ninos:'Solo adultos: la EMA no la recomienda en menores de 18 años.',duracion:'Si los síntomas duran más de 2 semanas, consulta.',inter:'Contraindicada con alergia a las compuestas. No en embarazo ni lactancia. Puede bajar el azúcar.'},
recetas:[
{t:'Decocción de raíz',para:'Abrir el apetito',ing:['1 cucharadita de raíz seca troceada','150 ml de agua'],pasos:['Pon la raíz en agua fría y lleva a ebullición.','Hierve 10 minutos a fuego bajo y deja reposar 10 tapado.','Cuela y tómala 20–30 minutos antes de comer.'],consejo:'Mejor raíz comprada en herbolario o farmacia que recogida, por el riesgo de mezclarla con belladona.',conserva:'24 h en la nevera.'},
{t:'Raíz de bardana como verdura',para:'Cocina (como en Japón)',ing:['Raíz fresca de plantas de primer año, bien identificadas','Zanahoria, aceite, salsa de soja'],pasos:['Raspa la piel y corta la raíz en bastoncitos finos; déjalos en agua para que no se oscurezcan.','Saltéalos con la zanahoria 5–8 minutos.','Aliña con un poco de soja.'],consejo:'Solo de rosetas con hojas enormes en forma de corazón y blanquecinas por debajo, en un sitio donde hayas visto bardana con llapassots: el envés blanquecino solo no basta (la dedalera también lo tiene). Nunca raíces sueltas sin la planta.',conserva:'Recién hecha.'},
{t:'Secar la raíz',para:'Reserva',ing:['Raíces de otoño'],pasos:['Lava con cepillo y corta en rodajas finas.','Seca a la sombra o en el horno a menos de 50 °C con la puerta entreabierta.','Guarda en tarro cuando se parta seca.'],consejo:'Etiqueta bien: «raíz de bardana», fecha y lugar.',conserva:'12–18 meses.'}
],
sobre:{hay:'La bardana en sí tiene pocos efectos adversos. El peligro documentado es la raíz mezclada con belladona.',sintomas:'Bardana: molestias digestivas o alergia. Belladona: boca muy seca, piel roja y caliente, pupilas dilatadas, visión borrosa, pulso rápido, agitación, alucinaciones y confusión.',consecuencias:'La intoxicación por belladona puede ser mortal.',hacer:['Si tras un té de raíz aparecen boca seca, pupilas dilatadas, agitación o confusión: 112 ya, y di que sospechas belladona.','Si tras tomar la raíz hay náuseas, vómitos, visión amarillenta o pulso lento o irregular (posible dedalera): 112 ya. Si solo dudas de qué planta era, llama al 91 562 04 20 aunque no haya síntomas.','No provoques el vómito; guarda el resto de la raíz.','Alergia o molestias leves: deja de tomarla.'],frenar:'La belladona tiene tratamiento en el hospital (incluido un antídoto); hay que ir enseguida.'},
fuente:'Según la monografía de la EMA (HMPC) sobre raíz de bardana: uso tradicional, no recomendada en menores de 18 años. Hay casos publicados de té de bardana contaminado con belladona.'};

window.REM['fumaria']={
resumen:'Digestiones pesadas y molestias por mal flujo de la bilis (pesadez después de comidas grasas).',
dosis:{adulto:'Infusión: 2 g de planta seca (1 cucharada rasa) en 250 ml, 2 veces al día.',max:'2–4 g al día.',ninos:'Solo adultos.',duracion:'Curas cortas: si las molestias duran más de 2 semanas, al médico.',inter:'No con obstrucción biliar, cálculos o enfermedad del hígado sin consejo médico. No en embarazo ni lactancia.'},
recetas:[
{t:'Infusión digestiva',para:'Pesadez tras comidas grasas',ing:['1 cucharada rasa de planta seca','250 ml de agua'],pasos:['Vierte el agua recién hervida sobre la planta.','Tapa y deja 10 minutos.','Cuela y tómala media hora antes de comer, 2 veces al día.'],consejo:'Es muy amarga. Respeta la dosis: contiene alcaloides.',conserva:'Recién hecha.'},
{t:'Secar la fumaria',para:'Reserva',ing:['Plantas floridas de primavera'],pasos:['Arranca la planta entera cuando florezca (es anual y abunda en huertos).','Sécala a la sombra en capa fina.','Trocea y guarda en tarro.'],consejo:'Recógela de huertos sin herbicidas.',conserva:'12 meses.'}
],
sobre:{hay:'A las dosis indicadas no se han descrito problemas graves. En exceso, sus alcaloides pueden dar molestias digestivas y, en teoría, efectos sobre el sistema nervioso.',sintomas:'Náuseas, dolor abdominal, diarrea; con mucha cantidad, somnolencia o mareo.',consecuencias:'Probablemente leves al dejarla.',hacer:['Si hay mucha somnolencia, confusión o dolor abdominal fuerte con fiebre: 112.','Deja de tomarla.','Si se ha tomado mucha cantidad, llama al 91 562 04 20.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre fumaria (revisión de 2023): infusión de 2 g en 250 ml, 2–4 g al día, en adultos, para molestias digestivas por mal flujo biliar.'};

window.REM['llupol']={
resumen:'Nervios leves y dificultad para dormir.',
dosis:{adulto:'Nervios: 0,5 g (½ cucharadita) en 150 ml, hasta 4 veces al día, sin pasar de 2 g al día. Para dormir: 0,5–1 g, 30–60 minutos antes de acostarte.',max:'2 g de conos secos al día (4 tazas de 0,5 g).',ninos:'Solo a partir de 12 años.',duracion:'Si los síntomas duran más de 2 semanas o empeoran, consulta.',inter:'No conduzcas. No con alcohol, sedantes ni somníferos. No en embarazo ni lactancia. Evítalo con enfermedades dependientes de hormonas (efecto parecido a estrógenos).'},
recetas:[
{t:'Infusión para dormir',para:'Insomnio leve',ing:['½–1 cucharadita de conos secos','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre los conos.','Tapa y deja 10 minutos.','Cuela y tómala 30–60 minutos antes de acostarte.'],consejo:'Es amarga: combina bien con tarongina, valeriana o miel (nunca a menores de 1 año).',conserva:'Recién hecha.'},
{t:'Saquito de lúpulo para la almohada',para:'Dormir mejor sin tomar nada',ing:['Un puñado de conos secos','Saquito de tela fina'],pasos:['Llena el saquito con los conos.','Ciérralo bien.','Ponlo dentro de la funda de la almohada; renuévalo cada mes.'],consejo:'Fuera del alcance de perros: el lúpulo es muy tóxico para ellos.',conserva:'1 mes de olor.'},
{t:'Secar los conos',para:'Reserva',ing:['Conos recién cogidos'],pasos:['Extiéndelos en capa fina a la sombra, con buena ventilación.','Remuévelos cada día durante una semana.','Guárdalos en frasco opaco bien cerrado.'],consejo:'Con la luz y el tiempo pierden efecto y huelen a queso rancio: renueva cada año.',conserva:'6–12 meses en oscuridad.'}
],
sobre:{hay:'No se han descrito sobredosis graves en personas, pero da sueño, sobre todo mezclado con alcohol o sedantes. Es muy tóxico para los perros.',sintomas:'Somnolencia intensa, mareo, torpeza. En perros: fiebre muy alta, jadeo, agitación.',consecuencias:'Riesgo de caídas o accidentes; en perros puede ser mortal.',hacer:['Si no se le puede despertar o respira mal: 112.','Deja de tomarlo y no conduzcas.','Si un perro ha comido lúpulo, al veterinario de urgencias ya.','Si solo dudas de qué planta era, llama al 91 562 04 20 (Información Toxicológica, 24 h) aunque no haya síntomas.','Si sospechas carbassina (bayas rojas, raíz enorme) o hay vómitos y diarrea fuertes, sobre todo en un niño: 112. No provoques el vómito.'],frenar:'Suspender; en personas el efecto pasa en horas.'},
fuente:'Según la EMA (HMPC), los conos de lúpulo son de uso tradicional para estrés leve y sueño en mayores de 12 años; consultar si dura más de 2 semanas.'};

/* ===== Pack 13: regaliz, genciana, árnica ===== */
window.NEWPL.push(
{id:'regalessia',ca:'Regalèssia',es:'Regaliz',sci:'Glycyrrhiza glabra',fam:'Fabáceas',col:'#b9a6e0',risk:3,tags:['dig','resp'],parts:'Raíz y estolones',harv:[10,11],flor:[6,7],
hab:'Silvestre en riberas y campos de suelo profundo de las Terres de l\'Ebre y otras zonas bajas; también cultivada.',
keys:['Mata de 0,5–1,5 m','Hojas compuestas de 9–17 folíolos ovalados y algo pegajosos','Racimos de flores lila pálido como de guisante','Raíz y estolones largos, amarillos por dentro y de sabor muy dulce'],
conf:'La galega o ruda cabruna (Galega officinalis), tóxica, crece en las mismas riberas y se parece mucho: hojas de 9–17 folíolos y racimos lila o blancos. La galega tiene racimos más largos que la hoja, folíolos lisos acabados en una puntita y legumbres finas y cilíndricas; el regaliz, racimos más cortos que la hoja, folíolos algo pegajosos por debajo, legumbres aplastadas y estolones amarillos por dentro. Solo cuando todo esto coincida, puedes probar una punta de estolón y escupirla: debe ser muy dulce. Nunca pruebes raíces de una planta que no hayas identificado.',
rec:'Cava en otoño los estolones de plantas de 3–4 años, lávalos, córtalos y sécalos a la sombra.',
prep:'Decocción o infusión de raíz troceada; palitos para masticar.',
uses:'Ardor y digestión pesada; tos con mucosidad.',
cult:'Sol, suelo profundo, suelto y fresco. Por trozos de estolón en primavera. Se extiende mucho.',
cul:'Los palitos de regaliz de las tiendas de chucherías de antes eran estolones secos de esta planta.',
prec:'Solo adultos y no más de 4 semanas seguidas. No con tensión alta, enfermedad del corazón, del riñón o del hígado, potasio bajo, ni en embarazo o lactancia. Interacciona con diuréticos, digoxina, corticoides y medicación para la tensión. Cuidado con sumar regaliz de caramelos y bebidas.',
prob:['digestion','tos'],ci:{emb:'x',lact:'x',nin:'x',cor:'x',ren:'x',hig:'x',diur:'x',med:'p',diab:'p',ado:'x',contr:'p'},
tr:{porte:['arbusto','hierba'],flor:['lila'],umb:['no'],hoja:['compuesta'],olor:['no'],cuad:['no'],def:['no'],hab:['humedo','cultivada']}},
{id:'genciana',ca:'Genciana',es:'Genciana amarilla',sci:'Gentiana lutea',fam:'Gencianáceas',col:'#f2c21a',risk:3,tags:['dig'],parts:'Raíz',harv:[9,10],flor:[6,7,8],
hab:'Prados y pastos de alta montaña del Pirineo, por encima de 1.000 m. Recolección regulada en Cataluña.',
keys:['Planta robusta de hasta 1–1,5 m','Hojas grandes, ovaladas, con nervios paralelos arqueados, OPUESTAS (de dos en dos, una frente a otra)','Flores amarillas en pisos en las axilas de las hojas superiores','Raíz gruesa y muy amarga'],
conf:'PELIGRO MORTAL: el vedegambre (Veratrum album) crece en los mismos prados y antes de florecer es casi igual. La clave: en la genciana las hojas son OPUESTAS; en el vedegambre, ALTERNAS (en espiral), plisadas y peludas por debajo. Se han descrito intoxicaciones graves por licores caseros de «genciana» hechos con vedegambre. Mejor comprar la raíz.',
rec:'Su recolección está regulada en Cataluña y la planta tarda años en crecer: no la arranques. Compra la raíz seca en herbolario o farmacia.',
prep:'Maceración o infusión de raíz seca, en dosis muy pequeñas: es extremadamente amarga.',
uses:'Falta de apetito y digestión lenta.',
cult:'Difícil: alta montaña, suelo fresco y calizo; tarda años en florecer.',
cul:'Con su raíz se elaboran licores y aperitivos amargos de montaña (la «genciana» del Pirineo).',
prec:'No con úlcera de estómago o duodeno ni ardor fuerte. No en menores de 18 años, embarazo ni lactancia. Nunca uses raíz recogida por ti: el riesgo de confusión con el vedegambre es real.',
prob:['digestion'],ci:{emb:'x',lact:'x',nin:'x',refl:'x',ado:'x'},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['bosque']}},
{id:'arnica',ca:'Àrnica',es:'Árnica',sci:'Arnica montana',fam:'Asteráceas',col:'#f2a81a',risk:3,tags:['piel'],parts:'Flores (solo uso externo)',harv:[6,7],flor:[6,7,8],
hab:'Prados y pastos de montaña ácidos del Pirineo. Recolección regulada en Cataluña.',
keys:['Roseta de 4–6 hojas ovaladas pegadas al suelo, con nervios paralelos marcados','Tallo de 20–50 cm con 1–2 pares de hojas pequeñas opuestas','Cabezuela grande amarillo-naranja, con lígulas algo desordenadas','Olor aromático'],
conf:'Hay muchas compuestas amarillas de montaña (Doronicum, Senecio, Crepis…). La àrnica se distingue por la roseta basal y las hojas del tallo OPUESTAS. No recojas: compra la flor o los preparados en farmacia.',
rec:'Su recolección está regulada en Cataluña y la especie es sensible: compra la flor seca o la tintura en farmacia o herbolario.',
prep:'Solo uso externo: compresas con tintura diluida, aceite o pomada.',
uses:'Golpes, moratones, torceduras y dolor muscular (por fuera).',
cult:'Difícil fuera de la montaña: suelo ácido, fresco y pobre.',
cul:'El «árnica» es sinónimo popular de remedio para los golpes; en los Pirineos se recogía para vender a las farmacias.',
prec:'NUNCA por boca: es tóxica. Solo sobre piel sana, sin heridas. Contraindicada con alergia a las compuestas. No en menores de 12 años, embarazo ni lactancia. Si no mejora en 3–4 días, consulta.',
prob:['golpes','musculos'],ci:{emb:'x',lact:'x',nin:'x',comp:'x'},
tr:{porte:['roseta','hierba'],flor:['amarilla','naranja'],umb:['no'],hoja:['entera'],olor:['si'],cuad:['no'],def:['no'],hab:['bosque']}}
);
window.PACKS.push({n:13,fecha:'2026-12-11 04:30',titulo:'Regaliz, genciana y árnica: potentes y delicadas',ids:['regalessia','genciana','arnica'],nota:'Tres plantas eficaces con riesgos serios: el regaliz sube la tensión y baja el potasio, la genciana se confunde con el vedegambre (mortal) y la árnica solo se usa por fuera. Genciana y árnica, mejor compradas.'});

window.REM['regalessia']={
resumen:'Ardor y digestión pesada; tos con mucosidad.',
dosis:{adulto:'Ardor y digestión: 1,5–2 g de raíz troceada (1 cucharadita rasa) en 150 ml, 2–3 veces al día, después de comer. Tos: la misma dosis, como mucho 1 semana.',max:'6 g de raíz al día (3 tazas de 2 g), contando también los palitos de regaliz. Nunca más de 4 semanas (tos: 1 semana).',ninos:'Solo adultos.',duracion:'Máximo 4 semanas. Si la tos dura más de 1 semana o el ardor más de 2, al médico.',inter:'No con tensión alta, enfermedad del corazón, riñón o hígado, potasio bajo, embarazo o lactancia. Interacciona con diuréticos, digoxina, corticoides, laxantes y medicación de la tensión. Cuenta también el regaliz de caramelos, chicles y bebidas. Tampoco si puedes quedarte embarazada y no usas anticonceptivos.'},
recetas:[
{t:'Decocción para el ardor',para:'Ardor y pesadez de estómago',ing:['1 cucharadita rasa de raíz seca troceada','150 ml de agua'],pasos:['Pon la raíz en agua fría y lleva a ebullición.','Hierve 5 minutos y deja reposar 10 tapado.','Cuela y tómala después de comer.'],consejo:'Si tienes la tensión alta o tomas diuréticos, no la uses. Mídete la tensión si la tomas varios días.',conserva:'24 h en la nevera.'},
{t:'Infusión para la tos',para:'Tos con flemas',ing:['½ cucharadita de raíz troceada','1 cucharadita de farigola seca','200 ml de agua'],pasos:['Hierve la raíz 5 minutos en el agua.','Apaga, añade la farigola y tapa 10 minutos.','Cuela y tómala caliente, hasta 3 al día.'],consejo:'Solo adultos. Si hay fiebre alta o ahogo, al médico.',conserva:'Recién hecha.'},
{t:'Palitos de regaliz',para:'Masticar, a la antigua',ing:['Estolones secos'],pasos:['Corta palitos de 10 cm.','Pela un extremo y mastícalo despacio.','Uno al día como mucho, y no más de 4 semanas seguidas.'],consejo:'Aunque parezca una golosina, tiene los mismos riesgos: no para niños ni personas con tensión alta.',conserva:'Años, en sitio seco.'}
],
sobre:{hay:'Sí. Su glicirricina retiene sal y agua, sube la tensión y hace perder potasio. Ocurre con uso diario prolongado o cantidades grandes, también de caramelos o bebidas de regaliz.',sintomas:'Hinchazón de piernas, dolor de cabeza, tensión alta, debilidad y calambres musculares, palpitaciones o ritmo irregular del corazón. En casos graves, parálisis muscular.',consecuencias:'Puede causar arritmias graves y daño muscular, sobre todo con diuréticos o problemas de corazón.',hacer:['Si hay palpitaciones fuertes, debilidad intensa o dolor en el pecho: 112.','Deja de tomar todo lo que lleve regaliz.','Ve al médico para medir la tensión y el potasio.','Si has tomado mucha cantidad o junto con diuréticos o digoxina, llama al 91 562 04 20 o a tu médico.'],frenar:'Al dejarlo, la tensión y el potasio se normalizan en días o semanas; el médico puede necesitar reponer potasio.'},
fuente:'Según la monografía de la EMA (HMPC) sobre raíz de regaliz (revisión de 2026): 1,5–2 g por taza para el ardor y 1,5–4,5 g para la tos en adultos; hay casos publicados de tensión alta y potasio bajo por consumo de regaliz.'};

window.REM['genciana']={
resumen:'Falta de apetito y digestión lenta (amargo).',
dosis:{adulto:'Infusión o maceración: 0,5–1 g de raíz seca (¼–½ cucharadita) en 150 ml, 1–3 veces al día, 30 minutos antes de comer.',max:'3 g de raíz seca al día (3 tomas de 1 g).',ninos:'Solo adultos: la EMA no la recomienda en menores de 18 años.',duracion:'Si la falta de apetito dura más de 2 semanas, al médico.',inter:'No con úlcera de estómago o duodeno ni ardor fuerte. No en embarazo ni lactancia. Usa solo raíz comprada.'},
recetas:[
{t:'Maceración en frío',para:'Abrir el apetito',ing:['½ cucharadita rasa de raíz seca troceada (comprada)','150 ml de agua fría'],pasos:['Deja la raíz en el agua fría 8 horas.','Cuela.','Toma un tercio de vaso media hora antes de comer.'],consejo:'Es extremadamente amarga: con muy poca basta.',conserva:'24 h en la nevera.'},
{t:'Infusión amarga',para:'Digestión lenta',ing:['¼ cucharadita de raíz seca','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre la raíz.','Tapa 5 minutos y cuela.','Tómala antes de comer, a sorbos.'],consejo:'No la endulces mucho: el amargor es el efecto.',conserva:'Recién hecha.'}
],
sobre:{hay:'La genciana en sí, en exceso, irrita el estómago y puede dar dolor de cabeza. El gran peligro es la confusión con el vedegambre.',sintomas:'Genciana: ardor, náuseas, vómitos. Vedegambre: a los pocos minutos, náuseas y vómitos, dolor abdominal, hormigueo, visión alterada, mareo, pulso muy lento, tensión baja y desmayo.',consecuencias:'La intoxicación por vedegambre es grave y puede ser mortal sin tratamiento.',hacer:['Si tras tomar una bebida o infusión de «genciana» hay vómitos, mareo, pulso lento o desmayo: 112 ya y di que sospechas vedegambre.','No provoques el vómito; guarda la bebida o la raíz.','Molestias leves de estómago con genciana comprada: suspende.','Si solo dudas de qué planta era, llama al 91 562 04 20 (Información Toxicológica, 24 h) aunque no haya síntomas.'],frenar:'El pulso lento por vedegambre se trata en el hospital (por ejemplo, con atropina) y suele resolverse en horas si se actúa pronto.'},
fuente:'La EMA (HMPC) recoge la raíz de genciana como amargo para la falta de apetito y la digestión lenta. La confusión con Veratrum album en licores caseros está documentada en la literatura toxicológica.'};

window.REM['arnica']={
resumen:'Solo uso externo: golpes, moratones, torceduras y dolor muscular.',
dosis:{adulto:'Compresas con tintura diluida (1 parte de tintura por 3–10 de agua) o aceite/pomada en capa fina, 2–3 veces al día, sobre piel sana.',max:'NUNCA por boca.',ninos:'No en menores de 12 años.',duracion:'Si no mejora en 3–4 días, deja de usarla y consulta. Si hay deformidad, mucha hinchazón o no puedes apoyar, al médico enseguida.',inter:'Contraindicada con alergia a las compuestas. Nunca sobre heridas, rozaduras abiertas, mucosas ni ojos. No en embarazo ni lactancia.'},
recetas:[
{t:'Compresas de árnica',para:'Golpes y moratones',ing:['1 cucharada de tintura de árnica de farmacia','3–10 cucharadas de agua fría','Gasa limpia'],pasos:['Mezcla la tintura con el agua.','Empapa la gasa y aplícala sobre el golpe 15–20 minutos.','Repite 2–3 veces al día.'],consejo:'Nunca sin diluir: la tintura pura irrita mucho. Prueba antes en un trocito de piel.',conserva:'La mezcla, en el momento; la tintura, según el envase.'},
{t:'Aceite de árnica',para:'Masaje de músculos doloridos',ing:['20 g de flor seca de árnica comprada','200 ml de aceite de oliva','Frasco'],pasos:['Cubre las flores con el aceite.','Déjalo 3–4 semanas en sitio templado, agitando.','Filtra y etiqueta «uso externo · no comestible · tóxico por boca».'],consejo:'Solo sobre piel sana. Guárdalo fuera del alcance de los niños.',conserva:'12 meses.'},
{t:'Pomada de árnica',para:'Golpes y torceduras',ing:['100 ml de aceite de árnica','10–12 g de cera de abeja'],pasos:['Funde la cera en el aceite al baño maría.','Vierte en tarritos y deja enfriar.','Etiqueta «uso externo · no comestible».'],consejo:'Lávate las manos después: no te toques los ojos.',conserva:'12 meses.'}
],
sobre:{hay:'Sí, por boca. La helenalina de la árnica es tóxica: una infusión o tintura tomada puede intoxicar gravemente. En la piel, puede dar alergia fuerte.',sintomas:'Por boca: vómitos, diarrea, dolor de estómago, mareo, debilidad, pulso irregular y, en casos graves, problemas del corazón. En la piel: picor, enrojecimiento, ampollas (eccema).',consecuencias:'La ingestión puede ser grave, sobre todo en niños.',hacer:['Si alguien ha bebido árnica (aceite, tintura o infusión): llama al 112 o al 91 562 04 20 ya, aunque no tenga síntomas.','No provoques el vómito.','Reacción en la piel: lava con agua y jabón y no la vuelvas a usar.'],frenar:'No hay antídoto específico: se vigila el corazón en el hospital.'},
fuente:'La EMA (HMPC) recoge la flor de árnica solo para uso en la piel (golpes, esguinces, dolor muscular), desde 12 años y sobre piel intacta. Por boca es tóxica.'};

/* ===== Pack 14: pino, enebro, eucalipto ===== */
window.NEWPL.push(
{id:'pi',ca:'Pi (brots)',es:'Pino (yemas y brotes)',sci:'Pinus sylvestris, P. halepensis, P. pinea',fam:'Pináceas',col:'#d9c99a',risk:2,tags:['resp','piel'],parts:'Yemas y brotes tiernos',harv:[3,4,5],flor:[4,5],
hab:'Bosques de toda Cataluña: pi blanc en la costa y zonas bajas, pi pinyoner en llanos, pi roig en la montaña media y el Pirineo.',
keys:['Árbol con hojas en aguja agrupadas de 2 en 2 dentro de una vainita (en el pi roig, de 3 a 7 cm, cortas, retorcidas y azuladas)','Piñas leñosas','Olor a resina','En primavera, brotes nuevos en la punta de las ramas, como velas tiernas cubiertas de escamas'],
conf:'PELIGRO: el tejo (teix, Taxus baccata), de bosques de montaña, es mortal: tiene hojas planas, blandas y oscuras en dos filas a los lados de la ramita (no agujas en grupos), no da piñas sino «bayas» rojas. Si las hojas no van de dos en dos en una vainita, no es un pino.',
rec:'En primavera, corta algunos brotes tiernos (2–5 cm) repartidos por varios árboles, sin podar las guías principales; mejor de árboles caídos o de ramas bajas. Respeta los bosques públicos y protegidos.',
prep:'Jarabe de brotes, infusión y vahos.',
uses:'Tos y catarros con mucosidad; en fricciones, dolores musculares leves.',
cult:'No se cultiva para esto: se recoge en el bosque con moderación.',
cul:'El «xarop de brots de pi» y los caramelos de pino son remedios de toda la vida para la tos en las casas de montaña.',
prec:'Solo a partir de 12 años como remedio. No en embarazo ni lactancia. Evita vahos e inhalaciones con asma o tos ferina. El aceite esencial y la trementina son tóxicos por boca. Nada de vahos ni pomadas de pino en bebés ni en menores de 3 años.',
prob:['tos','resfriado','musculos'],ci:{emb:'x',lact:'x',nin:'x',lab:'x',asma:'p'},
tr:{porte:['arbol'],flor:['ninguna','verde'],umb:['no'],hoja:['lineal'],olor:['si'],cuad:['no'],def:['no'],hab:['bosque','seco']}},
{id:'ginebre',ca:'Ginebre',es:'Enebro común',sci:'Juniperus communis',fam:'Cupresáceas',col:'#5a6e9e',risk:3,tags:['dig','diu'],parts:'Gálbulos («bayas») maduros',harv:[9,10,11,12],flor:[3,4],
hab:'Matorrales, pinares claros y pastos de montaña media y alta; también en zonas bajas del interior.',
keys:['Arbusto de 1–3 m (rastrero en alta montaña)','Hojas en aguja, punzantes, en grupos de 3, con UNA banda blanca en la cara de arriba','«Bayas» redondas que tardan 2–3 años en madurar: verdes y luego negro azuladas con pruina','Olor resinoso a ginebra al aplastarlas'],
conf:'El càdec (J. oxycedrus) es parecido pero sus agujas tienen DOS bandas blancas y sus bayas maduras son pardo rojizas; su aceite (oli de càdec) es tóxico por boca. La sabina (J. sabina, Pirineo) tiene hojas en escamas, olor desagradable y es muy tóxica y abortiva. Usa solo bayas negro azuladas de agujas con una banda blanca.',
rec:'Recoge solo las bayas negro azuladas maduras (otoño), con guantes por las agujas. Sécalas a la sombra.',
prep:'Infusión de bayas machacadas; condimento.',
uses:'Digestión pesada y gases; aumentar la orina en molestias urinarias leves.',
cult:'Sol, suelo pobre y drenante; muy resistente. Hay pies macho y hembra.',
cul:'Sus bayas aromatizan la ginebra y el chucrut; en la cocina se usan con la caza.',
prec:'Solo adultos y no más de 2 semanas. Nunca con enfermedad del riñón ni en embarazo (puede ser abortivo) o lactancia. No con diuréticos sin consejo. El aceite esencial, nunca por boca.',
prob:['digestion','gases','liquidos'],ci:{emb:'x',lact:'x',nin:'x',ren:'x',diur:'x',diab:'p',ado:'x'},
tr:{porte:['arbusto'],flor:['ninguna','verde'],umb:['no'],hoja:['lineal'],olor:['si'],cuad:['no'],def:['espinas'],hab:['seco','bosque']}},
{id:'eucaliptus',ca:'Eucaliptus',es:'Eucalipto',sci:'Eucalyptus globulus',fam:'Mirtáceas',col:'#e8e2d0',risk:2,tags:['resp'],parts:'Hojas adultas',harv:[1,2,3,4,5,6,7,8,9,10,11,12],flor:[11,12,1,2,3],
hab:'Árbol plantado en parques, cunetas y plantaciones, sobre todo cerca de la costa; de origen australiano.',
keys:['Árbol alto de corteza que se desprende a tiras','Hojas jóvenes redondeadas y azuladas; las adultas, largas, en forma de hoz y colgantes','Olor intenso a eucalipto (mentolado) al romper la hoja','Frutos leñosos con forma de botón o peonza'],
conf:'Se reconoce por el olor. No hay confusiones tóxicas habituales; usa las hojas adultas, en forma de hoz.',
rec:'Recoge hojas adultas sanas de ramas bajas, de árboles alejados del tráfico. Sécalas a la sombra.',
prep:'Infusión para tomar y vahos.',
uses:'Tos y catarro con mucosidad.',
cult:'Árbol enorme y que seca el suelo: no se recomienda plantarlo en jardines pequeños.',
cul:'Se plantó en el siglo XIX para secar zonas pantanosas y obtener madera; las hojas se ponían en agua caliente en los dormitorios de los enfermos.',
prec:'Nada de eucalipto en menores de 3 años, tampoco hojas humeando en su habitación. La hoja, solo a partir de 12 años. El aceite esencial es MUY tóxico por boca, sobre todo en niños, y nunca debe ponerse en la cara o el pecho de bebés y niños pequeños. No en embarazo ni lactancia como remedio. No con asma sin consejo.',
prob:['tos','resfriado'],ci:{emb:'x',lact:'x',nin:'x',lab:'x',asma:'p'},
tr:{porte:['arbol'],flor:['blanca'],umb:['no'],hoja:['entera'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada','ruderal','bosque']}}
);
window.PACKS.push({n:14,fecha:'2026-12-11 05:00',titulo:'Resinas y aromas para el pecho',ids:['pi','ginebre','eucaliptus'],nota:'Pino, enebro y eucalipto: tres plantas aromáticas útiles para catarros y digestión, con aceites esenciales muy tóxicos por boca. Y una confusión de las graves: pino con tejo.'});

window.REM['pi']={
resumen:'Tos y catarros con mucosidad; fricciones para dolores musculares leves.',
dosis:{adulto:'Infusión: 2–3 g de brotes secos (1 cucharada) en 150 ml, 2–3 veces al día. Jarabe: 1 cucharada sopera 3 veces al día.',max:'9 g de brotes secos al día (3 tazas de 3 g), o 3 cucharadas soperas de jarabe.',ninos:'Solo a partir de 12 años.',duracion:'Si la tos dura más de 1 semana, o hay fiebre alta, ahogo o flemas con sangre, al médico.',inter:'No en embarazo ni lactancia. Con asma, nada de vahos sin consejo. Comprueba que es pino y no tejo.'},
recetas:[
{t:'Jarabe de brotes de pino',para:'Tos de catarro',ing:['100 g de brotes tiernos de primavera','500 ml de agua','400 g de azúcar o miel','Zumo de 1 limón'],pasos:['Lava los brotes, trocéalos y cuécelos en el agua a fuego bajo 30 minutos, tapados.','Cuela apretando bien y vuelve a poner el líquido al fuego con el azúcar hasta que espese un poco (10–15 minutos). Si usas miel, añádela cuando esté tibio.','Añade el limón y envasa en botellas escaldadas. Adultos: 1 cucharada 3 veces al día.'],consejo:'Con miel, nunca a menores de 1 año. Solo a partir de 12 años.',conserva:'Con azúcar, 6 meses cerrado y 1 mes abierto en la nevera. Con miel (sin hervir), siempre en la nevera y como mucho 2 semanas; si fermenta, tíralo.'},
{t:'Infusión de brotes',para:'Catarro y mucosidad',ing:['1 cucharada de brotes secos','150 ml de agua'],pasos:['Hierve los brotes 3 minutos.','Apaga y deja reposar 10 minutos tapado.','Cuela y tómala caliente, hasta 3 al día.'],consejo:'Endulza con miel si quieres (no a menores de 1 año).',conserva:'Recién hecha.'},
{t:'Vahos de pino',para:'Nariz tapada',ing:['2 cucharadas de brotes','1 litro de agua recién hervida'],pasos:['Pon los brotes en un bol grande y vierte el agua.','Cúbrete con una toalla y respira el vapor a un palmo 5–10 minutos.','Hasta 2 veces al día.'],consejo:'Ojos cerrados. No en niños ni con asma.',conserva:'En el momento.'}
],
sobre:{hay:'Los brotes en infusión o jarabe son poco tóxicos. Peligrosos son el aceite esencial y la trementina tomados, y confundir el pino con el tejo.',sintomas:'Aceite esencial o trementina: ardor, vómitos, tos, somnolencia y, en niños, convulsiones o daño en los pulmones si se aspira. Tejo: náuseas, mareo, pulso lento o irregular, desmayo; puede causar paro cardíaco en poco tiempo.',consecuencias:'El tejo puede matar en pocas horas.',hacer:['Si sospechas tejo, o hay pulso irregular, desmayo o convulsiones: 112 ya.','Si alguien ha tragado aceite esencial o trementina: no provoques el vómito (riesgo de que pase al pulmón) y llama al 91 562 04 20.','Molestias leves con la infusión: suspende.'],frenar:'El tejo no tiene antídoto específico: se trata en el hospital vigilando el corazón.'},
fuente:'Los brotes de pino no tienen monografía de la EMA; la Comisión E alemana los recoge para los catarros (2–3 g por toma). Dosis prudentes y solo desde 12 años.'};

window.REM['ginebre']={
resumen:'Digestión pesada y gases; aumentar la orina en molestias urinarias leves.',
dosis:{adulto:'Infusión: 2 g de bayas secas recién machacadas (unas 10–12 bayas) en 150 ml, 2–3 veces al día.',max:'Digestión: hasta 10 g de bayas al día. Para orinar más: hasta 6 g al día (3 tazas de 2 g). Nunca más de 2 semanas.',ninos:'Solo adultos.',duracion:'Máximo 2 semanas. Si hay fiebre, dolor al orinar o sangre en la orina, al médico.',inter:'Nunca con enfermedad del riñón, embarazo (puede ser abortivo) ni lactancia. No con diuréticos sin consejo. Puede bajar el azúcar.'},
recetas:[
{t:'Infusión de bayas de enebro',para:'Digestión pesada y gases',ing:['10–12 bayas secas','150 ml de agua'],pasos:['Machaca las bayas un poco en un mortero.','Vierte el agua recién hervida y tapa 10 minutos.','Cuela y tómala después de comer.'],consejo:'Bebe además agua suficiente. No más de 2 semanas.',conserva:'Recién hecha.'},
{t:'Bayas de enebro en la cocina',para:'Carnes de caza, chucrut, adobos',ing:['4–6 bayas por guiso'],pasos:['Aplástalas ligeramente.','Añádelas al adobo o al guiso desde el principio.','Retíralas antes de servir si quieres.'],consejo:'Como condimento, en estas cantidades, no hay problema para adultos sanos.',conserva:'Bayas secas, 2 años.'},
{t:'Identificar y recoger bien',para:'No confundirlo con càdec ni sabina',ing:['Guantes'],pasos:['Mira las agujas: de tres en tres, punzantes, con UNA banda blanca arriba.','Recoge solo las bayas negro azuladas con polvillo; deja las verdes.','Sécalas a la sombra y guárdalas en tarro.'],consejo:'Si las agujas tienen dos bandas blancas (càdec) o la planta tiene escamas en vez de agujas (sabina), no la uses.',conserva:'2 años.'}
],
sobre:{hay:'Sí, en dosis altas o uso prolongado puede irritar el riñón. El aceite esencial es tóxico. Y la sabina, con la que se puede confundir, es muy tóxica.',sintomas:'Dolor en la zona de los riñones, orina con sangre o escasa, diarrea, vómitos. En embarazadas, sangrado o aborto. Con aceite esencial o sabina: además convulsiones.',consecuencias:'Daño renal; con sabina o aceite esencial, intoxicación grave.',hacer:['Si hay sangre en la orina, convulsiones, sangrado en el embarazo o vómitos intensos: 112.','Deja de tomarlo y bebe agua.','Si sospechas sabina o se ha tomado aceite esencial, llama al 91 562 04 20.'],frenar:'Suspender; el médico valora el riñón.'},
fuente:'Según la monografía de la EMA (HMPC) sobre gálbulo de enebro: infusión de 2 g de bayas machacadas, 2–3 veces al día, en adultos; no en enfermedad renal ni embarazo.'};

window.REM['eucaliptus']={
resumen:'Tos y catarro con mucosidad.',
dosis:{adulto:'Infusión: 1,5–3 g de hoja seca troceada (1 cucharadita colmada) en 150 ml, hasta 3 veces al día. Vahos: 1 cucharada de hoja seca troceada (unos 3 g) en agua recién hervida, hasta 3 veces al día.',max:'9 g de hoja seca al día (3 tazas de 3 g).',ninos:'La hoja, solo a partir de 12 años. En menores de 3 años, nada de eucalipto: ni hojas, ni vahos, ni vapores en la habitación, ni aceite esencial o pomadas en la cara o el pecho (puede cerrarles la garganta).',duracion:'Si la tos dura más de 1 semana o hay fiebre alta, ahogo o flemas con sangre, al médico.',inter:'No en embarazo ni lactancia como remedio. Con asma, vahos solo con consejo. El aceite esencial nunca por boca.'},
recetas:[
{t:'Infusión de eucalipto',para:'Tos con mucosidad',ing:['1 cucharadita colmada de hoja seca troceada','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre la hoja.','Tapa y deja 10 minutos.','Cuela y tómala caliente, con miel si quieres (no a menores de 1 año).'],consejo:'Combina bien con farigola o pino.',conserva:'Recién hecha.'},
{t:'Vahos de eucalipto',para:'Nariz tapada y catarro',ing:['1 cucharada de hoja seca troceada (unos 3 g)','1 litro de agua recién hervida'],pasos:['Pon las hojas en un bol grande y vierte el agua.','Cúbrete con una toalla y respira el vapor 5–10 minutos.','Hasta 2 veces al día.'],consejo:'Ojos cerrados. No en niños ni con asma sin consejo.',conserva:'En el momento.'},
{t:'Hojas en agua caliente para la habitación',para:'Ambiente en la habitación de un adulto enfermo',ing:['Un manojo de hojas','Un cazo con agua'],pasos:['Calienta el agua con las hojas a fuego muy bajo.','Déjalo humear en la habitación (fuera del alcance de niños).','Ventila después.'],consejo:'Nunca en la habitación de bebés ni de niños menores de 3 años: el eucalipto puede cerrarles la garganta (laringoespasmo). No dejes el cazo al fuego sin vigilar. Tampoco uses difusores de aceite esencial cerca de niños pequeños.',conserva:'—'}
],
sobre:{hay:'La hoja en infusión es poco tóxica. El aceite esencial sí: pocos mililitros pueden ser graves en un niño.',sintomas:'Aceite esencial: ardor de boca, vómitos, somnolencia, dificultad para respirar, convulsiones y coma, a veces en minutos. En bebés, ponerlo cerca de la nariz puede cortar la respiración.',consecuencias:'Puede ser mortal en niños.',hacer:['Si un niño ha tragado aceite esencial de eucalipto, aunque esté bien: 112 o 91 562 04 20 ya.','No provoques el vómito (riesgo de que pase al pulmón).','Si hay somnolencia o convulsiones: ponlo de lado y llama al 112.'],frenar:'No hay antídoto: se vigila en el hospital.'},
fuente:'Según la monografía de la EMA (HMPC) sobre hoja de eucalipto: infusión de 1,5–3 g por taza o vahos para la tos del resfriado, desde 12 años; consultar si dura más de 1 semana.'};

/* ===== Pack 15: violeta, rosella, pulmonària ===== */
window.NEWPL.push(
{id:'violeta',ca:'Violeta',es:'Violeta de olor',sci:'Viola odorata',fam:'Violáceas',col:'#7a5fa8',risk:1,tags:['resp','piel'],parts:'Flores y hojas',harv:[2,3,4],flor:[2,3,4],
hab:'Setos, márgenes de bosque, bajo árboles y en prados frescos y sombríos de toda Cataluña; a veces en jardines.',
keys:['Hierba baja sin tallo, con hojas en roseta','Hojas en forma de corazón, de borde ondulado, con rabillo largo','Flores solitarias de 5 pétalos, violeta oscuro (a veces blancas), con un espolón detrás','Flor con perfume dulce, a finales de invierno','Echa estolones que enraízan'],
conf:'Otras violetas son parecidas e inofensivas: V. riviniana no huele, y V. alba, que sí huele, suele tener flores blancas y estípulas largas y estrechas. Ojo con hojas de corazón sin flor: la ficària (Ficaria verna, flores amarillas brillantes) y la hiedra terrestre se mezclan en los mismos sitios; recoge solo con la flor violeta perfumada presente.',
rec:'Recoge flores abiertas a media mañana, sin arrancar la planta, y algunas hojas sanas. Deja muchas flores: son alimento de abejas tempranas.',
prep:'Jarabe de flores, infusión, flores comestibles.',
uses:'Tos seca e irritación de garganta (uso tradicional); flores para decorar postres.',
cult:'Media sombra, suelo fresco y rico. Se multiplica fácil por estolones.',
cul:'El jarabe de violetas era el remedio clásico de botica para la tos; sus flores escarchadas son un dulce tradicional de Toulouse.',
prec:'No tiene monografía europea. Usa solo flores y hojas: la raíz y las semillas pueden provocar vómitos. No en embarazo ni lactancia como remedio.',
prob:['tos','garganta'],ci:{emb:'p',lact:'p',nin:'p'},
tr:{porte:['roseta','hierba'],flor:['lila','blanca'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['bosque','humedo','cultivada']}},
{id:'rosella',ca:'Rosella',es:'Amapola',sci:'Papaver rhoeas',fam:'Papaveráceas',col:'#d2382b',risk:2,tags:['resp','rel'],parts:'Pétalos',harv:[4,5,6],flor:[4,5,6],
hab:'Campos de cereal, cunetas, solares y terrenos removidos de toda Cataluña.',
keys:['Hierba de 30–70 cm, peluda, con látex blanco al romperla','Hojas verdes, divididas en lóbulos dentados, peludas','Flores de 4 pétalos rojo vivo, a menudo con una mancha negra en la base, que se arrugan como papel','Cápsula redonda corona con estrías arriba'],
conf:'NO la confundas con la adormidera (Papaver somniferum): hojas lisas, azuladas (glaucas), que abrazan el tallo, flores grandes blancas o lilas y cápsula grande. Es ilegal recogerla y muy peligrosa. Si la planta no es peluda y verde, con flor roja, no es rosella.',
rec:'Recoge solo los pétalos de flores recién abiertas, en mañanas secas, lejos de campos tratados y cunetas. Sécalos rápido en capa fina a la sombra (se ponen negros si se humedecen).',
prep:'Infusión y jarabe de pétalos.',
uses:'Tos seca y nerviosismo leve (uso tradicional).',
cult:'Siembra a voleo en otoño en suelo removido y soleado; se resiembra sola.',
cul:'El jarabe de amapola era un clásico para la tos de los niños; hoy ya no se recomienda para ellos.',
prec:'No hay monografía europea y la Comisión E alemana no la avala. Solo los pétalos, solo adultos y durante pocos días. Nunca hojas, tallos, látex ni cápsulas verdes, que son tóxicos. No en embarazo ni lactancia. Puede dar sueño: no conduzcas si notas somnolencia y no la mezcles con alcohol ni sedantes.',
prob:['tos','nervios','sueno'],ci:{emb:'x',lact:'x',nin:'x',sed:'x'},
tr:{porte:['hierba'],flor:['roja'],umb:['no'],hoja:['lobulada','dividida'],olor:['no'],cuad:['no'],def:['no'],hab:['ruderal','cultivada']}},
{id:'pulmonaria',ca:'Pulmonària',es:'Pulmonaria',sci:'Pulmonaria affinis, P. officinalis',fam:'Boragináceas',col:'#9b6fb0',risk:3,tags:['resp'],parts:'Hojas (uso interno desaconsejado)',harv:[3,4,5],flor:[3,4,5],
hab:'Bosques húmedos de hayas y robles, setos y torrentes de la montaña media y el Pirineo.',
keys:['Hierba de 15–30 cm, áspera y peluda','Hojas ovaladas con manchas blancas, como un pulmón (de ahí el nombre)','Flores en grupos: primero rosas y luego azul violeta, ambos colores a la vez','Florece a inicios de primavera'],
conf:'Se confunde con la consuelda (Symphytum, consolda), de la misma familia, con hojas grandes sin manchas y flores colgantes en campanita: tiene muchos alcaloides que dañan el hígado. Y con la borraja.',
rec:'Mejor solo observarla y fotografiarla. Si se recoge, pocas hojas de plantas abundantes.',
prep:'Uso externo e histórico; no se recomienda tomarla.',
uses:'Antiguo remedio para la tos y los pulmones, por la forma de sus hojas.',
cult:'Sombra y suelo húmedo y rico; vistosa en jardines de sombra.',
cul:'Es el ejemplo clásico de la «teoría de las signaturas»: se creía que una planta con forma de órgano curaba ese órgano.',
prec:'Su familia produce alcaloides pirrolizidínicos, que dañan el hígado; su contenido varía y no hay monografía europea. No la tomes, sobre todo embarazadas, en lactancia, niños o con el hígado delicado. Para la tos hay plantas seguras: farigola, malva, plantatge.',
prob:['tos'],ci:{emb:'x',lact:'x',nin:'x',hig:'x',med:'p'},
tr:{porte:['hierba'],flor:['rosa','lila'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['bosque','humedo']}}
);
window.PACKS.push({n:15,fecha:'2026-12-11 05:30',titulo:'Flores de primavera para la tos',ids:['violeta','rosella','pulmonaria'],nota:'Tres flores muy conocidas de la tradición para la tos y la garganta. Las tres son de uso tradicional y ninguna tiene monografía europea: violeta, la más suave; rosella, con límites claros; pulmonària, para conocerla más que para tomarla.'});

window.REM['violeta']={
resumen:'Tos seca e irritación de garganta; flores comestibles.',
dosis:{adulto:'Infusión: 1 cucharadita de flores y hojas secas (1–2 g) en 150 ml, 2–3 veces al día. Jarabe: 1 cucharada 3 veces al día.',max:'6 g de flores y hojas secas al día (3 tazas de 2 g), o 3 cucharadas de jarabe.',ninos:'Sin datos suficientes; mejor a partir de 12 años y nunca jarabe de miel antes de 1 año.',duracion:'Pocos días. Si la tos dura más de 1 semana o hay fiebre alta, ahogo o flemas con sangre, al médico.',inter:'Solo flores y hojas, nunca raíz ni semillas. No en embarazo ni lactancia como remedio.'},
recetas:[
{t:'Jarabe de violetas',para:'Tos seca y garganta',ing:['Un buen puñado de flores frescas (30 g)','150 ml de agua recién hervida','200 g de azúcar','Unas gotas de limón'],pasos:['Pon las flores en un tarro y vierte el agua caliente (no hirviendo). Tapa y deja 12 horas en la nevera.','Cuela apretando y calienta el líquido con el azúcar a fuego muy bajo hasta disolverlo, sin hervir (se pierde el color).','Añade el limón (vira a rosa) y embotella. Adultos: 1 cucharada 3 veces al día.'],consejo:'También endulza yogures y postres.',conserva:'1 mes en la nevera, en botella escaldada. Si fermenta, hace burbujas o huele raro, tíralo.'},
{t:'Infusión de violeta',para:'Garganta irritada',ing:['1 cucharadita de flores y hojas secas','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala tibia con miel (no a menores de 1 año).'],consejo:'Se puede mezclar con malva.',conserva:'Recién hecha.'},
{t:'Flores en la ensalada',para:'Cocina',ing:['Flores frescas de violeta'],pasos:['Recoge flores limpias justo antes de comer.','Lávalas con suavidad.','Añádelas al final a ensaladas o postres.'],consejo:'Solo flores que hayas identificado con seguridad.',conserva:'Mismo día.'}
],
sobre:{hay:'Flores y hojas: muy poco tóxicas. Raíz y semillas: vómitos y diarrea si se toman en cantidad.',sintomas:'Náuseas, vómitos, diarrea.',consecuencias:'Leves y pasajeras; vigila la deshidratación en niños.',hacer:['Suspende y bebe a sorbos.','Si un niño ha comido raíces o semillas, o hay vómitos que no paran: 91 562 04 20.','Signos de deshidratación (no orina, muy decaído): 112.'],frenar:'Suspender; pasa en pocas horas.'},
fuente:'No hay monografía de la EMA para la violeta de olor (sí para el pensamiento, V. tricolor, en problemas leves de piel). Remedio tradicional; dosis prudentes.'};

window.REM['rosella']={
resumen:'Tos seca y nerviosismo leve (uso tradicional, eficacia no demostrada).',
dosis:{adulto:'Infusión: 1 cucharadita de pétalos secos (1–1,5 g) en 150 ml, hasta 2–3 veces al día.',max:'4,5 g de pétalos secos al día (3 tazas de 1,5 g).',ninos:'No: no hay datos de seguridad en niños.',duracion:'Máximo 1 semana. Si la tos o el insomnio duran más, al médico.',inter:'Solo pétalos. No en embarazo ni lactancia. No con alcohol, sedantes ni pastillas para dormir. No conduzcas si te da sueño.'},
recetas:[
{t:'Infusión de rosella',para:'Tos seca nocturna',ing:['1 cucharadita de pétalos secos','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre los pétalos.','Tapa 10 minutos y cuela.','Tómala antes de dormir, con miel si quieres.'],consejo:'Queda de color rojo violáceo. Combina bien con malva. La miel, nunca a menores de 1 año.',conserva:'Recién hecha.'},
{t:'Jarabe de pétalos (adultos)',para:'Tos seca',ing:['30 g de pétalos frescos','200 ml de agua','250 g de azúcar'],pasos:['Vierte el agua recién hervida sobre los pétalos, tapa y deja 12 horas en la nevera.','Cuela apretando y calienta con el azúcar hasta disolverlo.','Embotella. 1 cucharada 2–3 veces al día.'],consejo:'Solo adultos y pocos días.',conserva:'1 mes en la nevera, en botella escaldada. Si fermenta, hace burbujas o huele raro, tíralo.'},
{t:'Secar bien los pétalos',para:'Que no se pongan negros',ing:['Pétalos recién cogidos','Papel o rejilla'],pasos:['Extiéndelos en capa muy fina sobre papel, a la sombra y con aire.','Gíralos al día siguiente.','Cuando crujan, guárdalos en tarro opaco.'],consejo:'Si se vuelven negros o huelen a moho, tíralos.',conserva:'1 año.'}
],
sobre:{hay:'Los pétalos en infusión son poco tóxicos. Hojas, tallos, látex y cápsulas verdes sí son tóxicos (se han descrito intoxicaciones en niños y animales). Confundirla con adormidera es grave.',sintomas:'Somnolencia, mareo, náuseas, vómitos, dolor de barriga; en intoxicaciones mayores, confusión, convulsiones o respiración lenta.',consecuencias:'Normalmente leves; graves si hubo adormidera o mucha cantidad en un niño.',hacer:['Si hay somnolencia profunda, respiración lenta o convulsiones: 112. Ponlo de lado.','Si un niño ha comido hojas o cápsulas, aunque esté bien: 91 562 04 20.','Molestias leves: suspende y no conduzcas.'],frenar:'En el hospital vigilan la respiración; con adormidera hay antídoto (naloxona).'},
fuente:'No hay monografía de la EMA para la rosella, y la Comisión E alemana la evaluó de forma negativa. Uso tradicional; dosis prudentes solo para adultos.'};

window.REM['pulmonaria']={
resumen:'Planta para conocer, no para tomar: hay plantas más seguras para la tos.',
dosis:{adulto:'No recomendamos tomarla.',max:'—',ninos:'Nunca.',duracion:'—',inter:'Especialmente nunca en embarazo, lactancia, niños o con el hígado delicado.'},
recetas:[
{t:'Sustituto seguro: infusión de malva y farigola',para:'Tos y garganta',ing:['1 cucharadita de flores de malva','½ cucharadita de farigola','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala tibia, hasta 3 al día.'],consejo:'Revisa en cada ficha la edad mínima (farigola desde 12 años como remedio).',conserva:'Recién hecha.'},
{t:'Prensado para el herbario',para:'Conocerla y recordarla',ing:['Una hoja con manchas','Una inflorescencia con flores rosas y azules'],pasos:['Ponlas entre papel de periódico dentro de un libro pesado.','Cambia el papel a los 2 y 4 días.','A las 2 semanas, pégalas en su página de la guía de campo.'],consejo:'Así se ve el cambio de color de las flores, su rasgo más bonito.',conserva:'Años, protegida de la luz.'}
],
sobre:{hay:'No por una taza, pero los alcaloides pirrolizidínicos de su familia se acumulan y dañan el hígado si se toman de forma repetida. Confundirla con consuelda aumenta mucho el riesgo.',sintomas:'En semanas o meses: cansancio, dolor bajo las costillas derechas, barriga hinchada, piel u ojos amarillos.',consecuencias:'Daño del hígado que puede ser grave.',hacer:['Deja de tomarla.','Si hay piel u ojos amarillos o la barriga se hincha: urgencias o 112.','Si se ha tomado de forma repetida, consúltalo con el médico o llama al 91 562 04 20.'],frenar:'No hay antídoto: se deja de tomar y el médico vigila el hígado.'},
fuente:'No hay monografía de la EMA. La declaración del HMPC sobre alcaloides pirrolizidínicos pide limitarlos al mínimo; por prudencia, no recomendamos su uso interno.'};

/* ===== Pack 16: malví, trepó, primavera (tos y garganta) ===== */
window.NEWPL.push(
{id:'malvi',ca:'Malví',es:'Malvavisco',sci:'Althaea officinalis',fam:'Malváceas',col:'#f2d6e2',risk:1,tags:['resp','dig'],parts:'Raíz (y hojas)',harv:[9,10,11],flor:[7,8,9],
hab:'Márgenes de acequias, ríos y marismas, en suelos húmedos y algo salinos; también cultivado en huertos.',
keys:['Planta alta (0,6–1,5 m), toda cubierta de un fieltro suave y gris','Hojas acorazonadas o con 3–5 lóbulos poco marcados, aterciopeladas, dentadas','Flores rosa muy pálido de 5 pétalos, de 3–4 cm, en las axilas','Raíz gruesa, blanca por dentro, que suelta mucílago (baba) en agua'],
conf:'Se parece a otras malvas (Malva sylvestris, de flor rosa violeta con rayas y hojas menos peludas), que también son inofensivas y tienen usos parecidos. Lavatera y otras malváceas grandes no tienen el fieltro gris tan denso. No hay confusiones tóxicas habituales.',
rec:'Raíz de plantas de 2 o más años en otoño: lávala, pélala, córtala en tiras y sécala rápido. En muchas zonas es escasa: mejor cultivarla o comprarla.',
prep:'Macerado en frío de la raíz; infusión de hojas y flores.',
uses:'Tos seca e irritación de garganta y boca; ardor y molestias digestivas leves.',
cult:'Sol o media sombra, suelo fresco y profundo. Se multiplica por semilla o dividiendo la mata en otoño.',
cul:'De su raíz se hacía la pasta de malvavisco original (los «marshmallows»), antes de que se fabricaran con gelatina.',
prec:'El mucílago retrasa la absorción de otros medicamentos: tómalo 30–60 minutos antes o después. No en embarazo ni lactancia como remedio por falta de datos. Con diabetes, ojo con los jarabes azucarados.',
prob:['tos','garganta','boca','digestion'],ci:{emb:'p',lact:'p',med:'p',diab:'p',nin:'p'},
tr:{porte:['hierba'],flor:['rosa','blanca'],umb:['no'],hoja:['lobulada','entera'],olor:['no'],cuad:['no'],def:['no'],hab:['humedo','cultivada']}},
{id:'trepo',ca:'Trepó (herba blenera)',es:'Gordolobo',sci:'Verbascum thapsus, V. densiflorum',fam:'Escrofulariáceas',col:'#f2d21a',risk:2,tags:['resp'],parts:'Flores (corolas con estambres)',harv:[6,7,8],flor:[6,7,8,9],
hab:'Taludes, cunetas, claros y terrenos removidos secos y soleados, de la costa a la montaña.',
keys:['El primer año, roseta de hojas grandes, gruesas y lanudas, gris blanquecinas por las DOS caras','El segundo año, tallo único y recto de 1–2 m, lanudo, con las hojas bajando por él','Espiga larga y densa de flores AMARILLAS de 5 pétalos casi planos','Estambres con pelos (lana) blancos o naranjas'],
conf:'PELIGRO: la roseta de la dedalera (Digitalis), muy tóxica, también es peluda; pero sus hojas son verdes por arriba (blanquecinas solo por debajo), con nervios en red marcados, y sus flores son campanas colgantes púrpura o amarillas. El trepó es lanudo y gris por las dos caras y su flor es plana, amarilla, de 5 pétalos. Recoge solo con la espiga florida delante.',
rec:'Coge las flores abiertas una a una por la mañana, en tiempo seco. Sécalas rápido a la sombra y guárdalas en tarro hermético: si cogen humedad se ponen marrones y ya no sirven.',
prep:'Infusión de flores, SIEMPRE colada por tela o papel de filtro.',
uses:'Irritación de garganta con tos seca en el resfriado.',
cult:'Bienal; se siembra sola en suelos secos, pobres y soleados.',
cul:'Sus tallos secos se mojaban en sebo para hacer antorchas; las hojas lanudas se usaban como plantillas y mechas.',
prec:'Solo flores, y cuela muy bien la infusión: los pelillos irritan la garganta. Solo a partir de 12 años. No en embarazo ni lactancia como remedio. Las semillas son tóxicas (se usaban para atontar peces): nunca.',
prob:['tos','garganta','resfriado'],ci:{emb:'p',lact:'p',nin:'x'},
tr:{porte:['hierba','roseta'],flor:['amarilla'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['seco','ruderal']}},
{id:'primavera',ca:'Primavera (herba de Sant Pau)',es:'Prímula, primavera',sci:'Primula veris',fam:'Primuláceas',col:'#f2d21a',risk:1,tags:['resp'],parts:'Flores (con el cáliz)',harv:[3,4,5],flor:[3,4,5],
hab:'Prados, pastos y claros de bosque frescos de la montaña media y el Pirineo.',
keys:['Roseta de hojas arrugadas, ovaladas, que se estrechan en un rabillo con alas','Un tallo sin hojas, de 10–30 cm, con un ramillete de flores que cuelgan hacia un lado','Flores amarillo intenso, en tubo, con 5 manchitas naranjas en la garganta','Cáliz verde pálido, hinchado como una campanita'],
conf:'La prímula común (Primula vulgaris), de flores amarillo pálido sueltas, cada una en su rabillo, y P. elatior, de flores amarillo pálido, son parecidas e inofensivas. Por las hojas en roseta, no la confundas con plantas tóxicas sin flor: recoge solo con la flor delante.',
rec:'Coge pocas flores de cada mata y nunca la arranques: en algunas zonas escasea. Sécalas a la sombra.',
prep:'Infusión de flores con el cáliz.',
uses:'Tos con mucosidad en el resfriado (expectorante).',
cult:'Media sombra y suelo fresco; se multiplica dividiendo las matas.',
cul:'También se llama «herba de Sant Pau»; sus flores anuncian la primavera en los prados de montaña.',
prec:'Solo a partir de 12 años. No en embarazo ni lactancia como remedio. Puede irritar el estómago (gastritis, úlcera): tómala después de comer. Si eres alérgico a las primuláceas, no.',
prob:['tos','resfriado'],ci:{emb:'p',lact:'p',nin:'x',refl:'p'},
tr:{porte:['roseta'],flor:['amarilla'],umb:['si'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['bosque','humedo']}}
);
window.PACKS.push({n:16,fecha:'2026-12-11 08:45',titulo:'Tres suavizantes para la tos y la garganta',ids:['malvi','trepo','primavera'],nota:'Malvavisco para la tos seca y el ardor, gordolobo para la garganta irritada y prímula para la tos con mucosidad. Ojo con la roseta del gordolobo: se parece a la de la dedalera.'});

window.REM['malvi']={
resumen:'Tos seca e irritación de garganta y boca; ardor de estómago leve.',
dosis:{adulto:'Macerado en frío: 0,5–3 g de raíz troceada (1 cucharadita) en 150 ml de agua tibia (máximo 40 °C), 30 minutos removiendo; hasta 3 veces al día.',max:'9 g de raíz al día (3 tomas de 3 g).',ninos:'Los niños de 3 a 12 años toman dosis menores: consulta antes con el pediatra o el farmacéutico. Con miel, nunca antes de 1 año.',duracion:'Tos o garganta: si dura más de 1 semana, o hay fiebre alta o ahogo, al médico. Estómago: si dura más de 2 semanas, consulta.',inter:'Separa 30–60 minutos de cualquier medicamento: el mucílago retrasa su absorción. Con diabetes, cuidado con los jarabes.'},
recetas:[
{t:'Macerado en frío de raíz',para:'Tos seca y garganta',ing:['1 cucharadita de raíz troceada (2 g)','150 ml de agua tibia (no caliente)'],pasos:['Pon la raíz en una taza con el agua tibia.','Deja 30 minutos removiendo de vez en cuando: se volverá algo espesa.','Cuela y tómala tibia, a sorbos.'],consejo:'No la hiervas: el calor estropea el mucílago y saca el almidón.',conserva:'Recién hecha: se estropea en pocas horas.'},
{t:'Gárgaras y enjuagues',para:'Boca o garganta irritadas',ing:['2 cucharaditas de raíz','150 ml de agua tibia'],pasos:['Prepara el macerado igual, más concentrado.','Haz gárgaras y enjuagues 3–4 veces al día.','Escupe.'],consejo:'Se puede usar en adultos sin límite estricto; en niños, cuando sepan escupir.',conserva:'Recién hecho.'},
{t:'Infusión de hojas y flores',para:'Garganta y digestión',ing:['1 cucharada de hojas y flores secas','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala tibia, hasta 3 al día.'],consejo:'Más suave que la raíz.',conserva:'Recién hecha.'}
],
sobre:{hay:'No se han descrito intoxicaciones. En mucha cantidad puede dar gases o heces blandas, y retrasar la absorción de medicamentos.',sintomas:'Gases, heces blandas; que otro medicamento haga menos efecto.',consecuencias:'Leves.',hacer:['Suspende y separa de tus medicamentos.','Si un medicamento importante (por ejemplo, para el corazón o la epilepsia) parece no hacer efecto, consulta.','Si hay síntomas graves o dudas: 112 o 91 562 04 20.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre raíz de malvavisco: macerado de 0,5–3 g en 150 ml para la tos seca y la garganta, y de 2–5 g para las molestias digestivas; usar recién hecho. La temperatura tibia es una recomendación práctica, no de la EMA.'};

window.REM['trepo']={
resumen:'Garganta irritada con tos seca en el resfriado.',
dosis:{adulto:'Infusión: 1,5–2 g de flores secas (1 cucharada) en 150 ml, 3–4 veces al día.',max:'8 g de flor seca al día (4 tazas de 2 g).',ninos:'Solo a partir de 12 años.',duracion:'Si los síntomas empeoran o duran más de 1 semana, al médico.',inter:'No en embarazo ni lactancia como remedio. Nunca semillas.'},
recetas:[
{t:'Infusión de flores de trepó',para:'Garganta irritada y tos seca',ing:['1 cucharada de flores secas','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre las flores.','Tapa 10 minutos.','Cuela por un trapo fino o un filtro de café (muy importante: los pelillos irritan).'],consejo:'Endulza con miel si quieres (nunca a menores de 1 año).',conserva:'Recién hecha.'},
{t:'Mezcla pectoral suave',para:'Resfriado con tos seca',ing:['1 cucharadita de flores de trepó','1 cucharadita de flores de malva','½ cucharadita de farigola','200 ml de agua'],pasos:['Vierte el agua recién hervida sobre la mezcla.','Tapa 10 minutos.','Cuela por filtro de papel o tela.'],consejo:'Solo a partir de 12 años (por la farigola y el trepó).',conserva:'Recién hecha.'},
{t:'Secado de las flores',para:'Que no se pongan marrones',ing:['Flores recién abiertas'],pasos:['Recógelas a media mañana, sin rocío.','Extiéndelas en una capa sobre papel, a la sombra y con aire, hasta que crujan (1–3 días).','Guárdalas en un tarro hermético y opaco.'],consejo:'Si se ponen marrones o huelen a moho, tíralas.',conserva:'1 año, bien secas.'}
],
sobre:{hay:'Las flores son de muy baja toxicidad. Las semillas contienen saponinas tóxicas. El problema más frecuente son los pelillos mal colados.',sintomas:'Picor y tos por los pelillos; con semillas: náuseas, vómitos, diarrea.',consecuencias:'Leves con las flores.',hacer:['Bebe agua y deja de tomarla.','Si se han tragado semillas, sobre todo un niño: 91 562 04 20.','Si hay dificultad para respirar: 112.'],frenar:'Suspender; colar bien la próxima vez.'},
fuente:'Según la monografía de la EMA (HMPC) sobre flor de gordolobo: uso tradicional para la garganta irritada con tos seca del resfriado, solo a partir de 12 años; consultar si dura más de 1 semana.'};

window.REM['primavera']={
resumen:'Tos con mucosidad en el resfriado (ayuda a expulsar las flemas).',
dosis:{adulto:'Infusión: 1 g de flores secas (1 cucharadita rasa) en 150 ml de agua recién hervida, 3 veces al día, mejor después de comer.',max:'3 g de flor seca al día (3 tazas de 1 g).',ninos:'Solo a partir de 12 años.',duracion:'Si la tos dura más de 1 semana o hay fiebre alta, ahogo o flemas con sangre, al médico.',inter:'Tómala después de comer si tienes el estómago delicado. No en embarazo ni lactancia como remedio.'},
recetas:[
{t:'Infusión de prímula',para:'Tos con mucosidad',ing:['1 cucharadita rasa de flores secas con cáliz (1 g)','150 ml de agua'],pasos:['Vierte el agua recién hervida sobre las flores.','Tapa 10 minutos.','Cuela y tómala caliente después de comer.'],consejo:'Puedes endulzarla con miel (no a menores de 1 año).',conserva:'Recién hecha.'},
{t:'Infusión para el resfriado',para:'Catarro con flemas',ing:['1 cucharadita de prímula','1 cucharadita de flor de saúco','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala caliente, hasta 3 al día.'],consejo:'Solo adultos y mayores de 12 años.',conserva:'Recién hecha.'},
{t:'Flores en la ensalada',para:'Cocina de primavera',ing:['Unas flores frescas de prímula'],pasos:['Recógelas justo antes de comer.','Lávalas suavemente.','Añádelas al final a la ensalada.'],consejo:'Pocas cantidades; coge solo de matas abundantes.',conserva:'Mismo día.'}
],
sobre:{hay:'Baja toxicidad. En cantidad puede irritar el estómago (saponinas) y dar alergia de piel en personas sensibles.',sintomas:'Náuseas, ardor, vómitos o diarrea; picor o ronchas.',consecuencias:'Leves y pasajeras.',hacer:['Suspende.','Si hay hinchazón de cara o dificultad para respirar: 112.','Si los vómitos no ceden o se ha tomado mucha cantidad: 91 562 04 20.'],frenar:'Suspender; se pasa en horas.'},
fuente:'Según la monografía de la EMA (HMPC) sobre flor de prímula: uso tradicional como expectorante en la tos del resfriado, solo a partir de 12 años; consultar si dura más de 1 semana.'};

/* ===== Pack 17: reina dels prats, salze, bedoll (dolor, fiebre, orina) ===== */
window.NEWPL.push(
{id:'reina-prats',ca:'Reina dels prats',es:'Reina de los prados (ulmaria)',sci:'Filipendula ulmaria',fam:'Rosáceas',col:'#f4efd8',risk:2,tags:['rel','diu'],parts:'Sumidades floridas (flores)',harv:[6,7,8],flor:[6,7,8],
hab:'Prados húmedos, orillas de ríos y acequias y bosques de ribera de la montaña media y el Pirineo.',
keys:['Planta de 0,5–1,5 m de tallos rojizos','Hojas compuestas: folíolos grandes y dentados alternando con otros diminutos; el último, con 3–5 lóbulos','Ramilletes espumosos de florecillas blanco crema que salen a DISTINTAS alturas (no sombrillas)','Olor dulce a almendra o miel; las hojas frotadas huelen a medicina (salicilato)'],
conf:'PELIGRO: en los mismos sitios húmedos crecen umbelíferas de flor blanca mortales, como la enante (Oenanthe crocata) y la cicuta: tienen sombrillas (todos los radios desde un punto) y hojas de perejil. La reina dels prats tiene ramilletes irregulares y hojas con folíolos grandes y diminutos alternos. Recoge solo con la flor delante.',
rec:'Corta las sumidades recién abiertas en tiempo seco y sécalas rápido a la sombra. No recojas en prados abonados o junto a carreteras.',
prep:'Infusión de flores (sin hervir).',
uses:'Fiebre del resfriado y dolores articulares leves (lleva salicilatos, como la aspirina).',
cult:'Media sombra y suelo siempre húmedo; muy decorativa junto a estanques.',
cul:'De sus flores (Spiraea) se aisló el ácido salicílico, y de ahí viene el nombre «a-spirina».',
prec:'Contiene salicilatos: NO si eres alérgico a la aspirina, tienes asma por aspirina, úlcera, problemas de coagulación o tomas anticoagulantes o antiinflamatorios. Solo adultos (por el síndrome de Reye en menores). No en embarazo ni lactancia.',
prob:['resfriado','musculos'],ci:{emb:'x',lact:'x',nin:'x',ado:'x',antic:'x',refl:'p',asma:'p',med:'p'},
tr:{porte:['hierba'],flor:['blanca'],umb:['no'],hoja:['compuesta'],olor:['si'],cuad:['no'],def:['no'],hab:['humedo']}},
{id:'salze',ca:'Salze',es:'Sauce',sci:'Salix alba, S. purpurea, S. fragilis',fam:'Salicáceas',col:'#d8d49a',risk:2,tags:['rel'],parts:'Corteza de ramas jóvenes',harv:[2,3,4],flor:[3,4],
hab:'Orillas de ríos, barrancos y suelos húmedos de toda Cataluña.',
keys:['Árbol o arbusto de orillas de río, con ramas largas y flexibles','Hojas alternas, estrechas y lanceoladas, finamente dentadas; en el sauce blanco, plateadas por debajo','Amentos (candelillas) que salen a finales de invierno','Corteza amarga; las ramas de 2–3 años se pelan fácil en primavera'],
conf:'PELIGRO: en ramblas y orillas crece la adelfa (baladre), mortal, también de hojas largas y estrechas. La adelfa tiene hojas GRUESAS y duras como cuero, de borde liso SIN dientes, con un nervio central blanco muy marcado y muchísimos nervios finos paralelos, y van de TRES en tres alrededor del tallo; da flores rosas o blancas vistosas y frutos en vaina larga. El sauce tiene hojas finas y flexibles, con el borde finamente dentado, y amentos (candelillas) a finales de invierno. Ojo: en la sarga (S. purpurea) las hojas pueden salir casi de dos en dos; fíjate en los dientes y en el grosor. Otros sauces se usan igual.',
rec:'En primavera, corta algunas ramas de 2–3 años (de árboles podados o de mimbreras) y pela la corteza en tiras; sécala al sol o a la sombra. Nunca anilles el tronco: mataría el árbol.',
prep:'Decocción de corteza.',
uses:'Fiebre del resfriado, dolor de cabeza y dolores articulares leves (salicina, precursora de la aspirina).',
cult:'Muy fácil por esqueje en suelo húmedo.',
cul:'Hipócrates ya usaba la corteza de sauce para la fiebre; con sus ramas se tejen cestos (mimbre).',
prec:'Contiene salicilatos: NO si eres alérgico a la aspirina, tienes asma por aspirina, úlcera, problemas de coagulación, enfermedad del riñón o del hígado, o tomas anticoagulantes o antiinflamatorios. Solo adultos. No en embarazo ni lactancia, ni con déficit de G6PD (favismo). No la sumes a la aspirina.',
prob:['resfriado','musculos'],ci:{emb:'x',lact:'x',nin:'x',ado:'x',antic:'x',ren:'x',hig:'x',refl:'p',asma:'p',med:'p'},
tr:{porte:['arbol'],flor:['verde','amarilla'],umb:['no'],hoja:['entera','lineal'],olor:['no'],cuad:['no'],def:['no'],hab:['humedo']}},
{id:'bedoll',ca:'Bedoll',es:'Abedul',sci:'Betula pendula',fam:'Betuláceas',col:'#c8c890',risk:1,tags:['diu'],parts:'Hojas',harv:[5,6],flor:[3,4],
hab:'Bosques claros y claros de hayedos y pinares del Pirineo, Montseny y montaña húmeda; también plantado en parques.',
keys:['Árbol esbelto de corteza BLANCA con marcas negras','Ramas finas y colgantes','Hojas en forma de rombo o triángulo, con doble dentado y rabillo largo','Amentos colgantes en primavera; frutitos con dos alas'],
conf:'Inconfundible por la corteza blanca. El álamo blanco (àlber) también tiene corteza clara, pero sus hojas son lobuladas y blancas y algodonosas por debajo.',
rec:'Hojas jóvenes de mayo y junio, de árboles sanos y lejos del tráfico; sécalas a la sombra.',
prep:'Infusión de hojas, con mucha agua.',
uses:'Aumentar la orina para «lavar» las vías urinarias en molestias leves.',
cult:'Árbol de clima fresco; en zonas cálidas sufre.',
cul:'Su savia de primavera se bebe en países nórdicos; con la corteza se hacía piel de libro y canoas.',
prec:'Solo a partir de 12 años. NO si te han dicho que bebas poco líquido o tienes edemas por problemas de corazón o riñón. Si hay fiebre, dolor al orinar, sangre en la orina o retención, al médico. Si tienes alergia al polen de abedul, no la tomes. No en embarazo ni lactancia como remedio, por falta de datos.',
prob:['liquidos'],ci:{emb:'p',lact:'p',nin:'x',ren:'x',cor:'p',diur:'p'},
tr:{porte:['arbol'],flor:['verde','ninguna'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['bosque','cultivada']}}
);
window.PACKS.push({n:17,fecha:'2026-12-11 09:00',titulo:'Las «aspirinas» del campo y un diurético',ids:['reina-prats','salze','bedoll'],nota:'Reina de los prados y sauce contienen salicilatos, de los que nació la aspirina: mismas precauciones que ella. El abedul ayuda a lavar las vías urinarias.'});

window.REM['reina-prats']={
resumen:'Fiebre del resfriado y dolores articulares leves.',
dosis:{adulto:'Infusión: 2 g de flores secas (1 cucharada rasa) en 150 ml de agua caliente (no hirviendo), hasta 3 veces al día (máximo 6 g al día).',max:'3 tazas y 6 g de flor al día.',ninos:'Nunca en menores de 18 años (salicilatos).',duracion:'Fiebre: si dura más de 3 días, al médico. Dolor articular: si dura más de 1 semana, consulta.',inter:'No con aspirina, anticoagulantes ni antiinflamatorios. No con alergia a la aspirina, asma, úlcera, embarazo o lactancia.'},
recetas:[
{t:'Infusión de reina dels prats',para:'Fiebre del resfriado',ing:['1 cucharada de flores secas','150 ml de agua'],pasos:['Calienta el agua hasta que empiece a humear, sin que hierva.','Vierte sobre las flores, tapa 10 minutos.','Cuela y tómala caliente.'],consejo:'No la hiervas: se pierden los salicilatos.',conserva:'Recién hecha.'},
{t:'Infusión para el dolor articular',para:'Molestias articulares leves',ing:['1 cucharada de flores','½ cucharadita de corteza de sauce','200 ml de agua'],pasos:['Hierve 5 minutos solo la corteza.','Apaga, añade las flores y tapa 10 minutos.','Cuela; hasta 2 al día.'],consejo:'Ambas tienen salicilatos: no superes 2 tazas al día y nunca junto a aspirina.',conserva:'Recién hecha.'},
{t:'Secado de las flores',para:'Guardarlas bien',ing:['Sumidades recién abiertas'],pasos:['Extiéndelas en una capa sobre papel, a la sombra.','Gíralas al día siguiente.','Cuando crujan, guárdalas en tarro hermético.'],consejo:'Si pierden el olor a miel, ya no sirven.',conserva:'1 año.'}
],
sobre:{hay:'Sí, como la aspirina en exceso, aunque es raro con infusiones.',sintomas:'Ardor o dolor de estómago, náuseas; pitidos en los oídos, mareo; en alérgicos, ronchas o ahogo; sangrados con anticoagulantes.',consecuencias:'Úlcera o sangrado digestivo en personas sensibles; reacción alérgica grave en alérgicos a la aspirina.',hacer:['Si hay ahogo, hinchazón de cara, vómitos con sangre o heces negras: 112.','Deja de tomarla.','Si se ha tomado mucha cantidad o un niño la ha tomado: 91 562 04 20.'],frenar:'Suspender; en el hospital se trata como una intoxicación por salicilatos.'},
fuente:'La EMA (HMPC) tiene monografías de flor y sumidad de reina de los prados, de uso tradicional para la fiebre del resfriado y los dolores articulares leves en adultos. Dosis prudentes.'};

window.REM['salze']={
resumen:'Fiebre del resfriado, dolor de cabeza y dolores articulares leves.',
dosis:{adulto:'Decocción: 1–3 g de corteza troceada (1 cucharadita) en 150 ml, hervir 5 minutos; 2–3 veces al día.',max:'9 g de corteza al día (3 tazas de 3 g).',ninos:'Nunca en menores de 18 años (salicilatos).',duracion:'Fiebre: si dura más de 3 días, al médico. Dolor de cabeza: si dura más de 1 día, consulta. Dolor articular: máximo 4 semanas.',inter:'No con aspirina, anticoagulantes, antiinflamatorios ni metotrexato. No con alergia a la aspirina, asma, úlcera, riñón o hígado enfermos, embarazo o lactancia.'},
recetas:[
{t:'Decocción de corteza de sauce',para:'Fiebre y dolor de cabeza',ing:['1 cucharadita de corteza seca troceada','150 ml de agua'],pasos:['Pon la corteza en agua fría y lleva a hervor.','Hierve 5 minutos a fuego bajo y deja reposar 10.','Cuela y tómala después de comer.'],consejo:'Es muy amarga: puedes añadir un poco de miel (no a menores de 1 año).',conserva:'Recién hecha.'},
{t:'Infusión mixta para el resfriado',para:'Fiebre y malestar',ing:['½ cucharadita de corteza de sauce','1 cucharadita de flor de saúco','1 cucharadita de tila','250 ml de agua'],pasos:['Hierve la corteza 5 minutos.','Apaga, añade saúco y tila, tapa 10 minutos.','Cuela; hasta 2 al día.'],consejo:'Solo adultos.',conserva:'Recién hecha.'},
{t:'Pelar y secar la corteza',para:'Preparar la corteza en primavera',ing:['Ramas de 2–3 años'],pasos:['Haz un corte a lo largo con una navaja y despega la corteza.','Córtala en trocitos de 1–2 cm.','Sécala extendida y guárdala en tarro.'],consejo:'Solo de árboles podados o ramas que puedas cortar; nunca anilles el tronco.',conserva:'1 año.'}
],
sobre:{hay:'Sí, como la aspirina en exceso.',sintomas:'Ardor o dolor de estómago, náuseas, vómitos; pitidos en los oídos, mareo, respiración rápida; ronchas o ahogo en alérgicos; sangrados.',consecuencias:'Úlcera o sangrado digestivo; reacción alérgica grave; intoxicación por salicilatos si se toma mucha cantidad.',hacer:['Si hay ahogo, hinchazón, vómitos con sangre, heces negras, confusión o respiración muy rápida: 112.','Deja de tomarla.','Si se ha tomado mucha cantidad o un niño la ha tomado: 91 562 04 20.'],frenar:'En el hospital se trata como una intoxicación por salicilatos.'},
fuente:'Según la monografía de la EMA (HMPC) sobre corteza de sauce: uso tradicional para dolores articulares leves, fiebre del resfriado y dolor de cabeza, solo adultos; consultar si la fiebre dura más de 3 días o el dolor de cabeza más de 1.'};

window.REM['bedoll']={
resumen:'Aumentar la orina para lavar las vías urinarias en molestias leves.',
dosis:{adulto:'Infusión: 2–3 g de hojas secas (1 cucharada) en 150 ml, 3–4 veces al día, bebiendo además mucha agua (2 litros al día).',max:'12 g de hoja seca al día (4 tazas de 3 g).',ninos:'Solo a partir de 12 años.',duracion:'De 2 a 4 semanas. Si hay fiebre, dolor al orinar, sangre en la orina o retención, al médico.',inter:'No si debes beber poco líquido o tienes edemas por problemas de corazón o riñón. Ojo con los diuréticos.'},
recetas:[
{t:'Infusión de hojas de abedul',para:'Lavar las vías urinarias',ing:['1 cucharada de hojas secas','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos.','Cuela; tómala entre horas, con un vaso de agua más.'],consejo:'Lo importante es beber mucho líquido durante el tratamiento.',conserva:'Recién hecha.'},
{t:'Mezcla depurativa suave',para:'Retención leve de líquidos',ing:['1 cucharadita de abedul','1 cucharadita de cola de caballo','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Hasta 3 al día, con abundante agua.'],consejo:'Solo a partir de 12 años. No más de 4 semanas.',conserva:'Recién hecha.'},
{t:'Secado de las hojas',para:'Guardarlas',ing:['Hojas jóvenes de mayo'],pasos:['Extiéndelas a la sombra sobre papel.','Cuando crujan, desmenúzalas.','Guárdalas en tarro hermético.'],consejo:'Coge de muchas ramas, pocas de cada una.',conserva:'1 año.'}
],
sobre:{hay:'No se han descrito intoxicaciones. Puede dar molestias digestivas o alergia en personas sensibles al polen de abedul.',sintomas:'Náuseas, diarrea, picor o ronchas.',consecuencias:'Leves.',hacer:['Suspende.','Si hay ahogo o hinchazón de cara: 112.','Ante cualquier duda: 91 562 04 20.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre hoja de abedul: uso tradicional para aumentar la orina y lavar las vías urinarias en molestias leves, a partir de 12 años, durante 2 a 4 semanas.'};

/* ===== Pack 18: boixerola, bruguerola, vara d'or (vías urinarias) ===== */
window.NEWPL.push(
{id:'boixerola',ca:'Boixerola',es:'Gayuba',sci:'Arctostaphylos uva-ursi',fam:'Ericáceas',col:'#f2d8dc',risk:3,tags:['diu'],parts:'Hojas',harv:[4,5,6,9,10],flor:[3,4,5,6],
hab:'Pinares claros, matorrales y pedregales de montaña media y alta, sobre todo en el Prepirineo y el Pirineo.',
keys:['Mata RASTRERA que forma alfombras, de ramas leñosas largas','Hojas alternas, pequeñas (1–3 cm), duras, brillantes, en forma de cuña (más anchas en la punta), sin dientes','Por debajo, red de nervios finos marcada y SIN puntitos','Flores en campanita blanco rosado y bayas ROJAS harinosas'],
conf:'PELIGRO: el boj (boix, Buxus), tóxico, tiene hojas parecidas pero OPUESTAS (de dos en dos), con una muesca en la punta, olor fuerte y es un arbusto erguido, no rastrero. El arándano rojo (Vaccinium vitis-idaea), inofensivo, tiene puntitos oscuros en el envés y el borde algo enrollado. Si las hojas van de dos en dos, no es gayuba.',
rec:'Hojas en primavera u otoño, cortando ramitas aquí y allá sin arrancar la mata (crece muy despacio). Sécalas al aire.',
prep:'Infusión o macerado en frío de hojas.',
uses:'Infecciones urinarias bajas leves y repetidas en mujeres adultas (escozor y ganas frecuentes de orinar), tras descartar algo grave con el médico.',
cult:'Difícil fuera de su hábitat; prefiere suelo pobre y bien drenado.',
cul:'Su nombre en latín, uva-ursi, significa «uva de oso»: los osos comen sus bayas.',
prec:'Solo mujeres adultas, máximo 1 semana y pocas veces al año. NO en embarazo, lactancia, menores de 18 años ni con enfermedad del riñón. Puede dar náuseas y oscurecer la orina. Si hay fiebre, dolor de riñones o sangre en la orina, o no mejora en 4 días, al médico.',
prob:['liquidos'],ci:{emb:'x',lact:'x',nin:'x',ado:'x',ren:'x',refl:'p',med:'p'},
tr:{porte:['arbusto'],flor:['blanca','rosa'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['seco','bosque']}},
{id:'bruguerola',ca:'Bruguerola',es:'Brecina',sci:'Calluna vulgaris',fam:'Ericáceas',col:'#d8a0d0',risk:1,tags:['diu'],parts:'Sumidades floridas',harv:[8,9,10],flor:[8,9,10],
hab:'Brezales, pinares y robledales sobre suelos ÁCIDOS de montaña (Montseny, Guilleries, Pirineo).',
keys:['Mata leñosa baja de 20–80 cm','Hojas diminutas (1–3 mm), como escamas, pegadas al tallo en 4 filas','Flores rosadas pequeñas en racimos largos, a finales de verano y otoño','El color rosa lo da sobre todo el cáliz, más largo que la corola'],
conf:'Los brezos (Erica) se le parecen pero tienen hojas en aguja en grupos de 3–4 alrededor del tallo y flores en campanita donde manda la corola; se han usado de forma parecida y no son tóxicos. El rododendro del Pirineo (Rhododendron ferrugineum), tóxico, es muy distinto: hojas grandes y coriáceas, rojizas por debajo.',
rec:'Corta las puntas floridas a finales de verano, sin arrancar la mata. Sécalas a la sombra.',
prep:'Infusión de sumidades floridas.',
uses:'Uso tradicional para aumentar la orina en molestias urinarias leves.',
cult:'Necesita suelo ácido y fresco; muy usada en jardinería.',
cul:'Da una miel oscura y aromática muy apreciada; sus ramas se usaban para escobas y tejados.',
prec:'No hay monografía europea propia. Solo adultos y pocos días. No con enfermedad del riñón, edemas por corazón o riñón, embarazo ni lactancia.',
prob:['liquidos'],ci:{emb:'p',lact:'p',nin:'x',ado:'x',ren:'p'},
tr:{porte:['arbusto'],flor:['rosa','lila'],umb:['no'],hoja:['lineal'],olor:['no'],cuad:['no'],def:['no'],hab:['bosque','seco']}},
{id:'vara-or',ca:'Vara d\'or',es:'Vara de oro',sci:'Solidago virgaurea',fam:'Asteráceas (compuestas)',col:'#f2c81a',risk:2,tags:['diu'],parts:'Sumidades floridas',harv:[7,8,9],flor:[7,8,9,10],
hab:'Claros de bosque, márgenes y prados de montaña media y Pirineo.',
keys:['Hierba de 20–80 cm, de tallo erguido, sin ramas abajo','Hojas alternas, simples, lanceoladas, algo dentadas; las de abajo con rabillo','Cabezuelas pequeñas (1–1,5 cm) amarillas en racimos alargados','Cada cabezuela con pocas lígulas amarillas (6–12)','Brácteas de la cabezuela desiguales, solapadas en varias filas como tejas (el Senecio tiene una sola fila con un collarete en la base)'],
conf:'PELIGRO: los Senecio, con alcaloides que dañan el hígado, también son compuestas amarillas. Algunos tienen hojas simples y lanceoladas como la vara d\'or (Senecio doronicum de los prados de montaña, S. ovatus de los claros de bosque) o simples y muy estrechas (S. inaequidens de las cunetas): la hoja NO basta. Da la vuelta a una cabezuela y mira las brácteas: el Senecio tiene UNA sola fila de brácteas iguales, como un vasito, con un collarete de bracteolas cortas en la base, a menudo de punta negra; la vara d\'or tiene brácteas desiguales, amarillentas y solapadas en VARIAS filas, como tejas. Además, la vara d\'or tiene cabezuelas pequeñas (1–1,5 cm) repartidas en un racimo alargado, no en un ramillete plano. Si no ves las brácteas en tejas, no la recojas. Las vara d\'or americanas (S. canadensis, invasoras) forman panículas grandes como plumas.',
rec:'Corta las sumidades al empezar a florecer, en tiempo seco. Sécalas a la sombra.',
prep:'Infusión de sumidades floridas.',
uses:'Aumentar la orina para lavar las vías urinarias en molestias leves.',
cult:'Sol o media sombra, cualquier suelo; perenne.',
cul:'Su nombre latino, Solidago, viene de «solidare», curar: se usaba para cerrar heridas.',
prec:'Solo a partir de 12 años. NO si tienes edemas por problemas de corazón o riñón o te han dicho que bebas poco. No con alergia a las compuestas, embarazo ni lactancia. Si hay fiebre, dolor al orinar o sangre en la orina, al médico.',
prob:['liquidos'],ci:{emb:'p',lact:'p',nin:'x',ren:'x',cor:'p',comp:'x',diur:'p'},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['bosque','seco']}}
);
window.PACKS.push({n:18,fecha:'2026-12-11 09:20',titulo:'Tres plantas para las vías urinarias',ids:['boixerola','bruguerola','vara-or'],nota:'La gayuba, para infecciones urinarias leves en mujeres adultas y solo una semana; la brecina y la vara de oro, para lavar las vías urinarias. Ojo con el boj (parecido a la gayuba) y con los Senecio (parecidos a la vara de oro).'});

window.REM['boixerola']={
resumen:'Infecciones urinarias bajas leves y repetidas en mujeres adultas, tras descartar algo grave con el médico.',
dosis:{adulto:'Infusión o macerado en frío: 2–2,5 g de hoja seca troceada (1 cucharadita colmada) en 150 ml, hasta 3 veces al día. Solo mujeres adultas.',max:'3 tazas y nunca más de 8 g de hoja al día.',ninos:'Nunca en menores de 18 años.',duracion:'Máximo 1 semana, y no más de unas pocas veces al año. Si no mejora en 4 días, o hay fiebre, dolor de riñones o sangre en la orina: al médico.',inter:'No en embarazo, lactancia ni con enfermedad del riñón. No con medicamentos o alimentos que acidifican la orina (mucho arándano, vitamina C en dosis altas). Bebe bastante agua.'},
recetas:[
{t:'Macerado en frío de gayuba',para:'Escozor urinario leve (mujer adulta)',ing:['1 cucharadita colmada de hojas troceadas','150 ml de agua fría'],pasos:['Deja las hojas en el agua fría, dentro de la nevera, durante 6–12 horas.','Cuela.','Tíbiala si quieres y tómala; hasta 3 al día.'],consejo:'En frío saca menos taninos: sienta mejor al estómago.',conserva:'Tómala en cuanto la cueles.'},
{t:'Infusión de gayuba',para:'Alternativa rápida',ing:['1 cucharadita colmada de hojas','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10–15 minutos.','Cuela; tómala después de comer.'],consejo:'Puede dar náuseas: tómala con comida.',conserva:'Recién hecha.'},
{t:'Cómo reconocer la hoja',para:'No confundirla con el boj',ing:['Una ramita'],pasos:['Mira la disposición: alterna (una por nudo).','Dale la vuelta: red de nervios fina y sin puntitos.','Comprueba el porte rastrero y, si hay, las bayas rojas.'],consejo:'Hojas de dos en dos con muesca en la punta = boj: tóxico.',conserva:'Hojas secas, 1 año.'}
],
sobre:{hay:'Sí: tomada en cantidad o mucho tiempo, la hidroquinona de la hoja puede dañar el hígado; además irrita el estómago.',sintomas:'Náuseas, vómitos, dolor de estómago; orina oscura verdosa (normal y sin importancia); con uso prolongado, cansancio y daño hepático.',consecuencias:'Normalmente leves; riesgo hepático con uso largo.',hacer:['Si hay vómitos que no ceden, piel u ojos amarillos o mucha cantidad tomada: 91 562 04 20.','Si se ha confundido con boj y hay vómitos, mareo o convulsiones: 112.','Deja de tomarla.'],frenar:'Suspender; el médico valora el hígado si hubo uso largo.'},
fuente:'Según la monografía de la EMA (HMPC) sobre hoja de gayuba: infecciones urinarias bajas leves y repetidas, solo en mujeres adultas tras descartar problemas graves, máximo 1 semana; consultar si dura más de 4 días; contraindicada con enfermedad renal.'};

window.REM['bruguerola']={
resumen:'Uso tradicional para aumentar la orina en molestias urinarias leves.',
dosis:{adulto:'Infusión: 1,5–2 g de sumidades secas (1 cucharadita colmada) en 150 ml, hasta 3 veces al día.',max:'6 g de sumidad seca al día (3 tazas de 2 g).',ninos:'No: no hay datos en niños.',duracion:'Máximo 2 semanas. Si hay fiebre, dolor al orinar o sangre en la orina, al médico.',inter:'No con enfermedad del riñón o edemas por corazón o riñón. No en embarazo ni lactancia.'},
recetas:[
{t:'Infusión de brecina',para:'Molestias urinarias leves',ing:['1 cucharadita colmada de sumidades floridas secas','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos.','Cuela; tómala entre horas con un vaso de agua más.'],consejo:'Lo importante es beber mucha agua.',conserva:'Recién hecha.'},
{t:'Mezcla urinaria suave',para:'Lavar las vías urinarias',ing:['1 cucharadita de brecina','1 cucharadita de hoja de abedul','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Hasta 3 al día.'],consejo:'Solo adultos y no más de 2 semanas.',conserva:'Recién hecha.'},
{t:'Secado',para:'Guardar las sumidades',ing:['Puntas floridas'],pasos:['Haz ramilletes pequeños.','Cuélgalos boca abajo a la sombra.','Desgrana las flores secas y guárdalas en tarro.'],consejo:'Si pierden el color rosa, están viejas.',conserva:'1 año.'}
],
sobre:{hay:'No se han descrito intoxicaciones.',sintomas:'Molestias digestivas leves.',consecuencias:'Leves.',hacer:['Suspende.','Si hay síntomas graves: 112.','Si dudas de la planta (rododendro): 91 562 04 20.'],frenar:'Suspender.'},
fuente:'No hay monografía de la EMA propia para la brecina (solo aparece en mezclas de tisanas). Uso tradicional; dosis prudentes.'};

window.REM['vara-or']={
resumen:'Aumentar la orina para lavar las vías urinarias en molestias leves.',
dosis:{adulto:'Infusión: 3–5 g de sumidades secas (1 cucharada colmada) en 150 ml, 2–4 veces al día, bebiendo además mucha agua.',max:'20 g de sumidad seca al día (4 tazas de 5 g).',ninos:'Solo a partir de 12 años.',duracion:'De 2 a 4 semanas. Si hay fiebre, dolor al orinar o sangre en la orina, al médico.',inter:'No con edemas por problemas de corazón o riñón. No con alergia a las compuestas. Ojo con los diuréticos.'},
recetas:[
{t:'Infusión de vara de oro',para:'Lavar las vías urinarias',ing:['1 cucharada colmada de sumidades secas','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos.','Cuela; tómala entre horas con un vaso de agua más.'],consejo:'Bebe unos 2 litros de líquido al día durante el tratamiento.',conserva:'Recién hecha.'},
{t:'Mezcla depurativa',para:'Retención leve de líquidos',ing:['1 cucharadita de vara de oro','1 cucharadita de abedul','1 cucharadita de cola de caballo','250 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Hasta 3 al día.'],consejo:'A partir de 12 años; máximo 4 semanas. Cola de caballo comprada en herbolario (la de pantano es tóxica).',conserva:'Recién hecha.'},
{t:'Secado de sumidades',para:'Guardarlas',ing:['Sumidades al empezar a florecer'],pasos:['Haz ramilletes y cuélgalos boca abajo a la sombra.','Cuando crujan, trocéalas.','Guárdalas en tarro hermético.'],consejo:'Recógelas antes de que salga el vilano.',conserva:'1 año.'}
],
sobre:{hay:'No se han descrito intoxicaciones; puede dar alergia en personas sensibles a las compuestas.',sintomas:'Molestias digestivas, picor o ronchas.',consecuencias:'Leves.',hacer:['Suspende.','Si hay ahogo o hinchazón de cara: 112.','Si dudas de si era un Senecio: 91 562 04 20.'],frenar:'Suspender.'},
fuente:'La EMA (HMPC) tiene una monografía de uso tradicional sobre sumidad de vara de oro para lavar las vías urinarias en molestias leves (a partir de 12 años). Dosis habituales de 3–5 g por taza.'};

/* ===== Pack 19: gerdera, esbarzer, maduixera (diarrea, boca, regla) ===== */
window.NEWPL.push(
{id:'gerdera',ca:'Gerdera',es:'Frambueso',sci:'Rubus idaeus',fam:'Rosáceas',col:'#f2ece8',risk:1,tags:['dig'],parts:'Hojas',harv:[5,6,7],flor:[5,6,7],
hab:'Claros y márgenes de bosques húmedos de montaña (hayedos, abetales) y pedregales del Pirineo; también cultivada.',
keys:['Arbusto de 1–2 m con tallos erguidos de pinchos finos y débiles','Hojas compuestas de 3–7 folíolos dentados, verdes arriba y BLANCAS y algodonosas debajo','Flores blancas pequeñas, colgantes, con pétalos más cortos que el cáliz','Frambuesas rojas que se separan huecas del receptáculo'],
conf:'Se parece a la zarzamora (esbarzer), también útil, que tiene aguijones fuertes y curvos, tallos arqueados y moras negras. No hay confusiones tóxicas habituales en la hoja.',
rec:'Hojas jóvenes antes o durante la floración, de plantas sanas. Sécalas a la sombra: si fermentan o enmohecen, tíralas.',
prep:'Infusión de hojas.',
uses:'Calambres leves de la regla, inflamación leve de boca y garganta (enjuagues) y diarrea leve.',
cult:'Media sombra, suelo fresco y ácido; se multiplica por hijuelos.',
cul:'En la tradición popular inglesa, el «té de hoja de frambueso» se daba al final del embarazo; hoy no se recomienda sin consejo médico.',
prec:'Solo adultos. NO en embarazo (sin consejo médico) ni lactancia. Diarrea: si dura más de 3 días, hay fiebre o sangre, al médico.',
prob:['diarrea','boca','garganta'],ci:{emb:'x',lact:'x',nin:'x',ado:'x'},
tr:{porte:['arbusto','arbol'],flor:['blanca'],umb:['no'],hoja:['compuesta'],olor:['no'],cuad:['no'],def:['espinas'],hab:['bosque','cultivada']}},
{id:'esbarzer',ca:'Esbarzer',es:'Zarzamora',sci:'Rubus ulmifolius, R. fruticosus',fam:'Rosáceas',col:'#f2c8d8',risk:1,tags:['dig','coc'],parts:'Hojas (y moras para comer)',harv:[4,5,6],flor:[5,6,7],
hab:'Setos, márgenes de caminos, riberas y solares de toda Cataluña.',
keys:['Arbusto enmarañado de tallos largos, arqueados, con aguijones fuertes y curvos','Hojas compuestas de 3–5 folíolos en mano, dentados, blanquecinos debajo','Flores blancas o rosadas de 5 pétalos en racimos','Moras: frutos rojos que maduran NEGROS, que se separan con su centro blanco'],
conf:'PELIGRO al coger moras: la hierba carmín (Phytolacca americana), naturalizada en cunetas y riberas, tiene bayas negro púrpura TÓXICAS en racimos alargados colgantes, tallos rojizos SIN pinchos y hojas grandes enteras. Las moras van en grupitos en tallos con aguijones.',
rec:'Hojas tiernas en primavera, con guantes. Las moras, maduras, lejos de carreteras y de setos tratados con herbicida.',
prep:'Infusión de hojas; moras frescas o en mermelada.',
uses:'Diarrea leve; enjuagues y gárgaras para boca y garganta irritadas (astringente).',
cult:'No hace falta: invade sola. Hay variedades sin espinas para huerto.',
cul:'Las moras de final de verano son una tradición de excursión; con sus tallos se ataban gavillas.',
prec:'No hay monografía europea propia para la hoja. Solo adultos como remedio. Diarrea: si dura más de 3 días o hay fiebre o sangre, al médico.',
prob:['diarrea','boca','garganta'],ci:{emb:'p',lact:'p',nin:'x',ado:'x'},
tr:{porte:['arbusto','arbol'],flor:['blanca','rosa'],umb:['no'],hoja:['compuesta'],olor:['no'],cuad:['no'],def:['espinas'],hab:['ruderal','bosque']}},
{id:'maduixera',ca:'Maduixera',es:'Fresa silvestre',sci:'Fragaria vesca',fam:'Rosáceas',col:'#f6f2ea',risk:1,tags:['dig','diu','coc'],parts:'Hojas (y fresas para comer)',harv:[4,5,6,7],flor:[4,5,6],
hab:'Claros y márgenes de bosques frescos, taludes y prados de montaña media.',
keys:['Hierba baja en roseta, con estolones que enraízan','Hojas de 3 folíolos dentados, con pelos sedosos','Flores BLANCAS de 5 pétalos','Fresitas rojas, aromáticas, con las semillas por fuera'],
conf:'La fresa de la India (Duchesnea indica), de jardines y cunetas, tiene flores AMARILLAS y fresas insípidas, con el fruto mirando hacia arriba; no es tóxica, pero no sirve. Las Potentilla parecidas tampoco dan fresa.',
rec:'Hojas en primavera, de plantas sanas y sin barro; sécalas rápido a la sombra.',
prep:'Infusión de hojas.',
uses:'Diarrea leve; molestias urinarias leves (aumenta la orina).',
cult:'Media sombra, suelo fresco y rico; se multiplica por estolones.',
cul:'La fresa silvestre ya se cultivaba en los jardines medievales; las fresas grandes de hoy son un híbrido americano.',
prec:'Solo a partir de 12 años. Alergia a las fresas: no. Diarrea más de 3 días o molestias urinarias más de 2 semanas, al médico.',
prob:['diarrea','liquidos'],ci:{nin:'x',emb:'p',lact:'p',cor:'x',ren:'x'},
tr:{porte:['roseta','hierba'],flor:['blanca'],umb:['no'],hoja:['compuesta'],olor:['no'],cuad:['no'],def:['no'],hab:['bosque','cultivada']}}
);
window.PACKS.push({n:19,fecha:'2026-12-11 09:40',titulo:'Hojas astringentes de frutos del bosque',ids:['gerdera','esbarzer','maduixera'],nota:'Frambueso, zarzamora y fresa silvestre: hojas para la diarrea leve y la boca, y frutos para comer. Ojo al coger moras: la hierba carmín, de bayas negras tóxicas, crece en los mismos márgenes.'});

window.REM['gerdera']={
resumen:'Calambres leves de la regla, boca y garganta irritadas (enjuagues) y diarrea leve.',
dosis:{adulto:'Infusión: 1,5–3 g de hojas secas (1 cucharada) en 150 ml, hasta 3–4 veces al día. Enjuagues: la misma infusión, varias veces al día.',max:'4 tazas al día.',ninos:'Solo adultos.',duracion:'Regla o boca: si dura más de 1 semana o empeora, consulta. Diarrea: si dura más de 3 días, al médico.',inter:'No en embarazo sin consejo médico, ni en lactancia.'},
recetas:[
{t:'Infusión de hoja de frambueso',para:'Calambres leves de la regla',ing:['1 cucharada de hojas secas','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos.','Cuela y tómala caliente, hasta 3 al día.'],consejo:'Con una bolsa de agua caliente en la tripa funciona mejor.',conserva:'Recién hecha.'},
{t:'Enjuague astringente',para:'Encías o garganta irritadas',ing:['2 cucharadas de hojas','200 ml de agua'],pasos:['Prepara la infusión más concentrada y deja templar.','Haz enjuagues o gárgaras 3–4 veces al día.','Escupe.'],consejo:'Se puede añadir una pizca de sal.',conserva:'Recién hecho.'},
{t:'Infusión para la diarrea leve',para:'Diarrea leve',ing:['1 cucharada de hojas de frambueso','1 cucharadita de hojas de fresa','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala a sorbos con mucha agua o suero oral aparte.'],consejo:'Lo más importante en la diarrea es beber para no deshidratarse.',conserva:'Recién hecha.'}
],
sobre:{hay:'No se han descrito intoxicaciones. En mucha cantidad puede dar estreñimiento o molestias de estómago (taninos).',sintomas:'Estreñimiento, náuseas.',consecuencias:'Leves.',hacer:['Suspende.','Si hay deshidratación (no orina, muy decaído) por la diarrea: 112.','Ante cualquier duda: 91 562 04 20.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre hoja de frambueso: uso tradicional para calambres leves de la regla, boca y garganta y diarrea leve, solo en adultos; consultar si la diarrea dura más de 3 días.'};

window.REM['esbarzer']={
resumen:'Diarrea leve; enjuagues y gárgaras para boca y garganta irritadas.',
dosis:{adulto:'Infusión: 1,5 g de hojas secas (1 cucharadita colmada) en 150 ml, hasta 3 veces al día.',max:'3 tazas y 4,5 g de hoja al día.',ninos:'Como remedio, solo adultos.',duracion:'Diarrea: si dura más de 3 días, o hay fiebre o sangre, al médico. Boca: si dura más de 1 semana, consulta.',inter:'Los taninos pueden reducir la absorción del hierro: sepáralo 2 horas de suplementos de hierro.'},
recetas:[
{t:'Infusión de hoja de zarza',para:'Diarrea leve',ing:['1 cucharadita colmada (1,5 g) de hojas secas','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos.','Cuela; tómala a sorbos, hasta 3 al día.'],consejo:'Bebe además mucha agua o suero oral.',conserva:'Recién hecha.'},
{t:'Gárgaras de zarza',para:'Garganta o encías irritadas',ing:['2 cucharaditas colmadas (3 g) de hojas','200 ml de agua'],pasos:['Hierve 5 minutos.','Deja templar y cuela.','Gárgaras 3–4 veces al día; escupe.'],consejo:'Un poco de miel suaviza (nunca a menores de 1 año).',conserva:'Recién hecho.'},
{t:'Mermelada de moras',para:'Cocina',ing:['1 kg de moras maduras','600 g de azúcar','Zumo de 1 limón'],pasos:['Lava las moras y cuécelas con el azúcar y el limón 20–30 minutos, removiendo.','Pasa por un colador si no quieres semillas.','Envasa en tarros escaldados, cierra y ponlos boca abajo 10 minutos.'],consejo:'Recoge lejos de carreteras y comprueba que no hay hierba carmín cerca.',conserva:'1 año cerrada; 1 mes abierta en nevera.'}
],
sobre:{hay:'La hoja: no hay intoxicaciones descritas. El riesgo real es confundir las moras con las bayas de hierba carmín.',sintomas:'Hoja: estreñimiento o molestias de estómago. Hierba carmín: vómitos, diarrea fuerte, dolor de barriga, mareo; en niños puede ser grave.',consecuencias:'Hoja, leves. Hierba carmín: deshidratación y, en raras ocasiones, problemas graves.',hacer:['Si un niño ha comido bayas negras de racimo (hierba carmín) o hay vómitos intensos: 112 o 91 562 04 20.','Con la hoja, suspende si hay molestias.','No provoques el vómito sin consejo.'],frenar:'Hierba carmín: tratamiento en el hospital (sueros).'},
fuente:'No hay monografía de la EMA propia para la hoja de zarzamora. Uso tradicional como astringente, parecido a la hoja de frambueso; dosis prudentes.'};

window.REM['maduixera']={
resumen:'Diarrea leve; molestias urinarias leves.',
dosis:{adulto:'Diarrea: 4–5 g de hoja seca (2 cucharadas) en 150–200 ml, 2–3 veces al día. Orina: 5–10 g en 200 ml en decocción, 2–3 veces al día, bebiendo agua abundante.',max:'3 tazas al día.',ninos:'Solo a partir de 12 años.',duracion:'Diarrea: si dura más de 3 días, al médico. Molestias urinarias: si duran más de 2 semanas, consulta.',inter:'Con alergia a las fresas, no. No si te han dicho que bebas poco líquido.'},
recetas:[
{t:'Infusión de hojas de fresa',para:'Diarrea leve',ing:['2 cucharadas (4–5 g) de hojas secas','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos.','Cuela; tómala a sorbos, hasta 3 al día.'],consejo:'Bebe mucha agua o suero oral aparte.',conserva:'Recién hecha.'},
{t:'Té de hojas de fresa fermentadas',para:'Infusión de sobremesa',ing:['Hojas frescas de fresa'],pasos:['Enrolla las hojas entre las manos hasta que se oscurezcan.','Déjalas en un tarro tapado con un paño 1–2 días.','Sécalas al horno muy suave y úsalas como té.'],consejo:'Si aparece moho o mal olor, tíralas.',conserva:'Secas, 6 meses.'},
{t:'Fresitas con hojas de menta',para:'Postre',ing:['Un puñado de fresas silvestres','Unas hojas de menta'],pasos:['Lava las fresas con cuidado.','Pícalas con la menta.','Sírvelas frescas.'],consejo:'Solo de plantas con flor BLANCA (fresa verdadera).',conserva:'Mismo día.'}
],
sobre:{hay:'No se han descrito intoxicaciones. Puede dar alergia en personas sensibles a la fresa.',sintomas:'Picor, ronchas; molestias digestivas.',consecuencias:'Leves, salvo reacción alérgica.',hacer:['Si hay ahogo o hinchazón de cara: 112.','Suspende.','Ante cualquier duda: 91 562 04 20.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre hoja de fresa: uso tradicional para diarrea leve y molestias urinarias leves, a partir de 12 años; consultar si la diarrea dura más de 3 días.'};

/* ===== Pack 20: peu-lleo, tormentilla, sarronets ===== */
window.NEWPL.push(
{id:'peu-lleo',ca:'Peu de lleó',es:'Pie de león, alquimila',sci:'Alchemilla xanthochlora (A. vulgaris)',fam:'Rosáceas',col:'#eef2d8',risk:1,tags:['dig'],parts:'Parte aérea florida',harv:[5,6,7,8],flor:[5,6,7,8],
hab:'Prados húmedos, herbazales y márgenes de arroyos de montaña (Pirineo y Prepirineo).',
keys:['Hojas redondas como un abanico plegado, con 7–11 lóbulos poco profundos y dentados','Por la mañana guarda una gota de rocío en el centro de la hoja','Florecillas diminutas verde amarillento, sin pétalos, en ramilletes','Sin olor; pelos sedosos en hojas y tallos'],
conf:'Los ranúnculos (botón de oro), TÓXICOS en fresco, tienen hojas divididas hasta el centro en segmentos estrechos y flores amarillas brillantes de 5 pétalos. La alquimila tiene hojas redondas apenas lobuladas y flores verdosas diminutas.',
rec:'Parte aérea en flor, en tiempo seco, de prados limpios (no pastados intensivamente). Seca a la sombra.',
prep:'Infusión.',
uses:'Diarrea leve; molestias de la regla en la tradición popular.',
cult:'Sol o media sombra, suelo fresco; muy usada como planta de jardín (Alchemilla mollis).',
cul:'Los alquimistas recogían la gota de rocío de sus hojas para sus experimentos: de ahí su nombre.',
prec:'No hay monografía europea (EMA) propia. Solo adultos. Diarrea: si dura más de 3 días, hay fiebre o sangre, al médico.',
prob:['diarrea','boca'],ci:{emb:'p',lact:'p',nin:'x',ado:'x'},
tr:{porte:['hierba'],flor:['verde'],umb:['no'],hoja:['lobulada'],olor:['no'],cuad:['no'],def:['no'],hab:['humedo']}},
{id:'tormentilla',ca:'Tormentil·la',es:'Tormentila',sci:'Potentilla erecta',fam:'Rosáceas',col:'#f6e8a8',risk:1,tags:['dig'],parts:'Rizoma',harv:[9,10,3],flor:[5,6,7,8],
hab:'Prados y brezales de suelo ácido, claros de bosque de montaña.',
keys:['Flores amarillas de solo 4 pétalos (la mayoría de parecidas tienen 5)','Hojas de 3 folíolos dentados, sin rabillo arriba, con 2 estípulas grandes que parecen 5 folíolos','Tallos finos y tendidos','Rizoma grueso y leñoso que al cortarlo se vuelve ROJO'],
conf:'Los ranúnculos, TÓXICOS, tienen 5 pétalos amarillos muy brillantes y hojas con rabillo largo, partidas en segmentos que a su vez están lobulados y dentados. Otras Potentilla tienen 5 pétalos y no sirven. Cuenta los pétalos: 4.',
rec:'Rizoma en otoño o a principios de primavera; lava, corta en rodajas y seca. Arranca pocas plantas: crece despacio.',
prep:'Decocción del rizoma; enjuagues.',
uses:'Diarrea leve; aftas e inflamación leve de la boca (enjuagues).',
cult:'Suelo ácido y fresco, a pleno sol o media sombra.',
cul:'Su rizoma, muy rico en taninos, se usó para curtir pieles y teñir de rojo.',
prec:'Solo adultos. Puede irritar el estómago (muchos taninos). Diarrea más de 3 días o boca más de 1 semana: al médico.',
prob:['diarrea','boca'],ci:{nin:'x',ado:'x',emb:'p',lact:'p'},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['compuesta'],olor:['no'],cuad:['no'],def:['no'],hab:['bosque','seco']}},
{id:'sarronets',ca:'Sarronets de pastor',es:'Bolsa de pastor',sci:'Capsella bursa-pastoris',fam:'Crucíferas',col:'#f3f1ea',risk:2,tags:['coc'],parts:'Parte aérea',harv:[2,3,4,5,6,7,8,9,10],flor:[1,2,3,4,5,6,7,8,9,10,11,12],
hab:'Campos, huertos, solares, bordes de caminos: casi en cualquier sitio removido, todo el año.',
keys:['Roseta de hojas en el suelo, divididas en dientes como de diente de león','Tallo fino con florecillas BLANCAS de 4 pétalos en cruz','Frutos en forma de corazón o triángulo plano (la «bolsita» del pastor)','Sin látex al romper la hoja'],
conf:'El carraspique (Thlaspi arvense) tiene frutos redondos con ala y huele a ajo. El diente de león tiene roseta parecida pero suelta LÁTEX blanco y flor amarilla. La clave es el fruto en corazón.',
rec:'Planta en flor y con frutos, de lugares limpios (no cunetas, no campos tratados). Úsala seca en poco tiempo: pierde efecto.',
prep:'Infusión.',
uses:'Reducir la regla abundante en mujeres con ciclos regulares, SOLO después de que el médico haya descartado causas serias.',
cult:'Aparece sola en cualquier tierra removida.',
cul:'Su nombre viene del parecido del fruto con los zurrones de los pastores.',
prec:'Solo mujeres adultas, y solo después de que un médico descarte causas serias de la regla abundante. NO en embarazo (estimula el útero) ni lactancia. Con anticoagulantes o problemas de coagulación, consulta.',
prob:[],ci:{emb:'x',lact:'x',nin:'x',ado:'x',antic:'p',tir:'p'},
tr:{porte:['roseta','hierba'],flor:['blanca'],umb:['no'],hoja:['lobulada','dividida'],olor:['no'],cuad:['no'],def:['no'],hab:['ruderal']}}
);
window.PACKS.push({n:20,fecha:'2026-12-11 09:50',titulo:'Astringentes de prado y una hierba de la regla',ids:['peu-lleo','tormentilla','sarronets'],nota:'Pie de león y tormentila para la diarrea leve y la boca; bolsa de pastor para la regla abundante, solo tras revisión médica. Ojo con los ranúnculos, tóxicos, en los mismos prados.'});

window.REM['peu-lleo']={
resumen:'Diarrea leve; tradicionalmente, molestias de la regla.',
dosis:{adulto:'Infusión: 2–4 g de planta seca (1–2 cucharaditas colmadas) en 150 ml, hasta 3 veces al día.',max:'10 g al día.',ninos:'Solo adultos.',duracion:'Diarrea: si dura más de 3 días, al médico. Uso continuado: máximo 2 semanas sin consultar.',inter:'Taninos: separa 2 horas de otros medicamentos y del hierro.'},
recetas:[
{t:'Infusión de pie de león',para:'Diarrea leve',ing:['1 cucharada de planta seca','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala a sorbos, hasta 3 al día.'],consejo:'Bebe además mucha agua o suero oral.',conserva:'Recién hecha.'},
{t:'Enjuague astringente',para:'Encías irritadas',ing:['2 cucharaditas de planta seca','150 ml de agua'],pasos:['Prepara la infusión, deja templar y cuela.','Enjuaga 3 veces al día.','Escupe.'],consejo:'Si las encías sangran a menudo, que te mire el dentista.',conserva:'Recién hecho.'},
{t:'Infusión de la regla',para:'Molestias leves de la regla',ing:['1 cucharadita de pie de león','1 cucharadita de milenrama','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala caliente, hasta 2 al día los días de regla.'],consejo:'Usa milenrama comprada o identificada con su ficha. Dolor fuerte o regla muy abundante: al médico.',conserva:'Recién hecha.'}
],
sobre:{hay:'No se han descrito intoxicaciones. En exceso puede dar estreñimiento o molestias de estómago.',sintomas:'Estreñimiento, náuseas.',consecuencias:'Leves.',hacer:['Suspende.','Si confundiste la planta con un ranúnculo y hay ardor de boca o vómitos: 91 562 04 20.','Si hay mucha afectación: 112.'],frenar:'Suspender.'},
fuente:'No hay monografía de la EMA para la alquimila. La Comisión E alemana y ESCOP la recogen para la diarrea leve; dosis prudentes.'};

window.REM['tormentilla']={
resumen:'Diarrea leve; aftas e inflamación leve de la boca.',
dosis:{adulto:'Decocción: 2 g de rizoma seco troceado (1 cucharadita rasa) en 150 ml, hasta 3 veces al día (máximo 6 g al día). Enjuagues: 1–3 g por cada 100 ml, varias veces al día, sin tragar.',max:'6 g de rizoma al día.',ninos:'Solo adultos.',duracion:'Diarrea: si dura más de 3 días o empeora, al médico. Boca: si dura más de 1 semana, consulta.',inter:'Taninos: separa 2 horas de otros medicamentos y del hierro.'},
recetas:[
{t:'Decocción de tormentila',para:'Diarrea leve',ing:['1 cucharadita rasa (2 g) de rizoma seco troceado','150 ml de agua'],pasos:['Pon el rizoma en agua fría y lleva a ebullición.','Hierve suave 10 minutos.','Cuela y tómala templada, hasta 3 al día.'],consejo:'Tómala después de comer si te molesta el estómago.',conserva:'Recién hecha.'},
{t:'Enjuague para aftas',para:'Aftas e inflamación de la boca',ing:['2 cucharaditas de rizoma','200 ml de agua'],pasos:['Hierve 10 minutos.','Deja templar y cuela.','Enjuaga 3–4 veces al día, sin tragar.'],consejo:'Puedes mojar un bastoncillo y aplicarlo sobre el afta.',conserva:'En nevera, 1 día.'},
{t:'Tintura casera para la boca',para:'Pincelar aftas',ing:['20 g de rizoma seco troceado','100 ml de alcohol de 40–50°'],pasos:['Mete el rizoma y el alcohol en un tarro cerrado.','Deja 2 semanas a oscuras, agitando a diario.','Filtra; diluye 1 cucharadita en medio vaso de agua para enjuagar.'],consejo:'Nunca sin diluir. Lleva alcohol: no para niños.',conserva:'1 año en frasco oscuro.'}
],
sobre:{hay:'No se han descrito intoxicaciones graves. En exceso irrita el estómago.',sintomas:'Náuseas, vómitos, estreñimiento.',consecuencias:'Leves.',hacer:['Suspende.','Si se tomó la tintura sin diluir o hay vómitos: 91 562 04 20.','Si hay mucha afectación: 112.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre rizoma de tormentila: uso tradicional para diarrea leve e inflamación leve de la boca; consultar si la diarrea dura más de 3 días o la boca más de 1 semana.'};

window.REM['sarronets']={
resumen:'Reducir la regla abundante en mujeres con ciclos regulares, solo después de que el médico descarte causas serias.',
dosis:{adulto:'Infusión: 1–3 g de planta seca (1 cucharada rasa) en 150 ml, hasta 3 veces al día, los días de regla.',max:'3 tazas al día.',ninos:'No en menores de 18.',duracion:'Desde 3–5 días antes de la regla y durante el sangrado. Si no mejora en 2–3 ciclos, o empeora, vuelve al médico.',inter:'Con anticoagulantes, problemas de coagulación o medicación para el tiroides, consulta antes.'},
recetas:[
{t:'Infusión de bolsa de pastor',para:'Regla abundante (con revisión médica)',ing:['1 cucharada rasa de planta seca','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala hasta 3 veces al día, solo los días de regla.'],consejo:'Usa planta seca de menos de 1 año: pierde efecto.',conserva:'Recién hecha.'},
{t:'Hojas tiernas en ensalada',para:'Cocina',ing:['Un puñado de rosetas tiernas','Aceite, sal y vinagre'],pasos:['Coge rosetas jóvenes antes de florecer, en lugares limpios.','Lávalas bien.','Alíñalas como cualquier ensalada.'],consejo:'Saben a col suave; en Asia se usan en sopas.',conserva:'Mismo día.'},
{t:'Diario de la regla',para:'Saber si funciona',ing:['Una libreta o una app'],pasos:['Apunta cada día de regla cuántas compresas o tampones usas.','Compara 2–3 ciclos con y sin la infusión.','Lleva el diario al médico.'],consejo:'Si empapas más de una compresa por hora, o hay coágulos grandes o mareo: al médico.',conserva:'—'}
],
sobre:{hay:'No se han descrito intoxicaciones graves. En mucha cantidad puede dar molestias digestivas o palpitaciones.',sintomas:'Náuseas, diarrea, palpitaciones, somnolencia.',consecuencias:'Leves.',hacer:['Suspende.','Si hay palpitaciones fuertes o mareo: 112.','Ante cualquier duda: 91 562 04 20.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre bolsa de pastor: uso tradicional para reducir la regla abundante en mujeres adultas con ciclos regulares, tras descartar causas serias. La EMA indica empezar 3–5 días antes de la regla; aquí, por prudencia, solo los días de regla.'};

/* ===== Pack 21: noguer, roure, galzeran ===== */
window.NEWPL.push(
{id:'noguer',ca:'Noguer',es:'Nogal',sci:'Juglans regia',fam:'Juglandáceas',col:'#e8eed8',risk:1,tags:['piel'],parts:'Hojas (uso externo)',harv:[6,7],flor:[4,5],
hab:'Cultivado en masías, huertos y márgenes de ríos; asilvestrado en barrancos frescos.',
keys:['Árbol grande de corteza gris clara, lisa de joven','Hojas compuestas de 5–9 folíolos grandes, ENTEROS (sin dientes), el de la punta el mayor','Al estrujar la hoja huele fuerte y aromático, y mancha de marrón','Nueces dentro de una cáscara verde carnosa que tiñe las manos'],
conf:'El ailanto (Ailanthus altissima), invasor, tiene hojas mucho más largas con 13–25 folíolos, con un dientecillo glanduloso en la base, y huele mal; su savia irrita la piel. El fresno tiene hojas opuestas y folíolos dentados.',
rec:'Hojas sanas a principios de verano, antes de que se endurezcan. Sécalas a la sombra en capa fina; si ennegrecen del todo, tíralas.',
prep:'Decocción para compresas, lavados y baños de manos y pies.',
uses:'Inflamación leve de la piel; sudor excesivo de manos y pies (uso externo).',
cult:'Sol, suelo profundo. Debajo del nogal crecen pocas plantas: sus raíces y hojas sueltan juglona.',
cul:'Con la cáscara verde de la nuez se hacía tinte marrón y el ratafía catalán lleva nueces verdes.',
prec:'SOLO uso externo, solo adultos y máximo 1 semana. No sobre heridas abiertas ni zonas grandes de piel dañada. Mancha la piel y la ropa.',
prob:['piel'],ci:{nin:'x',ado:'x',emb:'p',lact:'p'},
tr:{porte:['arbol'],flor:['verde'],umb:['no'],hoja:['compuesta'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada','humedo']}},
{id:'roure',ca:'Roure',es:'Roble',sci:'Quercus robur, Q. petraea, Q. pubescens',fam:'Fagáceas',col:'#ece2cc',risk:1,tags:['dig','piel'],parts:'Corteza de ramas jóvenes',harv:[3,4],flor:[4,5],
hab:'Robledales de montaña media y valles húmedos; el roble pubescente, en el interior y el Prepirineo.',
keys:['Árbol de hoja caduca (o que se seca en el árbol en invierno)','Hojas con lóbulos redondeados, sin pinchos','Bellotas con cúpula escamosa','Corteza de las ramas jóvenes lisa y gris plateada; la del tronco viejo, gruesa y agrietada'],
conf:'La encina y el alcornoque también son Quercus y tienen corteza astringente, pero hojas duras, perennes y a menudo con pinchos. No hay confusiones tóxicas. Las bellotas crudas NO se comen (muchos taninos) y son tóxicas para caballos y vacas.',
rec:'Corteza de ramas jóvenes (de 2–3 cm de grosor) de árboles que se podan o talan, en primavera. NUNCA descortezes un árbol vivo: lo matas.',
prep:'Decocción para beber (diarrea) o para enjuagues, compresas y baños de asiento.',
uses:'Diarrea leve; inflamación leve de boca y piel; picor y escozor de hemorroides (baño de asiento).',
cult:'Árbol grande de crecimiento lento; necesita espacio y suelo profundo.',
cul:'Su corteza se usaba para curtir pieles: de ahí la palabra «tanino».',
prec:'Solo adultos; por boca, como máximo 3 días, y por fuera, 1 semana. No en baños de cuerpo entero con heridas grandes, eccema extenso, infecciones, fiebre, problemas de corazón ni tensión alta. Separa 2 horas de otros medicamentos.',
prob:['diarrea','boca','piel'],ci:{nin:'x',ado:'x',emb:'p',lact:'p',cor:'p'},
tr:{porte:['arbol'],flor:['verde'],umb:['no'],hoja:['lobulada'],olor:['no'],cuad:['no'],def:['no'],hab:['bosque']}},
{id:'galzeran',ca:'Galzeran',es:'Rusco, brusco',sci:'Ruscus aculeatus',fam:'Asparagáceas',col:'#e2ecd8',risk:3,tags:['cor'],parts:'Raíz (solo preparados de farmacia)',harv:[],flor:[2,3,4],
hab:'Sotobosque de encinares y robledales mediterráneos, a la sombra.',
keys:['Matita verde oscura de 30–80 cm, rígida','Lo que parecen hojas son tallos aplanados (cladodios), ovalados y acabados en PINCHO','La flor y la baya salen en el MEDIO de esa «hoja»','Bayas rojas grandes en invierno, solo en las plantas hembra'],
conf:'PELIGRO: sus bayas rojas son TÓXICAS, igual que las del acebo (grévol), que es un arbusto o árbol con hojas grandes onduladas y espinosas en el borde, protegido. La zarzaparrilla (Smilax) trepa con zarcillos y tiene bayas rojas en racimos.',
rec:'NO lo arranques: su raíz es lo que se usa, crece muy despacio y su recolección está regulada en varias comunidades. Usa preparados de farmacia.',
prep:'Cápsulas o extractos de farmacia.',
uses:'Piernas cansadas y pesadas por mala circulación leve; picor y escozor de hemorroides (tras descartar el médico otras causas).',
cult:'Sombra, suelo seco o fresco; muy resistente. Se vende cultivado en viveros.',
cul:'Sus ramas rígidas se usaban como escoba de carnicero para limpiar la tabla, y como adorno de Navidad.',
prec:'Solo adultos, y con preparados de farmacia: la raíz casera no tiene dosis fiable. Puede subir algo la tensión: con hipertensión, consulta. NO en embarazo ni lactancia. Las bayas son tóxicas: fuera del alcance de niños.',
prob:[],ci:{emb:'x',lact:'x',nin:'x',ado:'x',cor:'p'},
tr:{porte:['arbusto'],flor:['verde'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['espinas'],hab:['bosque']}}
);
window.PACKS.push({n:21,fecha:'2026-12-11 09:50',titulo:'Árboles y matas del bosque',ids:['noguer','roure','galzeran'],nota:'Hoja de nogal para la piel (solo por fuera), corteza de roble para la diarrea y los lavados, y el rusco, que se toma solo en preparados de farmacia. Ojo: las bayas rojas del rusco, como las del acebo, son tóxicas.'});

window.REM['noguer']={
resumen:'Solo uso externo: inflamación leve de la piel y sudor excesivo de manos y pies.',
dosis:{adulto:'Decocción: 3–6 g de hoja seca (2–3 cucharadas) en 200 ml de agua, para compresas, lavados o baño de manos o pies, 2–3 veces al día.',max:'3 aplicaciones al día; no más de 1 semana.',ninos:'Solo adultos.',duracion:'Máximo 1 semana. Si no mejora, al médico.',inter:'NO se bebe. No sobre heridas abiertas ni zonas grandes de piel dañada.'},
recetas:[
{t:'Baño de pies o manos',para:'Sudor excesivo de pies o manos',ing:['3 cucharadas de hoja seca','1 litro de agua'],pasos:['Hierve las hojas 15 minutos.','Cuela y deja templar.','Mete manos o pies 10–15 minutos; sécalos bien.'],consejo:'Mancha de marrón la piel y las uñas: usa un barreño viejo.',conserva:'Recién hecho.'},
{t:'Compresas de nogal',para:'Piel irritada leve (sin heridas)',ing:['2 cucharadas de hoja seca','200 ml de agua'],pasos:['Hierve 10 minutos, cuela y deja enfriar.','Moja una gasa limpia y escúrrela.','Ponla 10 minutos sobre la zona, 2–3 veces al día.'],consejo:'Prueba antes en un trocito de piel.',conserva:'En nevera, 1 día.'},
{t:'Lavado para eccema leve de manos',para:'Manos agrietadas o irritadas',ing:['2 cucharadas de hoja seca','300 ml de agua'],pasos:['Prepara la decocción y cuela.','Lava las manos con ella templada.','Seca e hidrata con una crema sencilla.'],consejo:'Si hay grietas que sangran, no uses nogal.',conserva:'Recién hecho.'}
],
sobre:{hay:'Por fuera no se han descrito efectos graves. Puede irritar pieles sensibles y deja manchas marrones.',sintomas:'Rojez, picor.',consecuencias:'Leves.',hacer:['Lava con agua y jabón.','Suspende.','Si alguien la bebió en cantidad y tiene molestias: 91 562 04 20.','Si hay dificultad para respirar, hinchazón de cara o mucha afectación: 112.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre hoja de nogal: uso tradicional externo para inflamación leve de la piel y sudor excesivo de manos y pies; solo adultos y como máximo 1 semana.'};

window.REM['roure']={
resumen:'Diarrea leve; inflamación leve de boca y piel; picor de hemorroides (baño de asiento).',
dosis:{adulto:'Por boca: 1 g de corteza troceada (1 cucharadita rasa) en 150 ml, en decocción, hasta 3 veces al día. Por fuera: 20 g por litro de agua, para enjuagues, compresas o baño de asiento.',max:'3 tazas al día.',ninos:'Por boca, solo adultos.',duracion:'Diarrea: máximo 3 días; si dura más, al médico. Por fuera: máximo 1 semana.',inter:'Taninos: separa 2 horas de otros medicamentos y del hierro.'},
recetas:[
{t:'Decocción de corteza de roble',para:'Diarrea leve',ing:['1 cucharadita rasa de corteza troceada','150 ml de agua'],pasos:['Pon la corteza en agua fría y lleva a ebullición.','Hierve suave 10 minutos y cuela.','Tómala a sorbos, hasta 3 al día.'],consejo:'Bebe además mucha agua o suero oral.',conserva:'Recién hecha.'},
{t:'Baño de asiento',para:'Picor y escozor de hemorroides',ing:['2 cucharadas (20 g) de corteza','1 litro de agua'],pasos:['Hierve 15 minutos y cuela.','Añade agua templada a un barreño hasta que esté agradable.','Siéntate 10 minutos, 1–2 veces al día; seca con suavidad.'],consejo:'Si hay sangrado, al médico.',conserva:'Recién hecho.'},
{t:'Enjuague para encías',para:'Encías o boca irritada',ing:['1 cucharada de corteza','300 ml de agua'],pasos:['Hierve 10 minutos.','Deja templar y cuela.','Enjuaga 3 veces al día; escupe.'],consejo:'Un sabor muy amargo y astringente es normal.',conserva:'En nevera, 1 día.'}
],
sobre:{hay:'No se han descrito intoxicaciones graves en personas. En exceso irrita el estómago y estriñe. Las bellotas crudas en cantidad dan molestias digestivas.',sintomas:'Náuseas, vómitos, estreñimiento.',consecuencias:'Leves.',hacer:['Suspende.','Bebe agua.','Ante cualquier duda: 91 562 04 20.','Si hay dificultad para respirar, hinchazón de cara o mucha afectación: 112.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre corteza de roble: uso tradicional para la diarrea leve, la inflamación leve de boca y piel y el picor y escozor anal; dosis prudentes.'};

window.REM['galzeran']={
resumen:'Piernas cansadas y pesadas por mala circulación leve; picor y escozor de hemorroides. Solo preparados de farmacia.',
dosis:{adulto:'Sigue el prospecto del preparado de farmacia (cápsulas o extracto). No prepares la raíz en casa.',max:'La del prospecto.',ninos:'Solo adultos.',duracion:'Si no mejora en 2 semanas o empeora, al médico.',inter:'Con hipertensión o medicación para la tensión, consulta. No en embarazo ni lactancia.'},
recetas:[
{t:'Cómo tomar el preparado',para:'Piernas cansadas',ing:['Cápsulas o extracto de rusco de farmacia'],pasos:['Lee el prospecto y respeta la dosis.','Tómalo con agua, con las comidas.','Si en 2 semanas no notas mejoría, consulta.'],consejo:'Suele venir combinado con vitamina C o hesperidina.',conserva:'Según el envase.'},
{t:'Piernas en alto',para:'Pesadez de piernas',ing:['Un cojín','Agua fresca'],pasos:['Túmbate con las piernas por encima del corazón 15 minutos.','Termina la ducha con agua fresca de los tobillos a las rodillas.','Camina cada día y evita estar mucho de pie quieto.'],consejo:'Esto ayuda tanto o más que cualquier planta.',conserva:'—'},
{t:'Señales para ir al médico',para:'Piernas',ing:['—'],pasos:['Una sola pierna hinchada, roja, caliente o dolorosa: URGENCIAS (puede ser una trombosis).','Úlceras o cambios de color de la piel: al médico.','Sangrado por el ano: al médico.'],consejo:'No te automediques con esas señales.',conserva:'—'}
],
sobre:{hay:'Las BAYAS son tóxicas (saponinas): vómitos y diarrea, sobre todo en niños. El preparado puede dar molestias de estómago y náuseas.',sintomas:'Vómitos, diarrea, dolor de barriga.',consecuencias:'Normalmente leves, pero los niños se deshidratan rápido.',hacer:['Si un niño ha comido bayas: llama al 91 562 04 20 y di cuántas.','Si hay vómitos o diarrea intensos: 112.','No provoques el vómito sin consejo.'],frenar:'Sueros y tratamiento de los síntomas.'},
fuente:'Según la monografía de la EMA (HMPC) sobre raíz de rusco: uso tradicional para pesadez de piernas por circulación leve y picor de hemorroides tras revisión médica; solo adultos.'};

/* ===== Pack 22: berbena, xicoira, carxofa ===== */
window.NEWPL.push(
{id:'berbena',ca:'Berbena',es:'Verbena',sci:'Verbena officinalis',fam:'Verbenáceas',col:'#e8e0f0',risk:2,tags:['dig','rel'],parts:'Parte aérea florida',harv:[6,7,8,9],flor:[6,7,8,9,10],
hab:'Márgenes de caminos, solares, cunetas y bordes de campos de toda Cataluña.',
keys:['Tallo de SECCIÓN CUADRADA, rígido, muy ramificado, de 30–80 cm','Hojas opuestas, las de abajo profundamente divididas y dentadas, las de arriba pequeñas','Espigas largas y delgadas de florecillas lila pálido, muy separadas','Sin olor al estrujarla (a diferencia de la hierba luisa)'],
conf:'No la confundas con la hierba luisa o «verbena de olor» (Aloysia citrodora), un arbusto cultivado de hojas lanceoladas en grupos de 3 que huelen fuerte a limón: es otra planta y otro remedio. No hay confusiones tóxicas habituales.',
rec:'Parte aérea en plena floración, de lugares limpios; seca en ramilletes a la sombra.',
prep:'Infusión; compresas o cataplasma por fuera.',
uses:'Digestiones pesadas y nerviosismo leve (uso popular); por fuera, golpes y moretones.',
cult:'Sol y cualquier suelo; se resiembra sola.',
cul:'Planta de la noche de San Juan en la tradición catalana: no falta en los ramilletes de Sant Joan, junto con el hipérico.',
prec:'No hay monografía europea: uso popular con dosis prudentes. Solo adultos. NO en embarazo (estimula el útero) ni lactancia.',
prob:['digestion','nervios','golpes'],ci:{emb:'x',lact:'x',nin:'x',ado:'x'},
tr:{porte:['hierba'],flor:['lila'],umb:['no'],hoja:['dividida','lobulada'],olor:['no'],cuad:['si'],def:['no'],hab:['ruderal']}},
{id:'xicoira',ca:'Xicoira',es:'Achicoria',sci:'Cichorium intybus',fam:'Compuestas',col:'#dfe6f6',risk:1,tags:['dig','coc'],parts:'Raíz (y hojas tiernas para comer)',harv:[9,10,11,3],flor:[6,7,8,9,10],
hab:'Cunetas, márgenes de caminos, barbechos y prados secos de toda Cataluña.',
keys:['Flores AZUL CELESTE, en cabezuelas de 3–4 cm pegadas al tallo, que se cierran a mediodía','Tallo rígido, muy ramificado en zigzag, casi sin hojas arriba','Roseta de hojas divididas, como de diente de león, con pelos en el nervio','Látex blanco amargo al romper el tallo o la raíz'],
conf:'Sin flor, la roseta se parece al diente de león (también útil): este tiene hojas sin pelos y una sola flor amarilla por tallo. No hay confusiones tóxicas habituales con la flor azul.',
rec:'Raíz de plantas de 1–2 años en otoño o principios de primavera; lava, trocea y seca. Hojas tiernas en invierno, de lugares limpios.',
prep:'Infusión o decocción de raíz; raíz tostada como sucedáneo del café; hojas en ensalada.',
uses:'Digestiones pesadas, hinchazón, gases y falta de apetito pasajera.',
cult:'Sol, cualquier suelo; variedades cultivadas: endivia, escarola roja (radicchio).',
cul:'La raíz tostada se tomaba como «café» en la posguerra.',
prec:'Solo a partir de 12 años. Alergia a las compuestas: no. Con cálculos biliares, consulta. Si no mejora en 2 semanas, al médico.',
prob:['digestion','gases'],ci:{nin:'x',comp:'x',hig:'p',emb:'p',lact:'p'},
tr:{porte:['hierba','roseta'],flor:['lila'],umb:['no'],hoja:['lobulada','dividida'],olor:['no'],cuad:['no'],def:['no'],hab:['ruderal','seco']}},
{id:'carxofa',ca:'Carxofa',es:'Alcachofa',sci:'Cynara cardunculus (C. scolymus)',fam:'Compuestas',col:'#e4ecdc',risk:2,tags:['dig','coc'],parts:'Hojas',harv:[3,4,5,9,10],flor:[6,7,8],
hab:'Cultivada en huertos (Prat de Llobregat, Baix Llobregat); el cardo silvestre en terrenos secos.',
keys:['Planta grande de 1–1,5 m, gris plateada','Hojas enormes, profundamente divididas, blanquecinas y algodonosas por debajo','Alcachofa: cabezuela de brácteas carnosas; si se abre, flores LILA-azuladas','Sabor muy amargo de las hojas'],
conf:'PELIGRO en el campo: el cardo de liga (Atractylis gummifera), MORTAL, forma una roseta pegada al suelo de hojas espinosas con una cabezuela rosada SIN tallo en el centro. Se ha confundido con alcachofas silvestres. Su raíz gruesa suelta al cortarla un látex blanco y pegajoso (de ahí «liga»); florece de finales de verano a otoño, pero la roseta espinosa está todo el año. No recojas «alcachofas» silvestres ni raíces de cardos: usa hojas de alcachofa de huerto.',
rec:'Hojas sanas de plantas de huerto, antes de la floración. Sécalas cortadas en tiras.',
prep:'Infusión de hoja seca; extractos de farmacia.',
uses:'Digestiones pesadas con sensación de llenura, hinchazón y gases.',
cult:'Sol, suelo rico y fresco; se multiplica por hijuelos.',
cul:'La alcachofa del Prat tiene indicación geográfica protegida.',
prec:'Solo a partir de 12 años. NO con obstrucción de vías biliares, cálculos biliares o enfermedad del hígado, ni con alergia a las compuestas. Si los síntomas duran más de 2 semanas, al médico.',
prob:['digestion','gases'],ci:{nin:'x',hig:'x',comp:'x',emb:'p',lact:'p'},
tr:{porte:['hierba'],flor:['lila'],umb:['no'],hoja:['dividida'],olor:['no'],cuad:['no'],def:['espinas','no'],hab:['cultivada']}}
);
window.PACKS.push({n:22,fecha:'2026-12-11 10:10',titulo:'Amargos para la digestión y la verbena de San Juan',ids:['berbena','xicoira','carxofa'],nota:'Achicoria y hoja de alcachofa para las digestiones pesadas, y la verbena de los ramilletes de San Juan. Ojo: el cardo de liga, mortal, se ha confundido con alcachofas silvestres.'});

window.REM['berbena']={
resumen:'Uso popular: digestiones pesadas y nerviosismo leve; por fuera, golpes y moretones.',
dosis:{adulto:'Infusión: 1,5–2 g de planta seca (1 cucharadita colmada) en 150 ml, hasta 3 veces al día.',max:'3 tazas al día.',ninos:'Solo adultos.',duracion:'Máximo 2 semanas seguidas. Si no mejora, consulta.',inter:'No en embarazo ni lactancia.'},
recetas:[
{t:'Infusión de verbena',para:'Digestión pesada o nervios',ing:['1 cucharadita colmada de planta seca','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala después de comer o antes de dormir.'],consejo:'Es amarga: puedes mezclarla con menta o melisa.',conserva:'Recién hecha.'},
{t:'Compresa para golpes',para:'Golpes y moretones (piel sana)',ing:['2 cucharadas de planta seca','250 ml de agua'],pasos:['Hierve 10 minutos y cuela.','Deja templar, moja una gasa y escúrrela.','Aplícala 15 minutos, 2–3 veces al día.'],consejo:'En el primer momento del golpe, mejor frío (hielo envuelto).',conserva:'En nevera, 1 día.'},
{t:'Ramillete de San Juan',para:'Tradición',ing:['Verbena','Hipérico','Hinojo','Romero'],pasos:['Recoge las plantas la víspera de San Juan.','Átalas en un ramillete.','Cuélgalo a secar en la puerta.'],consejo:'Es una tradición, no un remedio.',conserva:'Todo el año.'}
],
sobre:{hay:'No se han descrito intoxicaciones graves. En mucha cantidad puede dar vómitos.',sintomas:'Náuseas, vómitos.',consecuencias:'Leves.',hacer:['Suspende.','Si hay vómitos fuertes o embarazo: 91 562 04 20.','Si hay mucha afectación: 112.'],frenar:'Suspender.'},
fuente:'No hay monografía de la EMA para la verbena (Verbena officinalis); la Comisión E alemana no la avala sola. Uso popular, dosis prudentes. La hierba luisa (Aloysia) sí tiene monografía, pero es otra planta.'};

window.REM['xicoira']={
resumen:'Digestiones pesadas, hinchazón, gases y falta de apetito pasajera.',
dosis:{adulto:'Infusión o decocción: 2–4 g de raíz seca troceada (1 cucharadita colmada) en 250 ml de agua, UNA vez al día, antes de comer.',max:'1 taza al día.',ninos:'Solo a partir de 12 años.',duracion:'Si no mejora en 2 semanas, al médico.',inter:'Con cálculos biliares, consulta. Alergia a las compuestas: no.'},
recetas:[
{t:'Decocción de raíz',para:'Digestión pesada, falta de apetito',ing:['1 cucharadita colmada de raíz seca troceada','250 ml de agua'],pasos:['Pon la raíz en agua fría y lleva a ebullición.','Hierve suave 5 minutos y deja reposar 10.','Cuela; tómala 30 minutos antes de comer, una vez al día.'],consejo:'Es amarga: ese amargor es lo que despierta la digestión.',conserva:'Recién hecha.'},
{t:'«Café» de achicoria',para:'Sustituto del café',ing:['Raíz seca troceada'],pasos:['Tuesta la raíz en una sartén sin aceite hasta que esté marrón oscuro.','Muélela como el café.','Prepárala en cafetera: 1 cucharada por taza.'],consejo:'No tiene cafeína.',conserva:'Tostada y molida, 3 meses en tarro cerrado.'},
{t:'Ensalada de achicoria tierna',para:'Cocina',ing:['Hojas tiernas de roseta','Aceite, sal, ajo y vinagre'],pasos:['Coge rosetas jóvenes en invierno, lejos de cunetas.','Lava bien y trocea.','Aliña con ajo picado.'],consejo:'Si amargan mucho, déjalas 1 hora en agua fría.',conserva:'Mismo día.'}
],
sobre:{hay:'No se han descrito intoxicaciones. Puede dar alergia en personas sensibles a las compuestas.',sintomas:'Picor, ronchas; molestias digestivas.',consecuencias:'Leves.',hacer:['Suspende.','Si hay ahogo o hinchazón de cara: 112.','Ante cualquier duda: 91 562 04 20.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre raíz de achicoria: uso tradicional para molestias digestivas leves y falta de apetito pasajera, a partir de 12 años; consultar si dura más de 2 semanas.'};

window.REM['carxofa']={
resumen:'Digestiones pesadas con sensación de llenura, hinchazón y gases.',
dosis:{adulto:'Infusión: 1,5–2 g de hoja seca (1 cucharadita colmada) en 150 ml, hasta 3 veces al día, antes de comer.',max:'3 tazas al día.',ninos:'Solo a partir de 12 años.',duracion:'Si dura más de 2 semanas, al médico.',inter:'NO con cálculos biliares, obstrucción biliar o enfermedad del hígado. NO con alergia a las compuestas.'},
recetas:[
{t:'Infusión de hoja de alcachofa',para:'Digestión pesada',ing:['1 cucharadita colmada de hoja seca','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala 30 minutos antes de comer.'],consejo:'Es MUY amarga: mézclala con menta o anís verde.',conserva:'Recién hecha.'},
{t:'Infusión digestiva amarga',para:'Hinchazón y gases',ing:['1 cucharadita de hoja de alcachofa','1 cucharadita de menta','1/2 cucharadita de anís verde','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos.','Cuela y tómala después de comer.'],consejo:'Con reflujo, quita la menta.',conserva:'Recién hecha.'},
{t:'Alcachofas al horno',para:'Cocina',ing:['4 alcachofas de huerto','Aceite','Sal'],pasos:['Golpea la alcachofa contra la mesa para abrirla un poco.','Echa aceite y sal entre las hojas.','Hornea a 200 °C unos 45 minutos o ásalas a la brasa.'],consejo:'Se comen las bases carnosas de las brácteas y el corazón.',conserva:'2 días en nevera.'}
],
sobre:{hay:'La hoja: no se han descrito intoxicaciones; puede dar diarrea leve o alergia. El riesgo grave es confundir una alcachofa silvestre con el cardo de liga, mortal.',sintomas:'Hoja: diarrea, gases, picor. Cardo de liga: vómitos, dolor de barriga, sudor, convulsiones; los vómitos empiezan en horas y el fallo del hígado y del riñón puede aparecer en 1–3 días.',consecuencias:'Hoja, leves. Cardo de liga: puede ser MORTAL.',hacer:['Si alguien comió un cardo o raíz silvestre y está mal: 112 YA.','Llama al 91 562 04 20.','Lleva un trozo de la planta al hospital.'],frenar:'Cardo de liga: hospital (no hay antídoto específico).'},
fuente:'Según la monografía de la EMA (HMPC) sobre hoja de alcachofa: uso tradicional para molestias digestivas con llenura, hinchazón y gases, a partir de 12 años; contraindicada en problemas de hígado y vías biliares y en alergia a las compuestas.'};

/* ===== Pack 23: camamilla-romana, sempreviva, donzell ===== */
window.NEWPL.push(
{id:'camamilla-romana',ca:'Camamilla romana',es:'Manzanilla romana',sci:'Chamaemelum nobile',fam:'Compuestas',col:'#f6f4e6',risk:1,tags:['dig'],parts:'Cabezuelas florales',harv:[6,7,8],flor:[6,7,8,9],
hab:'Prados y pastos de suelo ácido, arenoso y algo húmedo; muy cultivada (variedad de flores dobles).',
keys:['Planta baja y rastrera, de 10–30 cm, que forma céspedes','Hojas muy finamente divididas, algo carnosas y pelosas','Cabezuelas de lígulas blancas y botón amarillo; en la cultivada, casi todo blanco (flor doble)','Olor intenso y agradable, a manzana; receptáculo MACIZO con escamitas'],
conf:'La manzanilla hedionda (Anthemis cotula) huele mal y puede irritar la piel. La manzanilla común (Matricaria) tiene el receptáculo HUECO y es erguida. Corta una cabezuela por la mitad: la romana tiene el centro macizo.',
rec:'Cabezuelas recién abiertas, en tiempo seco; sécalas rápido a la sombra.',
prep:'Infusión.',
uses:'Molestias digestivas leves con espasmos, hinchazón y gases.',
cult:'Sol, suelo arenoso y fresco; sirve como césped aromático que se puede pisar.',
cul:'En el Reino Unido se hacían céspedes de manzanilla romana que perfumaban al pisarlos.',
prec:'A partir de 12 años. Alergia a las compuestas: no. No en embarazo (dosis altas). Si dura más de 2 semanas, al médico.',
prob:['digestion','gases'],ci:{nin:'x',comp:'x',emb:'x',lact:'p'},
tr:{porte:['hierba'],flor:['blanca'],umb:['no'],hoja:['dividida'],olor:['si'],cuad:['no'],def:['no'],hab:['humedo','cultivada']}},
{id:'sempreviva',ca:'Sempreviva, perpètua',es:'Siempreviva, perpetua amarilla',sci:'Helichrysum stoechas',fam:'Compuestas',col:'#f2e6a8',risk:2,tags:['resp','dig'],parts:'Cabezuelas florales',harv:[4,5,6],flor:[4,5,6,7],
hab:'Matorrales secos, roquedos, dunas y garrigas de la costa y el interior mediterráneo.',
keys:['Matita leñosa de 20–50 cm, toda blanquecina por pelos','Hojas LINEALES, estrechas, con el borde enrollado, blanco-plateadas','Cabezuelas amarillo dorado en ramillete plano, con brácteas secas brillantes que no se marchitan','Olor fuerte y aromático al frotarla (a algunos les recuerda al curry)'],
conf:'La santolina (Santolina chamaecyparissus, «camamilla de Maó») tiene botones amarillos sin brácteas brillantes y hojas con filas de dientecillos, como un cepillo; es otra planta con otro uso. El Senecio de cunetas (S. inaequidens) es amarillo pero tiene lígulas y es tóxico.',
rec:'Ramilletes de flores recién abiertas en primavera, cortando con tijeras sin arrancar la mata.',
prep:'Infusión.',
uses:'Uso popular para tos y catarros, y digestiones pesadas.',
cult:'Sol pleno, suelo pobre y seco; muy resistente a la sequía.',
cul:'Sus ramilletes no se marchitan: se colgaban en las casas el día de San Juan y duraban todo el año.',
prec:'No hay monografía europea para esta especie (la EMA trata otra, H. arenarium): uso popular con dosis prudentes. Solo adultos. No en embarazo ni lactancia. Alergia a las compuestas: no.',
prob:['tos','resfriado','digestion'],ci:{nin:'x',ado:'x',emb:'x',lact:'x',comp:'x',hig:'p'},
tr:{porte:['arbusto'],flor:['amarilla'],umb:['no'],hoja:['lineal'],olor:['si'],cuad:['no'],def:['no'],hab:['seco']}},
{id:'donzell',ca:'Donzell, absenta',es:'Ajenjo',sci:'Artemisia absinthium',fam:'Compuestas',col:'#dfe4dc',risk:3,tags:['dig'],parts:'Hojas y sumidades',harv:[7,8],flor:[7,8,9],
hab:'Cultivado en huertos de montaña; asilvestrado en márgenes, escombreras y cercados de ganado del Pirineo y Prepirineo.',
keys:['Mata de 40–100 cm, toda GRIS PLATEADA y sedosa','Hojas 2–3 veces divididas en lóbulos redondeados, plateadas por las dos caras','Florecillas amarillentas diminutas, en bolitas colgantes en racimos','Olor muy fuerte y sabor amarguísimo'],
conf:'PELIGRO: la cineraria marítima (Jacobaea maritima, «senecio plateado»), de jardines y acantilados, tiene hojas plateadas parecidas pero gruesas, de lóbulos anchos y algodonosos, con cabezuelas AMARILLAS grandes, y contiene alcaloides que dañan el hígado. La artemisa (A. vulgaris) es verde por arriba y blanca por abajo.',
rec:'Hojas y sumidades al iniciar la floración. Mejor de planta cultivada bien identificada.',
prep:'Infusión muy breve y poco cargada; mejor no usarlo.',
uses:'Falta de apetito y digestiones pesadas (uso tradicional). Hay alternativas más seguras: achicoria, alcachofa.',
cult:'Sol, suelo seco; repele insectos en el huerto, pero frena a las plantas vecinas.',
cul:'Es la planta de la absenta, el licor prohibido en muchos países durante el siglo XX por la tuyona.',
prec:'Contiene TUYONA, tóxica para el sistema nervioso (convulsiones). Solo adultos, máximo 1 g por taza y 2 tazas al día, y no más de 1 semana. NUNCA en embarazo, lactancia, niños, epilepsia ni con enfermedad del hígado o de las vías biliares. Nunca el aceite esencial ni licores caseros.',
prob:[],ci:{emb:'x',lact:'x',nin:'x',ado:'x',epi:'x',hig:'x',comp:'x',med:'p'},
tr:{porte:['arbusto','hierba'],flor:['amarilla','verde'],umb:['no'],hoja:['dividida'],olor:['si'],cuad:['no'],def:['no'],hab:['ruderal','cultivada']}}
);
window.PACKS.push({n:23,fecha:'2026-12-11 10:20',titulo:'Compuestas aromáticas: dos amables y una peligrosa',ids:['camamilla-romana','sempreviva','donzell'],nota:'Manzanilla romana para los gases, siempreviva de las garrigas para tos y digestión, y el ajenjo, con tuyona, que mejor no usar (y si se usa, con dosis muy limitadas).'});

window.REM['camamilla-romana']={
resumen:'Molestias digestivas leves con espasmos, hinchazón y gases.',
dosis:{adulto:'Infusión: 1,5–3 g de cabezuelas secas (1–2 cucharaditas) en 150 ml, hasta 3 veces al día, después de comer.',max:'3 tazas al día.',ninos:'Solo a partir de 12 años.',duracion:'Si dura más de 2 semanas, al médico.',inter:'Alergia a las compuestas: no. No en embarazo.'},
recetas:[
{t:'Infusión de manzanilla romana',para:'Gases e hinchazón',ing:['1–2 cucharaditas de cabezuelas secas','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 5–10 minutos (tapada no pierde aroma).','Cuela y tómala después de comer.'],consejo:'Es más amarga que la manzanilla común: añade una rodaja de limón.',conserva:'Recién hecha.'},
{t:'Infusión digestiva suave',para:'Pesadez tras las comidas',ing:['1 cucharadita de manzanilla romana','1 cucharadita de hinojo','200 ml de agua'],pasos:['Machaca un poco el hinojo.','Vierte el agua recién hervida y tapa 10 minutos.','Cuela y tómala tibia.'],consejo:'Si hay reflujo, mejor solo manzanilla.',conserva:'Recién hecha.'}
],
sobre:{hay:'No se han descrito intoxicaciones. Puede dar alergia en personas sensibles a las compuestas; en dosis altas, vómitos.',sintomas:'Picor, ronchas, náuseas.',consecuencias:'Leves, salvo alergia fuerte.',hacer:['Si hay ahogo o hinchazón de cara: 112.','Suspende.','Ante cualquier duda: 91 562 04 20.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre flor de manzanilla romana: uso tradicional para molestias digestivas leves con espasmos, hinchazón y gases; dosis prudentes.'};

window.REM['sempreviva']={
resumen:'Uso popular: tos, catarros y digestiones pesadas.',
dosis:{adulto:'Infusión: 1–2 g de cabezuelas secas (1 cucharadita) en 150 ml, hasta 3 veces al día.',max:'3 tazas al día.',ninos:'Solo adultos.',duracion:'Máximo 1–2 semanas. Tos de más de 3 semanas, fiebre alta o ahogo: al médico.',inter:'No en embarazo ni lactancia. Alergia a las compuestas: no.'},
recetas:[
{t:'Infusión de siempreviva',para:'Tos y catarro',ing:['1 cucharadita de cabezuelas secas','150 ml de agua','Miel (opcional)'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala caliente, con miel si quieres (nunca miel a menores de 1 año).'],consejo:'Huele a curry: es normal.',conserva:'Recién hecha.'},
{t:'Infusión de sobremesa',para:'Digestión pesada',ing:['1/2 cucharadita de siempreviva','1 cucharadita de menta','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos.','Cuela y tómala después de comer.'],consejo:'Con reflujo, quita la menta.',conserva:'Recién hecha.'},
{t:'Ramillete seco',para:'Decoración y aroma',ing:['Ramilletes floridos'],pasos:['Corta los ramilletes recién abiertos.','Átalos y cuélgalos boca abajo a la sombra.','Duran todo el año sin marchitarse.'],consejo:'No arranques la mata: corta solo las flores.',conserva:'1 año.'}
],
sobre:{hay:'No se han descrito intoxicaciones graves. En personas sensibles, alergia; en exceso, molestias digestivas.',sintomas:'Picor, ronchas, náuseas.',consecuencias:'Leves.',hacer:['Suspende.','Si hay ahogo o hinchazón de cara: 112.','Ante cualquier duda: 91 562 04 20.'],frenar:'Suspender.'},
fuente:'No hay monografía de la EMA para Helichrysum stoechas (la EMA trata Helichrysum arenarium para digestiones con llenura e hinchazón). Uso popular mediterráneo; dosis prudentes.'};

window.REM['donzell']={
resumen:'Tradicionalmente para la falta de apetito y las digestiones pesadas. Mejor no usarlo: tiene tuyona y hay alternativas más seguras.',
dosis:{adulto:'Mejor no tomarlo. Si aun así se toma: solo adultos sanos, 1 g (1/2 cucharadita rasa) en 150 ml, reposo de 10 minutos, después de comer.',max:'2 tazas al día como mucho.',ninos:'NUNCA en menores de 18.',duracion:'Máximo 1 semana.',inter:'NUNCA en embarazo, lactancia, epilepsia, enfermedad del hígado o de las vías biliares, ni con alergia a las compuestas. Nunca con alcohol ni medicamentos que bajan el umbral de convulsiones.'},
recetas:[
{t:'Sustituto seguro: achicoria y alcachofa',para:'Falta de apetito y digestión pesada',ing:['1 cucharadita de raíz de achicoria','1/2 cucharadita de hoja de alcachofa','200 ml de agua'],pasos:['Hierve la achicoria 5 minutos.','Apaga, añade la alcachofa y tapa 10 minutos.','Cuela y tómala 30 minutos antes de comer.'],consejo:'Es la alternativa amarga que recomendamos en lugar del ajenjo (mayores de 12 años).',conserva:'Recién hecha.'},
{t:'Si se usa: infusión mínima',para:'Adultos sanos, uso ocasional',ing:['1 g (media cucharadita rasa) de ajenjo seco','150 ml de agua'],pasos:['Pesa o mide con cuidado: no a ojo.','Vierte el agua recién hervida y deja 10 minutos.','Cuela y tómala 30 minutos antes de comer (falta de apetito) o después (digestión pesada); máximo 2 al día y 1 semana.'],consejo:'Si notas mareo, temblor o dolor de cabeza, suspende.',conserva:'Recién hecha.'},
{t:'Repelente de polillas',para:'Armarios',ing:['Ramitas secas de ajenjo','Bolsitas de tela'],pasos:['Llena bolsitas con ramitas secas.','Ciérralas bien.','Ponlas en armarios lejos del alcance de niños.'],consejo:'Uso no comestible.',conserva:'Renueva cada 6 meses.'}
],
sobre:{hay:'Sí: la tuyona es tóxica para el sistema nervioso. Las intoxicaciones vienen de licores y aceites esenciales caseros o de dosis altas.',sintomas:'Inquietud, temblores, vómitos, mareo, convulsiones; también daño de riñón.',consecuencias:'Convulsiones y fallo de riñón en casos graves.',hacer:['Si hay convulsiones o mucha afectación: 112 YA.','Llama al 91 562 04 20.','No provoques el vómito.'],frenar:'Tratamiento en el hospital (control de convulsiones).'},
fuente:'Según la monografía de la EMA (HMPC, rev. 1) sobre ajenjo: 1–1,5 g por taza, 2–3 g al día, tuyona por debajo de 6 mg al día; solo adultos; contraindicado con obstrucción biliar, colangitis, enfermedad del hígado y alergia a las compuestas. Aquí se aplica más prudencia.'};

/* ===== Pack 24: all, nabiu, lli ===== */
window.NEWPL.push(
{id:'all',ca:'All',es:'Ajo',sci:'Allium sativum',fam:'Amarilidáceas',col:'#f4f0ea',risk:1,tags:['resp','cor','coc'],parts:'Bulbo (dientes)',harv:[6,7],flor:[6,7],
hab:'Cultivado en huertos de toda Cataluña. En los bosques húmedos crece el ajo de oso (all de bosc, Allium ursinum).',
keys:['Bulbo formado por varios dientes envueltos en túnicas blancas o rosadas','Hojas planas, estrechas y largas, como cintas','Tallo floral con una umbela envuelta en una espata en forma de pico, a menudo con bulbillos','Olor a ajo inconfundible al cortarlo'],
conf:'PELIGRO con el ajo de oso silvestre: sus hojas se confunden con las del lirio de los valles (Convallaria), el cólquico y el vedegambre (Veratrum), MORTALES. Ninguno huele a ajo. Comprueba en CADA hoja: (1) sale sola del suelo, con un rabillo largo y fino; (2) es blanda y fina, mate por debajo; (3) al estrujarla huele a ajo. El lirio sale de dos en dos, una hoja envolviendo a la otra en la base; el cólquico, en mata de 3–4 hojas gruesas y brillantes sin rabillo, a menudo con un fruto en el centro; el vedegambre, hojas plegadas en acordeón a lo largo de un tallo. Después de tocar ajo las manos huelen y engañan: lávatelas y estruja cada hoja por separado. Si una sola falla, tira el manojo entero.',
rec:'Ajo de huerto: arranca los bulbos cuando las hojas amarillean y sécalos colgados. Ajo de oso: solo si eres experto, hoja a hoja.',
prep:'Crudo machacado o en aceite; también cápsulas de farmacia.',
uses:'Ayuda en los síntomas del resfriado; como complemento de una vida sana para la circulación (uso tradicional).',
cult:'Planta los dientes en otoño, a pleno sol, en suelo suelto.',
cul:'El allioli catalán (ajo y aceite, sin huevo) es su uso más querido.',
prec:'En cantidades de comida, seguro. En dosis medicinales: cuidado con anticoagulantes, antes de una operación (deja de tomarlo 1 semana antes) y con algunos antivirales. Crudo en exceso irrita el estómago; sobre la piel puede quemar.',
prob:['resfriado'],ci:{antic:'p',med:'p',emb:'p',lact:'p',nin:'p',ado:'p',refl:'p'},
tr:{porte:['hierba'],flor:['blanca','rosa'],umb:['si'],hoja:['lineal'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada']}},
{id:'nabiu',ca:'Nabiu',es:'Arándano',sci:'Vaccinium myrtillus',fam:'Ericáceas',col:'#dde0f0',risk:1,tags:['dig','coc'],parts:'Fruto seco',harv:[7,8,9],flor:[4,5,6],
hab:'Sotobosque de pinares y abetales y landas de suelo ácido del Pirineo y Prepirineo.',
keys:['Matita de 20–50 cm de tallos verdes y ANGULOSOS','Hojas pequeñas, ovaladas, finamente dentadas, caducas','Flores en campanita globosa verde rosada, solitarias y colgantes','Bayas azul negruzco con pruina y una coronita en la punta; pulpa MORADA que tiñe'],
conf:'PELIGRO: la belladona (Atropa belladonna), MORTAL, crece en claros de bosque de montaña: es una hierba alta (50–150 cm), de hojas grandes, con bayas negras brillantes como cerezas sobre un cáliz verde en ESTRELLA de 5 puntas. El arándano es una matita baja con bayas pequeñas con coronita.',
rec:'Bayas maduras en verano; para remedio se usan SECAS. Recoge a mano o con peine, sin arrancar las matas.',
prep:'Decocción de bayas secas; enjuagues.',
uses:'Diarrea leve (bayas SECAS); inflamación leve de la boca (enjuagues).',
cult:'Suelo muy ácido, fresco, a media sombra; difícil fuera de su hábitat.',
cul:'Se recogían en el Pirineo con peines de madera y se vendían en los mercados de verano.',
prec:'Para la diarrea, solo bayas SECAS: las frescas en cantidad pueden ser laxantes. Diarrea más de 3 días o boca más de 1 semana: al médico.',
prob:['diarrea','boca'],ci:{nin:'x',emb:'p',lact:'p',antic:'p'},
tr:{porte:['arbusto'],flor:['rosa','verde'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['bosque']}},
{id:'lli',ca:'Lli',es:'Lino, linaza',sci:'Linum usitatissimum',fam:'Lináceas',col:'#dfe8f6',risk:1,tags:['dig'],parts:'Semillas',harv:[7,8],flor:[5,6,7],
hab:'Cultivado; a veces asilvestrado en márgenes. Hay linos silvestres parecidos en prados secos.',
keys:['Hierba de 30–80 cm de tallo fino y erguido','Hojas estrechas, lineales, alternas, de 3 nervios','Flores AZUL celeste de 5 pétalos que caen el mismo día','Cápsula redonda con 10 semillas marrones, planas y brillantes'],
conf:'Los linos silvestres (Linum bienne, L. narbonense) son muy parecidos pero no se cultivan para semilla; no hay confusiones tóxicas. Compra semillas de lino alimentario.',
rec:'Compra la linaza: es más segura y limpia que recogerla.',
prep:'Semillas enteras o troceadas con MUCHA agua; mucílago en macerado frío.',
uses:'Estreñimiento habitual; molestias leves de estómago e intestino (mucílago).',
cult:'Sol, suelo suelto; se siembra en primavera.',
cul:'Con su fibra se tejía la ropa de lino; con el aceite se hacían pinturas y masillas.',
prec:'A partir de 12 años. SIEMPRE con mucha agua (al menos 150 ml por cucharada): sin agua puede atascar. NO con obstrucción intestinal, estrechamiento del esófago o dificultad para tragar. Separa 1 hora de otros medicamentos. Con diabetes, puede cambiar las necesidades de insulina.',
prob:['estrenimiento','digestion'],ci:{nin:'x',med:'p',diab:'p'},
tr:{porte:['hierba'],flor:['lila'],umb:['no'],hoja:['lineal'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada','seco']}}
);
window.PACKS.push({n:24,fecha:'2026-12-11 10:40',titulo:'De la cocina y del bosque: ajo, arándano y lino',ids:['all','nabiu','lli'],nota:'Ajo para los resfriados, arándanos secos para la diarrea y linaza para el estreñimiento. Dos peligros mortales: el lirio de los valles y el cólquico frente al ajo de oso, y la belladona frente al arándano.'});

window.REM['all']={
resumen:'Ayuda en los síntomas del resfriado; complemento de una vida sana para la circulación.',
dosis:{adulto:'Crudo: 1–2 dientes al día con las comidas. En cápsulas de polvo de ajo: según el prospecto.',max:'2 dientes crudos al día como remedio.',ninos:'En cantidad de comida, sí; como remedio, solo adultos.',duracion:'Resfriado: unos días; si hay fiebre alta o dura más de 1 semana, al médico.',inter:'Con anticoagulantes o antiagregantes, consulta. Déjalo 1 semana antes de una operación. Interacciona con algunos antivirales (VIH).'},
recetas:[
{t:'Caldo de ajo para el resfriado',para:'Resfriado',ing:['4 dientes de ajo','1 litro de caldo de verduras','1 cucharadita de tomillo','Aceite y sal'],pasos:['Dora los ajos laminados en un poco de aceite.','Añade el caldo y el tomillo; hierve 10 minutos.','Tómalo caliente, a sorbos.'],consejo:'Caliente reconforta; el ajo crudo conserva más sus compuestos.',conserva:'2 días en nevera.'},
{t:'Pan con ajo y aceite',para:'Cocina diaria',ing:['1 diente de ajo crudo','Pan tostado','Aceite de oliva','Sal'],pasos:['Frota el ajo crudo sobre el pan tostado.','Añade aceite y sal.','Tómalo con las comidas.'],consejo:'Con el estómago delicado, mejor cocido.',conserva:'Al momento.'},
{t:'Allioli',para:'Cocina',ing:['3 dientes de ajo','200 ml de aceite de oliva','Sal'],pasos:['Machaca el ajo con la sal en el mortero hasta hacer pasta.','Añade el aceite gota a gota, girando siempre en el mismo sentido.','Sigue hasta que emulsione.'],consejo:'Si se corta, empieza con otro ajo y añade el cortado poco a poco.',conserva:'1–2 días en nevera.'}
],
sobre:{hay:'El ajo de huerto no da intoxicaciones graves. En exceso irrita el estómago y puede hacer sangrar más. El peligro real es confundir el ajo de oso con el lirio de los valles o el cólquico.',sintomas:'Ajo: ardor, gases, mal aliento. Cólquico o lirio: vómitos, diarrea con sangre, alteraciones del ritmo del corazón, horas después.',consecuencias:'Ajo, leves. Cólquico o lirio: pueden ser MORTALES.',hacer:['Si has comido «ajo de oso» y tienes vómitos o diarrea fuerte: 112 YA.','Llama al 91 562 04 20 y di qué comiste.','Lleva hojas al hospital.'],frenar:'Hospital.'},
fuente:'Según la monografía de la EMA (HMPC) sobre bulbo de ajo: uso tradicional en adultos para aliviar síntomas del resfriado y como complemento en la prevención de la aterosclerosis (en polvo o extractos). La cantidad en dientes crudos es orientativa, no de la EMA.'};

window.REM['nabiu']={
resumen:'Diarrea leve (bayas SECAS); inflamación leve de la boca (enjuagues).',
dosis:{adulto:'Decocción: 1 cucharada (5–10 g) de bayas SECAS en 150 ml de agua fría, hervir 10 minutos; hasta 3–4 veces al día. Enjuagues: la misma decocción.',max:'4 tazas al día.',ninos:'Como remedio, a partir de 12 años; para niños con diarrea, consulta al pediatra.',duracion:'Diarrea: si dura más de 3 días, al médico. Boca: si dura más de 1 semana, consulta.',inter:'Para la diarrea, solo secas: las frescas en cantidad pueden ser laxantes.'},
recetas:[
{t:'Decocción de arándanos secos',para:'Diarrea leve',ing:['1 cucharada de arándanos secos','150 ml de agua'],pasos:['Pon los arándanos en agua fría.','Hierve 10 minutos.','Cuela y bébela templada; puedes comer los arándanos.'],consejo:'Bebe además mucha agua o suero oral.',conserva:'Recién hecha.'},
{t:'Enjuague de arándano',para:'Aftas o encías irritadas',ing:['2 cucharadas de arándanos secos','200 ml de agua'],pasos:['Hierve 10 minutos.','Deja templar y cuela.','Enjuaga 3–4 veces al día; escupe.'],consejo:'Tiñe la lengua de morado: es normal.',conserva:'En nevera, 1 día.'},
{t:'Arándanos secos caseros',para:'Conservar para el invierno',ing:['Arándanos maduros'],pasos:['Extiéndelos en una bandeja sin amontonar.','Sécalos al horno a 50 °C con la puerta entreabierta 8–10 horas, o en deshidratador.','Guárdalos cuando estén duros y arrugados.'],consejo:'Si ves moho, tira el lote.',conserva:'1 año en tarro cerrado.'}
],
sobre:{hay:'No se han descrito intoxicaciones con el arándano. El peligro es confundirlo con la belladona.',sintomas:'Belladona: pupilas muy dilatadas, boca seca, piel roja y caliente, corazón acelerado, delirio.',consecuencias:'Belladona: puede ser MORTAL, sobre todo en niños (2–3 bayas).',hacer:['Si alguien comió bayas negras brillantes de una planta alta: 112 YA.','Llama al 91 562 04 20.','Lleva la planta o las bayas al hospital.'],frenar:'Belladona: hospital (hay antídoto).'},
fuente:'Según la monografía de la EMA (HMPC) sobre fruto seco de arándano: uso tradicional para diarrea leve e inflamación leve de la boca; consultar si la diarrea dura más de 3 días o la boca más de 1 semana.'};

window.REM['lli']={
resumen:'Estreñimiento habitual; molestias leves de estómago e intestino.',
dosis:{adulto:'Estreñimiento: 1 cucharada (unos 10 g) de semillas enteras o troceadas con al menos 150 ml de agua, 2–3 veces al día. Molestias de estómago: mucílago (macerado frío) 2–3 veces al día.',max:'3 cucharadas al día.',ninos:'Solo a partir de 12 años.',duracion:'Estreñimiento: si en 3 días no mejora, al médico. Molestias: si duran más de 1 semana, consulta.',inter:'Separa 1 hora de otros medicamentos. NO con obstrucción intestinal o dificultad para tragar.'},
recetas:[
{t:'Linaza para el estreñimiento',para:'Estreñimiento habitual',ing:['1 cucharada de linaza entera o troceada','1 vaso grande de agua (al menos 150 ml)'],pasos:['Toma la cucharada de linaza.','Bébete el vaso de agua entero a continuación.','Repite 2–3 veces al día y bebe más agua durante el día.'],consejo:'El efecto tarda 1–3 días. Sin agua suficiente puede empeorar.',conserva:'Molida, guárdala en nevera y úsala en 1 semana (se enrancia).'},
{t:'Mucílago de lino',para:'Estómago irritado',ing:['1 cucharada de semillas enteras','200 ml de agua fría'],pasos:['Deja las semillas en el agua 30 minutos, removiendo a ratos.','Cuela: queda un líquido espeso.','Bébelo antes de las comidas.'],consejo:'Puedes templarlo, pero no lo hiervas.',conserva:'En nevera, 1 día.'},
{t:'Yogur con linaza',para:'Hábito diario',ing:['1 yogur','1 cucharada de linaza molida','Fruta'],pasos:['Mezcla la linaza con el yogur.','Añade fruta troceada.','Acompaña con un vaso de agua.'],consejo:'Muélela justo antes: así se absorbe mejor.',conserva:'Al momento.'}
],
sobre:{hay:'En dosis normales no es tóxica. El peligro es tomarla sin agua o con el intestino obstruido: puede formar un tapón.',sintomas:'Hinchazón, dolor de barriga, ausencia total de deposiciones y gases, vómitos.',consecuencias:'Obstrucción intestinal en casos raros.',hacer:['Si hay dolor fuerte, vómitos y no salen gases: 112 o urgencias.','Suspende.','Ante cualquier duda: 91 562 04 20.'],frenar:'Hospital.'},
fuente:'Según la monografía de la EMA (HMPC) sobre linaza: uso bien establecido para el estreñimiento habitual y tradicional para molestias digestivas leves; a partir de 12 años; consultar si el estreñimiento sigue tras 3 días.'};

/* ===== Pack 25: vinya, castanyer-india, panis ===== */
window.NEWPL.push(
{id:'vinya',ca:'Vinya (fulla vermella)',es:'Vid, hoja roja',sci:'Vitis vinifera',fam:'Vitáceas',col:'#ecd0d4',risk:1,tags:['cor'],parts:'Hojas (de variedades de uva tinta, rojas en otoño)',harv:[9,10],flor:[5,6],
hab:'Viñedos de todas las comarcas vinícolas (Penedès, Priorat, Empordà…); parras en masías.',
keys:['Planta trepadora leñosa con ZARCILLOS opuestos a las hojas','Hojas grandes, redondeadas, con 3–5 lóbulos y dientes, que en las variedades tintas se ponen ROJAS en otoño','Racimos de florecillas verdosas muy olorosas','Uvas en racimos colgantes; corteza que se suelta en tiras'],
conf:'La parra virgen (Parthenocissus), muy plantada en fachadas, también enrojece en otoño, pero tiene hojas de 3 lóbulos muy marcados o de 5 folíolos, zarcillos con VENTOSAS y bayas negroazuladas pequeñas TÓXICAS. La nueza (carbassina, Bryonia dioica), TÓXICA, trepa por setos y riberas con zarcillos simples en espiral que salen AL LADO del rabillo de la hoja (en la vid salen ENFRENTE de la hoja y se ramifican); sus hojas son ásperas, de 5 lóbulos, y da bayas rojas. Coge hojas solo de viñas de viñedo o de parras conocidas.',
rec:'Hojas rojas sanas al empezar el otoño, de viñas no tratadas recientemente (pregunta al viticultor: los tratamientos dejan residuos). Sécalas a la sombra.',
prep:'Infusión; mejor extractos de farmacia (son los estudiados).',
uses:'Piernas pesadas, hinchadas o cansadas por mala circulación venosa; picor de hemorroides; fragilidad de capilares de la piel.',
cult:'Sol pleno y suelo pobre y seco; se poda en invierno.',
cul:'Las hojas tiernas de parra se rellenan de arroz en la cocina del Mediterráneo oriental.',
prec:'Solo adultos. Puede dar alergia en la piel, náuseas o molestias de estómago. Una pierna hinchada, roja, caliente o dolorosa es URGENCIA (posible trombosis). Hemorroides: tras descartar el médico otras causas.',
prob:[],ci:{nin:'x',ado:'x',emb:'p',lact:'p',cor:'p',ren:'p'},
tr:{porte:['arbusto','arbol'],flor:['verde'],umb:['no'],hoja:['lobulada'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']}},
{id:'castanyer-india',ca:'Castanyer d\'Índia',es:'Castaño de Indias',sci:'Aesculus hippocastanum',fam:'Sapindáceas',col:'#f4ecdc',risk:3,tags:['cor'],parts:'Semilla (SOLO extractos de farmacia)',harv:[],flor:[4,5],
hab:'Plantado en parques, paseos y plazas de toda Cataluña; no es autóctono.',
keys:['Árbol grande de copa redonda','Hojas grandes COMPUESTAS en mano, de 5–7 folíolos dentados','Flores blancas con manchas amarillas o rojas en grandes racimos erguidos «en candelabro»','Fruto: cápsula gruesa con POCAS púas cortas; dentro, 1–2 semillas redondas y brillantes con una gran mancha pálida'],
conf:'PELIGRO: sus semillas crudas son TÓXICAS y se confunden con castañas comestibles (Castanea sativa). La castaña comestible tiene hojas SIMPLES alargadas y dentadas, erizos con MUCHÍSIMAS púas finas y castañas puntiagudas con un penacho. Nunca comas castañas de Indias.',
rec:'NO se prepara en casa. La dosis útil depende de extractos estandarizados de farmacia.',
prep:'Extractos de farmacia por boca; geles o cremas por fuera.',
uses:'Piernas pesadas, hinchadas y varices leves (insuficiencia venosa); por fuera, moretones e hinchazón de golpes.',
cult:'Árbol de parque; necesita espacio y riego.',
cul:'Los niños las coleccionan en otoño: enséñales que NO se comen.',
prec:'Solo adultos. NUNCA semillas crudas ni preparados caseros. Con anticoagulantes o problemas de riñón, consulta. Una pierna hinchada, roja, caliente o dolorosa es URGENCIA.',
prob:['golpes'],ci:{nin:'x',ado:'x',emb:'p',lact:'p',antic:'p',ren:'p'},
tr:{porte:['arbol'],flor:['blanca'],umb:['no'],hoja:['compuesta'],olor:['no'],cuad:['no'],def:['espinas','no'],hab:['cultivada']}},
{id:'panis',ca:'Panís, blat de moro (barbes)',es:'Barbas de maíz',sci:'Zea mays',fam:'Gramíneas',col:'#f2ecc8',risk:1,tags:['diu'],parts:'Estigmas («barbas» de la mazorca)',harv:[7,8,9],flor:[7,8],
hab:'Cultivado en huertos y campos de regadío.',
keys:['Gramínea alta, de 1–3 m, de tallo grueso y macizo','Hojas largas como cintas, con nervio central marcado','Arriba, panícula de flores masculinas; en las axilas, mazorcas envueltas en hojas','De la punta de cada mazorca salen las «barbas»: hilos sedosos verde dorados'],
conf:'Las barbas solo salen de la mazorca: no hay confusión posible con ellas. En los campos crece el sorgo de Alepo (Sorghum halepense), mala hierba parecida de joven, sin mazorcas: no lo uses.',
rec:'Barbas de mazorcas frescas, recién cuajadas y antes de que se pongan marrones, de maíz NO tratado (mejor ecológico). Sécalas extendidas a la sombra.',
prep:'Infusión o decocción breve.',
uses:'Aumentar la orina en molestias urinarias leves (uso tradicional).',
cult:'Sol, riego y suelo rico; se siembra en primavera.',
cul:'Las barbas se guardaban secas en las masías para las «aguas» del riñón.',
prec:'Solo adultos. NO con hinchazones por problemas de corazón o riñón. Si hay fiebre, sangre en la orina, dolor al orinar que no mejora o dolor de riñón, al médico. Bebe agua abundante. No en embarazo ni lactancia (no hay datos de seguridad).',
prob:['liquidos'],ci:{nin:'x',ado:'x',ren:'x',cor:'x',emb:'x',lact:'x',diur:'p'},
tr:{porte:['hierba'],flor:['verde','ninguna'],umb:['no'],hoja:['lineal'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']}}
);
window.PACKS.push({n:25,fecha:'2026-12-11 11:00',titulo:'Para piernas cansadas y para orinar',ids:['vinya','castanyer-india','panis'],nota:'Hoja roja de vid y castaño de Indias para la circulación de las piernas (el castaño, solo de farmacia: sus semillas crudas son tóxicas), y barbas de maíz para orinar.'});

window.REM['vinya']={
resumen:'Piernas pesadas, hinchadas o cansadas por mala circulación venosa; picor de hemorroides; capilares frágiles.',
dosis:{adulto:'Infusión: 2–3 g de hoja seca (1 cucharada) en 150 ml, hasta 3 veces al día. Extractos de farmacia: según el prospecto (son los estudiados).',max:'3 tazas al día.',ninos:'Solo adultos.',duracion:'Infusión: máximo 4 semanas; si en 2 semanas no notas mejoría (en hemorroides o capilares, en 1 semana), al médico. Extractos de farmacia para la insuficiencia venosa: unas 12 semanas, según el prospecto.',inter:'Puede dar alergia en la piel o molestias de estómago. Si tienes problemas de corazón o de riñón, consulta antes: la hinchazón puede tener otra causa.'},
recetas:[
{t:'Infusión de hoja roja de vid',para:'Piernas cansadas',ing:['1 cucharada de hoja roja seca','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala hasta 3 veces al día.'],consejo:'Acompáñala de caminar y elevar las piernas.',conserva:'Recién hecha.'},
{t:'Compresas frías para piernas',para:'Pesadez en verano',ing:['2 cucharadas de hoja seca','500 ml de agua'],pasos:['Hierve 10 minutos y cuela.','Enfría en la nevera.','Moja paños y envuelve las piernas 15 minutos, con los pies en alto.'],consejo:'El frío y la elevación hacen buena parte del efecto.',conserva:'En nevera, 1 día.'},
{t:'Señales de alarma',para:'Piernas',ing:['—'],pasos:['Una sola pierna hinchada, roja, caliente o dolorosa: URGENCIAS.','Úlceras o cambios de color de la piel: al médico.','Sangrado por el ano: al médico.'],consejo:'No te automediques con esas señales.',conserva:'—'}
],
sobre:{hay:'No se han descrito intoxicaciones. Puede dar alergia, náuseas o molestias de estómago. El riesgo real son las bayas de la parra virgen.',sintomas:'Hoja de vid: picor, náuseas. Bayas de parra virgen: vómitos, dolor de barriga, diarrea.',consecuencias:'Leves; en niños, las bayas pueden deshidratar.',hacer:['Suspende.','Si un niño comió bayas de parra virgen: 91 562 04 20.','Si hay mucha afectación: 112.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre hoja de vid: extractos para la insuficiencia venosa crónica (uso bien establecido, 12 semanas) y uso tradicional de la hoja para piernas pesadas, picor de hemorroides y fragilidad capilar (4 semanas); solo adultos. La dosis de infusión de la app es más baja que la de la EMA (5–10 g en 250 ml, 2 veces al día), por prudencia.'};

window.REM['castanyer-india']={
resumen:'Piernas pesadas, hinchadas y varices leves; por fuera, moretones. SOLO preparados de farmacia.',
dosis:{adulto:'Por boca: extracto estandarizado de farmacia según el prospecto (habitualmente unos 50 mg de escina 2 veces al día). Por fuera: gel o crema según el prospecto.',max:'La del prospecto.',ninos:'Solo adultos, tanto por boca como el gel.',duracion:'Insuficiencia venosa: al menos 4 semanas para notar efecto. Pesadez leve: si no mejora en 2 semanas, consulta. Golpes: si duran más de 5 días, consulta.',inter:'NUNCA semillas crudas ni preparados caseros. Con anticoagulantes o problemas de riñón, consulta.'},
recetas:[
{t:'Cómo tomar el extracto',para:'Piernas pesadas',ing:['Comprimidos o cápsulas de castaño de Indias de farmacia'],pasos:['Respeta la dosis del prospecto.','Tómalo con comida para evitar molestias de estómago.','Valora el efecto tras 4 semanas.'],consejo:'Úsalo junto con medias de compresión si te las han indicado.',conserva:'Según el envase.'},
{t:'Gel para golpes',para:'Moretones e hinchazón de golpes',ing:['Gel de castaño de Indias de farmacia'],pasos:['Aplícalo sobre piel SANA (sin heridas).','Masajea suavemente hacia arriba.','Repite 2–3 veces al día.'],consejo:'Si aparece rojez o picor, deja de usarlo.',conserva:'Según el envase.'},
{t:'Enseñar a los niños',para:'Prevenir intoxicaciones',ing:['Una castaña de Indias y una castaña comestible'],pasos:['Muéstrales las dos: la de Indias es redonda, sin punta y con una gran mancha clara.','La comestible es puntiaguda, con penacho, y su erizo tiene muchísimas púas finas.','Explícales que la de Indias NO se come nunca.'],consejo:'Una buena actividad de otoño en el parque.',conserva:'—'}
],
sobre:{hay:'Sí: las semillas crudas (y los preparados caseros) son tóxicas por sus saponinas, sobre todo en niños. Los extractos de farmacia pueden dar molestias de estómago, picor o mareo.',sintomas:'Vómitos, diarrea, dolor de barriga, pupilas dilatadas, somnolencia o agitación, debilidad.',consecuencias:'Normalmente moderadas; en niños, más graves.',hacer:['Si alguien comió castañas de Indias: 91 562 04 20 y di cuántas.','Si hay vómitos fuertes, somnolencia o mucha afectación: 112.','No provoques el vómito sin consejo.'],frenar:'Hospital: sueros y tratamiento de los síntomas.'},
fuente:'Según la monografía de la EMA (HMPC) sobre semilla de castaño de Indias: extractos para la insuficiencia venosa crónica (uso bien establecido) y uso tradicional para pesadez de piernas y moretones; por boca, solo adultos.'};

window.REM['panis']={
resumen:'Aumentar la orina en molestias urinarias leves (uso tradicional).',
dosis:{adulto:'Infusión o decocción: 1 cucharada colmada (2–4 g) de barbas secas en 150 ml, hasta 3 veces al día, con agua abundante durante el día.',max:'3 tazas al día.',ninos:'Solo adultos.',duracion:'Máximo 2 semanas. Fiebre, sangre en la orina, dolor al orinar o de riñón: al médico.',inter:'NO con hinchazones por problemas de corazón o riñón. Con diuréticos o litio, consulta.'},
recetas:[
{t:'Infusión de barbas de maíz',para:'Molestias urinarias leves',ing:['1 cucharada colmada de barbas secas (o un puñado de frescas)','150 ml de agua'],pasos:['Vierte el agua recién hervida (o hierve 2–3 minutos si están secas).','Tapa 10 minutos y cuela.','Tómala hasta 3 veces al día, sin tomarla por la noche.'],consejo:'Bebe además 1,5–2 litros de agua al día.',conserva:'En nevera, 1 día.'},
{t:'Barbas secas para guardar',para:'Conservar',ing:['Barbas de 4–5 mazorcas frescas'],pasos:['Quítalas antes de cocinar la mazorca.','Extiéndelas en una rejilla a la sombra, en lugar aireado, 3–5 días.','Guárdalas cuando crujan.'],consejo:'Que sean de maíz no tratado.',conserva:'1 año en tarro cerrado.'},
{t:'Infusión con abedul',para:'Ayuda urinaria (adultos)',ing:['1 cucharadita de barbas de maíz','1 cucharadita de hoja de abedul','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala por la mañana.'],consejo:'No uses mezclas diuréticas más de 2 semanas.',conserva:'Recién hecha.'}
],
sobre:{hay:'No se han descrito intoxicaciones. Puede dar alergia en personas sensibles al maíz y orinar mucho.',sintomas:'Picor, ronchas; orinar mucho.',consecuencias:'Leves.',hacer:['Suspende.','Si hay ahogo o hinchazón de cara: 112.','Ante cualquier duda: 91 562 04 20.'],frenar:'Suspender.'},
fuente:'Uso tradicional; la EMA (HMPC) tiene en borrador una monografía sobre estigmas de maíz para molestias urinarias. Dosis prudentes.'};

/* ===== Pack 26: anis, comi, julivert (umbelíferas de cocina) ===== */
window.NEWPL.push(
{id:'anis',ca:'Anís, matafaluga',es:'Anís verde',sci:'Pimpinella anisum',fam:'Umbelíferas',col:'#f2f0e0',risk:2,tags:['dig','resp'],parts:'Frutos («semillas»), comprados',harv:[8,9],flor:[6,7,8],
hab:'Cultivado (antes en el Empordà y la Segarra); casi nunca silvestre. Cómpralo en herbolario o tienda de especias.',
keys:['Hierba anual de 30–60 cm','Hojas de abajo redondeadas y dentadas; las de arriba divididas en tiras finas','Umbelas pequeñas de flores blancas','Frutos pequeños, ovalados, gris verdosos, con pelitos, que huelen y saben fuerte a anís'],
conf:'PELIGRO en el campo: la cicuta, la enante y el perejil de perro (Aethusa), MORTALES, son umbelíferas de flor blanca como el anís. No recojas umbelíferas silvestres: compra el anís. No lo confundas con el anís estrellado (badiana), otra planta: el falso anís estrellado japonés es tóxico y se han dado intoxicaciones en bebés. NUNCA des infusiones de anís estrellado a bebés.',
rec:'Compra los frutos enteros en herbolario o tienda de especias; machácalos justo antes de usarlos.',
prep:'Infusión de frutos machacados.',
uses:'Digestiones pesadas con hinchazón y gases; tos con mucosidad en el resfriado.',
cult:'Sol pleno y suelo ligero; se siembra en primavera y se cosecha en verano.',
cul:'La «matafaluga» da sabor a las cocas, los panellets y el anís de destilería.',
prec:'A partir de 12 años. No con alergia a las umbelíferas (apio, hinojo, comino, cilantro, eneldo) ni al anetol. No en embarazo ni lactancia como remedio. El aceite esencial: nunca en menores de 18.',
prob:['digestion','gases','tos'],ci:{nin:'x',emb:'x',lact:'x'},
tr:{porte:['hierba'],flor:['blanca'],umb:['si'],hoja:['dividida','lobulada'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada']}},
{id:'comi',ca:'Comí de prat, carvi',es:'Alcaravea',sci:'Carum carvi',fam:'Umbelíferas',col:'#f0ece0',risk:2,tags:['dig'],parts:'Frutos («semillas»), comprados',harv:[7,8],flor:[5,6,7],
hab:'Prados de montaña del Pirineo; también cultivado. Para uso, cómpralo.',
keys:['Hierba bienal de 30–80 cm, de tallo hueco y estriado','Hojas divididas muy finamente; en la base de las hojas, segmentos en cruz','Umbelas de flores blancas o rosadas','Frutos alargados, curvados, pardos, con 5 costillas claras; olor a alcaravea (como el pan de centeno); el olor solo no basta para descartar umbelíferas tóxicas'],
conf:'PELIGRO: en los prados de montaña crecen umbelíferas MORTALES de flor blanca (cicuta, enante, Aethusa). No recojas comino de prado silvestre si no eres experto: cómpralo. No confundir con el comino de cocina (Cuminum cyminum), otra planta.',
rec:'Compra los frutos enteros; machácalos justo antes de usarlos.',
prep:'Infusión de frutos machacados.',
uses:'Hinchazón y gases; digestiones pesadas.',
cult:'Sol, suelo fresco; florece el segundo año.',
cul:'Da su sabor al pan de centeno y a muchos quesos del norte de Europa.',
prec:'A partir de 12 años. No con alergia a las umbelíferas (hinojo, anís, apio, cilantro, eneldo), a la artemisa o al abedul. Si dura más de 2 semanas, al médico. En embarazo o lactancia, consulta antes de usarla como remedio.',
prob:['gases','digestion'],ci:{nin:'x',emb:'p',lact:'p'},
tr:{porte:['hierba'],flor:['blanca','rosa'],umb:['si'],hoja:['dividida'],olor:['si'],cuad:['no'],def:['no'],hab:['humedo','cultivada']}},
{id:'julivert',ca:'Julivert',es:'Perejil',sci:'Petroselinum crispum',fam:'Umbelíferas',col:'#e2eed8',risk:2,tags:['diu','coc'],parts:'Hojas (y raíz)',harv:[3,4,5,6,7,8,9,10],flor:[6,7],
hab:'Cultivado en huertos y macetas; a veces asilvestrado en muros y huertos abandonados.',
keys:['Hojas brillantes, divididas en folíolos triangulares dentados (perejil liso) o rizados (perejil rizado)','Olor a perejil al estrujarlo (el olor solo no basta: el nabo del diablo, mortal, huele parecido)','El segundo año, tallo floral con umbelas de flores amarillo verdosas','Raíz blanca, fina o gruesa (perejil de raíz)'],
conf:'PELIGRO MORTAL: el perejil de perro (Aethusa cynapium, «julivert de gos») nace como MALA HIERBA en huertos y bancales, a menudo entre el perejil sembrado; la cicuta (Conium maculatum) también se le parece. El OLOR NO sirve para aceptar la planta: el del perejil de perro puede ser débil y tus manos huelen a perejil después de tocar el bueno. Rasgos del perejil de perro: hojas de un verde más oscuro y BRILLANTE por debajo; flores BLANCAS (las del perejil son amarillo verdosas); y bajo cada umbelita, 3 brácteas largas y estrechas que cuelgan hacia FUERA, como una barba. La cicuta tiene el tallo con MANCHAS púrpura. Usa perejil comprado o de una maceta con tierra nueva sembrada por ti; arranca toda planta que no hayas sembrado, y si dudas de una sola, tira el manojo. El perejil rizado es el más difícil de confundir.',
rec:'Solo de una maceta o bancal sembrado por ti, cortando las hojas exteriores de las matas que sembraste; nunca plantas que hayan nacido solas entre ellas. Si no estás seguro, cómpralo.',
prep:'En la comida; infusión suave de hojas.',
uses:'Uso tradicional para aumentar la orina en molestias urinarias leves; condimento rico en vitamina C.',
cult:'Siembra en primavera; tarda en germinar (2–4 semanas). Media sombra en verano.',
cul:'La picada catalana lleva ajo y perejil machacados en el mortero.',
prec:'En la comida, seguro. Como remedio: NO en embarazo (en dosis altas, y sobre todo las semillas y el aceite, pueden provocar contracciones), ni con inflamación del riñón. Nunca semillas ni aceite esencial. Rico en vitamina K: con anticoagulantes, no cambies de golpe lo que comes.',
prob:['liquidos'],ci:{emb:'x',lact:'p',nin:'x',ado:'x',ren:'x',antic:'p'},
tr:{porte:['hierba'],flor:['amarilla','verde'],umb:['si'],hoja:['compuesta','dividida'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada']}}
);
window.PACKS.push({n:26,fecha:'2026-12-11 12:40',titulo:'Umbelíferas de la cocina: compradas, no recogidas',ids:['anis','comi','julivert'],nota:'Anís y alcaravea para los gases, y el perejil. Las tres son umbelíferas, la familia de la cicuta: cómpralas o siémbralas, no las recojas en el campo.'});

window.REM['anis']={
resumen:'Digestiones pesadas con hinchazón y gases; tos con mucosidad en el resfriado.',
dosis:{adulto:'Infusión: 1–3 g de frutos machacados (1 cucharadita) en 150 ml, hasta 3 veces al día.',max:'3 tazas al día.',ninos:'Solo a partir de 12 años.',duracion:'No más de 2 semanas seguidas. Tos de más de 1 semana o que empeora: al médico.',inter:'No con alergia a las umbelíferas. No en embarazo ni lactancia como remedio.'},
recetas:[
{t:'Infusión de anís',para:'Gases e hinchazón',ing:['1 cucharadita de anís verde','150 ml de agua'],pasos:['Machaca el anís en el mortero justo antes.','Vierte el agua recién hervida y tapa 10 minutos.','Cuela y tómala después de comer.'],consejo:'Tapada, no se escapa el aroma (que es lo que actúa).',conserva:'Recién hecha.'},
{t:'Infusión de los tres granos',para:'Digestión pesada',ing:['1/2 cucharadita de anís','1/2 cucharadita de hinojo (comprado)','1/2 cucharadita de alcaravea','200 ml de agua'],pasos:['Machaca los tres frutos.','Vierte el agua recién hervida y tapa 10 minutos.','Cuela y tómala tibia después de comer.'],consejo:'Es la mezcla clásica para los gases (a partir de 12 años). Compra los tres granos.',conserva:'Recién hecha.'},
{t:'Infusión para la tos con flemas',para:'Tos con mucosidad',ing:['1 cucharadita de anís','1 cucharadita de tomillo','200 ml de agua','Miel'],pasos:['Machaca el anís.','Vierte el agua recién hervida sobre las dos plantas y tapa 10 minutos.','Cuela, añade miel (nunca a menores de 1 año) y tómala caliente.'],consejo:'Tos más de 1 semana, fiebre alta o ahogo: al médico.',conserva:'Recién hecha.'}
],
sobre:{hay:'Los frutos en dosis normales no dan intoxicaciones; el aceite esencial sí puede, sobre todo en niños. El riesgo grave es confundirlo con el anís estrellado japonés (tóxico) o con umbelíferas silvestres mortales.',sintomas:'Aceite: náuseas, vómitos, somnolencia, convulsiones. Anís estrellado falso en bebés: irritabilidad, temblores, vómitos, convulsiones.',consecuencias:'Moderadas o graves en niños.',hacer:['Si un niño tomó aceite esencial o infusión de anís estrellado y está raro: 112.','Llama al 91 562 04 20.','No provoques el vómito.'],frenar:'Hospital.'},
fuente:'Según la monografía de la EMA (HMPC) sobre fruto de anís: uso tradicional para molestias digestivas leves con hinchazón y gases y como expectorante en la tos del resfriado; a partir de 12 años; contraindicado con alergia a las umbelíferas.'};

window.REM['comi']={
resumen:'Hinchazón y gases; digestiones pesadas.',
dosis:{adulto:'Infusión: 1,5–3 g de frutos machacados (1 cucharadita) en 150 ml, hasta 3 veces al día.',max:'3 tazas al día.',ninos:'Solo a partir de 12 años.',duracion:'Si dura más de 2 semanas, al médico.',inter:'No con alergia a las umbelíferas, la artemisa o el abedul.'},
recetas:[
{t:'Infusión de alcaravea',para:'Gases e hinchazón',ing:['1 cucharadita de alcaravea','150 ml de agua'],pasos:['Machaca los frutos justo antes.','Vierte el agua recién hervida y tapa 10 minutos.','Cuela y tómala después de comer.'],consejo:'Machacada suelta mucho más aroma que entera.',conserva:'Recién hecha.'},
{t:'Pan con alcaravea',para:'Cocina',ing:['500 g de harina (mitad de centeno)','300 ml de agua','10 g de levadura','1 cucharada de alcaravea','Sal'],pasos:['Mezcla todo y amasa 10 minutos.','Deja levar 1–2 horas.','Forma el pan y hornea a 220 °C unos 35 minutos.'],consejo:'La alcaravea hace el pan más digestivo.',conserva:'3 días.'},
{t:'Col con alcaravea',para:'Cocina para no tener gases',ing:['1/2 col','1 cucharadita de alcaravea','Aceite y sal'],pasos:['Corta la col en tiras finas.','Saltéala con aceite y la alcaravea 10 minutos.','Sala al final.'],consejo:'La col sienta mejor con alcaravea.',conserva:'2 días en nevera.'}
],
sobre:{hay:'Los frutos no dan intoxicaciones en dosis normales; el aceite esencial puro sí puede irritar.',sintomas:'Náuseas, ardor; con el aceite, más graves.',consecuencias:'Leves.',hacer:['Suspende.','Si alguien tomó aceite esencial: 91 562 04 20.','Si hay mucha afectación: 112.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre fruto de alcaravea: uso tradicional para hinchazón y gases; a partir de 12 años; contraindicado con alergia a las umbelíferas, la artemisa o el abedul.'};

window.REM['julivert']={
resumen:'Uso tradicional para aumentar la orina en molestias urinarias leves; condimento.',
dosis:{adulto:'Infusión: 2 g de hoja seca (1 cucharada) o un puñadito de fresca en 150 ml, hasta 2 veces al día, bebiendo agua abundante.',max:'2 tazas al día.',ninos:'En la comida, sí; como remedio, solo adultos.',duracion:'Máximo 1–2 semanas. Fiebre, sangre en la orina o dolor al orinar: al médico.',inter:'NO en embarazo como remedio ni con inflamación del riñón. NUNCA semillas ni aceite esencial. Con anticoagulantes, no cambies de golpe la cantidad que comes.'},
recetas:[
{t:'Infusión suave de perejil',para:'Molestias urinarias leves',ing:['Un puñadito de perejil fresco (o 1 cucharada seco)','150 ml de agua'],pasos:['Lava y pica el perejil.','Vierte el agua recién hervida y tapa 10 minutos.','Cuela y tómala por la mañana; bebe agua durante el día.'],consejo:'Solo hojas, nunca semillas.',conserva:'Recién hecha.'},
{t:'Picada catalana',para:'Cocina',ing:['2 dientes de ajo','Un manojo de perejil','10 almendras tostadas','1 rebanada de pan frito'],pasos:['Machaca el ajo con un poco de sal en el mortero.','Añade el perejil, las almendras y el pan, y machaca hasta hacer pasta.','Añádela al guiso al final de la cocción.'],consejo:'Espesa y da sabor a guisos y suquets.',conserva:'Al momento.'},
{t:'Salsa verde',para:'Cocina',ing:['Un manojo de perejil','1 diente de ajo','Zumo de 1/2 limón','100 ml de aceite de oliva','Sal'],pasos:['Pica muy fino el perejil y el ajo.','Mézclalo con el limón, el aceite y la sal.','Sírvelo con pescado o verduras.'],consejo:'Rica en vitamina C: mejor crudo.',conserva:'2 días en nevera.'}
],
sobre:{hay:'Las hojas en la comida son seguras. Las semillas y el aceite esencial (apiol) son tóxicos: dañan hígado y riñón y pueden provocar abortos. El riesgo de campo es el perejil de perro, mortal.',sintomas:'Apiol: vómitos, dolor de barriga, sangrado, orina oscura. Perejil de perro: ardor de boca, vómitos, temblores, debilidad, dificultad para respirar.',consecuencias:'Pueden ser graves o mortales.',hacer:['Si alguien tomó semillas, aceite o una planta que no es perejil y está mal: 112 YA.','Llama al 91 562 04 20.','Lleva la planta al hospital.'],frenar:'Hospital.'},
fuente:'No hay monografía de la EMA para el perejil. La Comisión E alemana recoge la hoja y la raíz para aumentar la orina y desaconseja el fruto (semillas). Dosis prudentes.'};

/* ===== Pack 27: passiflora, escolzia, civada (sueño y nervios) ===== */
window.NEWPL.push(
{id:'passiflora',ca:'Passiflora, flor de la passió',es:'Pasiflora, pasionaria',sci:'Passiflora incarnata',fam:'Pasifloráceas',col:'#e6ddf2',risk:1,tags:['rel'],parts:'Parte aérea',harv:[6,7,8],flor:[6,7,8,9],
hab:'Planta americana: solo cultivada. En los jardines de Cataluña lo común es OTRA especie, la pasionaria azul (P. caerulea), que no sirve.',
keys:['Trepadora con zarcillos, de tallos finos','Hojas de 3 lóbulos, con el borde finamente DENTADO','Flor grande, blanca o lila, con una corona de filamentos ondulados lila y morado','Fruto ovalado verde amarillento, comestible («maypop»)'],
conf:'La pasionaria azul de los jardines (Passiflora caerulea) tiene hojas de 5–7 lóbulos con el borde LISO, flor blanca con corona azul y fruto NARANJA; tiene glucósidos cianogénicos y no se usa como remedio. Compra la pasiflora en herbolario o farmacia.',
rec:'Mejor comprada. Si la cultivas, corta tallos con hojas y flores en verano y sécalos a la sombra.',
prep:'Infusión; extractos de farmacia.',
uses:'Nerviosismo y estrés leves; ayuda a dormir.',
cult:'Sol y suelo fértil; muere en invierno y rebrota de raíz.',
cul:'Los misioneros vieron en su flor los símbolos de la Pasión (corona de espinas, clavos, llagas): de ahí su nombre.',
prec:'A partir de 12 años. Puede dar sueño: cuidado al conducir y no la mezcles con alcohol ni sedantes. No en embarazo ni lactancia. Si dura más de 2 semanas, al médico.',
prob:['nervios','sueno'],ci:{nin:'x',sed:'x',emb:'x',lact:'x'},
tr:{porte:['arbusto'],flor:['lila','blanca'],umb:['no'],hoja:['lobulada'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']}},
{id:'escolzia',ca:'Rosella de Califòrnia',es:'Amapola de California',sci:'Eschscholzia californica',fam:'Papaveráceas',col:'#fce0b0',risk:2,tags:['rel'],parts:'Parte aérea florida',harv:[5,6,7,8],flor:[4,5,6,7,8,9],
hab:'Planta americana muy cultivada en jardines; se escapa a cunetas, taludes y solares soleados.',
keys:['Hojas gris azuladas, muy finamente divididas, como las de la ruda o el hinojo','Flores grandes de 4 pétalos NARANJAS o amarillos, satinados, que se cierran de noche y con nubes','El capullo lleva un capuchón puntiagudo que se cae al abrirse','Fruto: una vaina larga y fina, de 5–8 cm'],
conf:'PELIGRO: la celidonia (Chelidonium majus), TÓXICA para el hígado, también tiene 4 pétalos amarillos, pero su flor es pequeña (unos 2 cm). Sus hojas están divididas en lóbulos ANCHOS y redondeados, verdes por encima y azuladas por debajo (no en tiras finas), y al romperla suelta un látex NARANJA. La amapola de California tiene savia transparente. La amapola común (rosella) es roja. Ante la duda, cápsulas de farmacia.',
rec:'Parte aérea en flor, de plantas de jardín identificadas, en tiempo seco; sécala a la sombra.',
prep:'Polvo en cápsulas de farmacia; infusión casera con prudencia.',
uses:'Nerviosismo y estrés leves; ayuda a dormir.',
cult:'Sol pleno y suelo pobre y seco; se resiembra sola.',
cul:'Es la flor oficial de California.',
prec:'SOLO adultos. Da sueño: no conduzcas ni la mezcles con alcohol, sedantes o antidepresivos. NO en embarazo ni lactancia. Si dura más de 2 semanas, al médico.',
prob:['nervios','sueno'],ci:{nin:'x',ado:'x',sed:'x',emb:'x',lact:'x',antid:'x'},
tr:{porte:['hierba'],flor:['naranja','amarilla'],umb:['no'],hoja:['dividida'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada','ruderal','seco']}},
{id:'civada',ca:'Civada',es:'Avena',sci:'Avena sativa',fam:'Gramíneas',col:'#eef0d8',risk:1,tags:['rel','coc'],parts:'Planta verde antes de florecer (y el grano)',harv:[4,5],flor:[5,6],
hab:'Cultivada en campos de secano; las avenas silvestres (A. sterilis, A. fatua) son muy comunes en márgenes y campos.',
keys:['Gramínea de 50–120 cm con hojas planas como cintas','Espigas en PANÍCULA abierta: espiguillas colgantes repartidas en ramitas','Espiguillas grandes, con 2–3 granos','Lígula membranosa (una laminita blanca donde la hoja se une al tallo)'],
conf:'La cizaña (Lolium temulentum), mala hierba de los cereales, puede llevar un hongo tóxico: tiene una espiga PLANA y estrecha, con las espiguillas pegadas al eje, no colgantes. Las avenas silvestres son inofensivas, pero recoge solo de campos sin tratar. En cualquier espiga, granos sustituidos por espolones negros o morados (cornezuelo) son tóxicos: tira toda la planta.',
rec:'Planta verde antes de que espigue, de campos sin herbicidas; o compra «avena verde» en herbolario.',
prep:'Infusión de planta verde seca; copos de avena en la comida.',
uses:'Estrés y nerviosismo leves; ayuda a dormir (planta verde). Copos: desayuno nutritivo.',
cult:'Siembra en otoño en secano.',
cul:'En la Cataluña de montaña se daba la avena a los caballos y se hacían farinetes con su harina.',
prec:'A partir de 12 años como remedio. Con celiaquía, consulta antes de tomar avena verde o copos (pueden llevar gluten). Si los síntomas siguen, al médico. En embarazo o lactancia, consulta antes de usarla como remedio (en la comida, sin problema).',
prob:['nervios','sueno'],ci:{nin:'x',emb:'p',lact:'p'},
tr:{porte:['hierba'],flor:['verde','ninguna'],umb:['no'],hoja:['lineal'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada','ruderal']}}
);
window.PACKS.push({n:27,fecha:'2026-12-11 13:00',titulo:'Para el sueño y los nervios',ids:['passiflora','escolzia','civada'],nota:'Pasiflora, amapola de California y avena verde para el nerviosismo leve y el sueño. Ojo: la pasionaria azul de jardín no es la medicinal, y la celidonia (tóxica) se parece a la amapola de California.'});

window.REM['passiflora']={
resumen:'Nerviosismo y estrés leves; ayuda a dormir.',
dosis:{adulto:'Infusión: 1–2 g de planta seca (1 cucharadita colmada) en 150 ml, de 1 a 4 veces al día; para dormir, media hora antes de acostarse.',max:'4 tazas al día.',ninos:'Solo a partir de 12 años.',duracion:'Si dura más de 2 semanas o empeora, al médico.',inter:'Puede dar sueño: no la mezcles con alcohol, sedantes ni pastillas para dormir. Cuidado al conducir.'},
recetas:[
{t:'Infusión de pasiflora',para:'Nervios o insomnio leve',ing:['1 cucharadita colmada de pasiflora seca','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala por la tarde o media hora antes de dormir.'],consejo:'Acompáñala de rutina: misma hora de acostarse, sin pantallas.',conserva:'Recién hecha.'},
{t:'Infusión para dormir',para:'Insomnio leve',ing:['1 cucharadita de pasiflora','1 cucharadita de tila','1/2 cucharadita de melisa','200 ml de agua'],pasos:['Vierte el agua recién hervida sobre las tres plantas.','Tapa 10 minutos y cuela.','Tómala media hora antes de acostarte.'],consejo:'A partir de 12 años; no con pastillas para dormir.',conserva:'Recién hecha.'},
{t:'Rutina de la noche',para:'Dormir mejor',ing:['—'],pasos:['Cena ligero 2 horas antes de acostarte.','Apaga pantallas 1 hora antes.','Dormitorio oscuro, fresco y silencioso.'],consejo:'Insomnio de más de 3 semanas o tristeza intensa: al médico.',conserva:'—'}
],
sobre:{hay:'No se han descrito intoxicaciones graves; en exceso da mucho sueño, mareo y confusión.',sintomas:'Somnolencia, mareo, confusión, náuseas.',consecuencias:'Leves; peligro al conducir.',hacer:['Suspende y no conduzcas.','Si se mezcló con alcohol o sedantes y hay mucha somnolencia: 112.','Ante cualquier duda: 91 562 04 20.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre pasiflora: uso tradicional para síntomas leves de estrés y para ayudar a dormir; a partir de 12 años; consultar si dura más de 2 semanas.'};

window.REM['escolzia']={
resumen:'Nerviosismo y estrés leves; ayuda a dormir (solo adultos).',
dosis:{adulto:'Cápsulas de farmacia con polvo de la planta: 480–600 mg por toma, una con la cena y otra 30–60 minutos antes de acostarte. La infusión casera no tiene dosis validada; si aun así la usas: 1 g de planta seca (1 cucharadita rasa) en 150 ml, 1–2 veces al día, y nunca junto con las cápsulas.',max:'Cápsulas: 1.500 mg de polvo al día. Infusión: 2 tazas al día.',ninos:'Solo adultos.',duracion:'Si dura más de 2 semanas, al médico.',inter:'Da sueño: no la mezcles con alcohol, sedantes, pastillas para dormir ni antidepresivos. No conduzcas tras tomarla.'},
recetas:[
{t:'Infusión de amapola de California',para:'Insomnio leve (adultos)',ing:['1 cucharadita rasa de planta seca','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala media hora antes de acostarte.'],consejo:'Empieza por la dosis baja.',conserva:'Recién hecha.'},
{t:'Infusión relajante de tarde',para:'Nervios (adultos)',ing:['1/2 cucharadita de amapola de California','1 cucharadita de melisa','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos.','Cuela y tómala por la tarde.'],consejo:'No antes de conducir.',conserva:'Recién hecha.'},
{t:'Cómo distinguirla de la celidonia',para:'Seguridad',ing:['—'],pasos:['Rompe un tallo: la amapola de California suelta savia transparente; la celidonia, látex NARANJA.','Mira la hoja: gris azulada y muy dividida en la de California; verde y lobulada en la celidonia.','Ante la duda, no la uses.'],consejo:'Lávate las manos después de tocar celidonia.',conserva:'—'}
],
sobre:{hay:'No se han descrito intoxicaciones graves con la planta; en exceso da mucho sueño. El riesgo es confundirla con la celidonia.',sintomas:'Somnolencia intensa, mareo. Celidonia: dolor de barriga, vómitos, ictericia (piel amarilla).',consecuencias:'Somnolencia peligrosa al conducir; celidonia: daño de hígado.',hacer:['Si hay mucha somnolencia o se mezcló con alcohol o fármacos: 112.','Llama al 91 562 04 20.','Si notas la piel o los ojos amarillos, al médico.'],frenar:'Suspender; hospital si es grave.'},
fuente:'Según la monografía de la EMA (HMPC) sobre amapola de California: uso tradicional (polvo de la planta) para síntomas leves de estrés y para ayudar a dormir; solo adultos.'};

window.REM['civada']={
resumen:'Estrés y nerviosismo leves; ayuda a dormir (planta verde).',
dosis:{adulto:'Infusión: 2–3 g de avena verde seca (1 cucharada) en 250 ml, hasta 3 veces al día.',max:'3 tazas al día.',ninos:'Como remedio, a partir de 12 años.',duracion:'Si los síntomas siguen, al médico.',inter:'Sin interacciones conocidas.'},
recetas:[
{t:'Infusión de avena verde',para:'Estrés leve',ing:['1 cucharada de avena verde seca','250 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala por la tarde.'],consejo:'Sabe a hierba fresca, muy suave.',conserva:'Recién hecha.'},
{t:'Copos de avena de la noche',para:'Cena ligera',ing:['40 g de copos de avena','200 ml de leche o bebida vegetal','Canela'],pasos:['Calienta la leche con los copos 5 minutos, removiendo.','Añade canela.','Tómala templada.'],consejo:'Una cena caliente y ligera ayuda a dormir.',conserva:'Al momento.'},
{t:'Baño de avena para la piel',para:'Piel seca que pica',ing:['3 cucharadas de copos de avena','Una media o bolsa de tela'],pasos:['Mete los copos en la media y átala.','Déjala en el agua templada del baño 10 minutos, apretándola.','Báñate y sécate sin frotar.'],consejo:'Piel con heridas o mucho picor: al médico.',conserva:'—'}
],
sobre:{hay:'No se han descrito intoxicaciones. El riesgo es la cizaña con hongo, si se recoge mezclada.',sintomas:'Cizaña: mareo, vómitos, temblor, confusión.',consecuencias:'Normalmente leves.',hacer:['Suspende.','Si hay síntomas tras tomar planta recogida del campo: 91 562 04 20.','Si hay mucha afectación: 112.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre hierba de avena (antes de florecer): uso tradicional para síntomas leves de estrés y para ayudar a dormir; a partir de 12 años.'};

/* ===== Pack 28: equinacia, hamamelis, consolda ===== */
window.NEWPL.push(
{id:'equinacia',ca:'Equinàcia',es:'Equinácea',sci:'Echinacea purpurea',fam:'Compuestas',col:'#f2d4e4',risk:2,tags:['resp'],parts:'Planta florida (zumo fresco, de farmacia)',harv:[7,8],flor:[7,8,9],
hab:'Planta norteamericana: solo cultivada en jardines y huertos medicinales.',
keys:['Hierba vivaz de 60–120 cm, tallos ásperos','Hojas ovales o lanceoladas, ásperas, con el borde algo dentado','Cabezuela grande con lígulas ROSA PÚRPURA caídas hacia abajo','Centro abombado, como un erizo, de color naranja cobrizo y pinchudo'],
conf:'La rudbeckia de jardín tiene lígulas AMARILLAS y centro oscuro; no es medicinal. Otras equináceas (E. angustifolia, E. pallida) también se usan, pero en preparados distintos. Compra los preparados en farmacia.',
rec:'Los preparados estudiados son el ZUMO de la planta fresca florida (de farmacia). En casa, solo como planta de jardín.',
prep:'Zumo fresco estabilizado o comprimidos de farmacia.',
uses:'Prevención y tratamiento de corta duración del resfriado común.',
cult:'Sol, suelo bien drenado; muy decorativa y atrae mariposas.',
cul:'Los pueblos nativos de las praderas de Norteamérica la usaban para heridas y mordeduras.',
prec:'A partir de 12 años. Solo de 1 a 10 días seguidos. NO con enfermedades autoinmunes (lupus, esclerosis múltiple, artritis reumatoide…), tuberculosis, VIH, leucemia, ni con medicamentos inmunosupresores. NO con alergia a las compuestas; si tienes alergias o asma, consulta. No en embarazo ni lactancia.',
prob:['resfriado'],ci:{nin:'x',comp:'x',med:'x',asma:'p',emb:'x',lact:'x'},
tr:{porte:['hierba'],flor:['rosa','lila'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']}},
{id:'hamamelis',ca:'Hamamelis',es:'Hamamelis, avellano de bruja',sci:'Hamamelis virginiana',fam:'Hamamelidáceas',col:'#f6eab8',risk:1,tags:['piel'],parts:'Hojas y corteza (uso externo); agua destilada de farmacia',harv:[6,7,9],flor:[10,11,12,1],
hab:'Arbusto norteamericano: solo en jardines y parques.',
keys:['Arbusto de 2–5 m, de ramas en zigzag','Hojas ovaladas, asimétricas en la base, con el borde ONDULADO-dentado, parecidas a las del avellano','Florece en otoño e invierno, sin hojas: flores amarillas de 4 pétalos como cintas arrugadas','Cápsulas leñosas que disparan las semillas'],
conf:'Las hojas se parecen a las del avellano (Corylus avellana), que no es tóxico pero no es el mismo remedio. Lo práctico es comprar el agua de hamamelis o la pomada en farmacia.',
rec:'Mejor comprar el agua destilada de hamamelis o la pomada. Si tienes el arbusto, hojas sanas en verano, secas a la sombra.',
prep:'Decocción para lavados y compresas (uso externo); agua de hamamelis.',
uses:'Inflamación leve y sequedad de la piel; picor y escozor de hemorroides; enjuagues para encías.',
cult:'Media sombra, suelo ácido y fresco.',
cul:'El agua de hamamelis es un clásico tónico para la piel desde el siglo XIX.',
prec:'Uso EXTERNO. No sobre heridas abiertas ni en los ojos. Para la piel, desde los 6 años; enjuagues de boca, solo adultos; hemorroides, solo adultos. Hemorroides que sangran: al médico.',
prob:['piel','boca'],ci:{nin:'p',ado:'p'},
tr:{porte:['arbusto'],flor:['amarilla'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']}},
{id:'consolda',ca:'Consolda',es:'Consuelda',sci:'Symphytum officinale',fam:'Boragináceas',col:'#e6d8ee',risk:3,tags:['piel'],parts:'Raíz (SOLO pomadas de farmacia, por fuera)',harv:[],flor:[5,6,7],
hab:'Prados húmedos, orillas de ríos y acequias, sobre todo en el norte de Cataluña; también cultivada.',
keys:['Hierba grande de 50–120 cm, toda ÁSPERA por pelos rígidos','Hojas grandes, lanceoladas, de borde LISO y ásperas como lija; las del tallo se prolongan por él como ALAS (las de la roseta, no)','Flores en campanita tubular, colgantes, en racimos enrollados: lila, crema o rosadas','Raíz gruesa, negra por fuera y blanca y viscosa por dentro'],
conf:'PELIGRO MORTAL: antes de florecer, la roseta de la dedalera (Digitalis purpurea) se confunde con la de la consuelda, y hay muertes por infusiones hechas con dedalera. En la roseta no hay tallo, y la dedalera también tiene alas en el rabillo de la hoja: las alas NO sirven para distinguirlas. La hoja de la dedalera es SUAVE como terciopelo, blanquecina y con fieltro por debajo, y tiene el borde con dientes redondeados. La de la consuelda es ÁSPERA, raspa como una lija por sus pelos rígidos, y tiene el borde liso. La dedalera vive en claros de bosque y taludes de suelo ácido; la consuelda, en sitios húmedos. Las flores lo confirman: dedales grandes con manchas por dentro en la dedalera; campanitas pequeñas colgantes, en racimos enrollados, en la consuelda. La borraja, comestible, tiene flores azules en estrella. Y recuerda: la consuelda tampoco se toma.',
rec:'NO se recolecta para uso interno. Usa pomadas de farmacia con el contenido de alcaloides controlado.',
prep:'Pomada o crema de farmacia, por fuera.',
uses:'Por fuera: esguinces leves, golpes y contusiones.',
cult:'Suelo fresco y rico; se usa en el huerto como abono verde (en remojo, para regar).',
cul:'Se llamaba «suelda-huesos»: se creía que ayudaba a soldar fracturas.',
prec:'NUNCA por boca: sus alcaloides pirrolizidínicos dañan el hígado de forma grave. Solo por fuera, sobre piel SANA (sin heridas), solo adultos, máximo 10 días al año en total. NO en embarazo ni lactancia.',
prob:['golpes','musculos'],ci:{emb:'x',lact:'x',nin:'x',ado:'x',hig:'x'},
tr:{porte:['hierba'],flor:['lila','rosa','blanca'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no','pica'],hab:['humedo','cultivada']}}
);
window.PACKS.push({n:28,fecha:'2026-12-11 13:20',titulo:'Defensas y piel: dos de farmacia y una solo por fuera',ids:['equinacia','hamamelis','consolda'],nota:'Equinácea para el resfriado (unos días), hamamelis para la piel y consuelda SOLO en pomada. Ojo: la roseta de la consuelda se confunde con la dedalera, mortal.'});

window.REM['equinacia']={
resumen:'Prevención y tratamiento de corta duración del resfriado común.',
dosis:{adulto:'Zumo de la planta fresca (de farmacia): 6–9 ml al día repartidos en 2–4 tomas, o comprimidos según el prospecto. Empieza a los primeros síntomas.',max:'9 ml de zumo al día.',ninos:'Solo a partir de 12 años.',duracion:'Máximo 10 días seguidos. Si el resfriado dura más, al médico.',inter:'NO con enfermedades autoinmunes, tuberculosis, VIH, leucemia ni inmunosupresores. NO con alergia a las compuestas.'},
recetas:[
{t:'Cómo tomarla',para:'Resfriado',ing:['Zumo o comprimidos de equinácea de farmacia'],pasos:['Empieza en cuanto notes los primeros síntomas.','Toma la dosis del prospecto repartida en el día.','Para a los 10 días como mucho.'],consejo:'Tomarla siempre «para prevenir» no tiene sentido y puede dar alergias.',conserva:'Según el envase.'},
{t:'Caldo reconfortante para el resfriado',para:'Acompañar el resfriado',ing:['1 litro de caldo de pollo o verduras','2 dientes de ajo','1 trocito de jengibre','Perejil'],pasos:['Calienta el caldo con el ajo y el jengibre en láminas.','Hierve 10 minutos.','Sirve con perejil picado.'],consejo:'Beber líquidos calientes alivia la congestión.',conserva:'2 días en nevera.'},
{t:'Señales para ir al médico',para:'Resfriado',ing:['—'],pasos:['Fiebre de más de 39 °C o más de 3 días.','Dificultad para respirar o dolor en el pecho.','Dolor de oído o de cara intenso, o síntomas más de 10 días.'],consejo:'En bebés y mayores, consulta antes.',conserva:'—'}
],
sobre:{hay:'No se han descrito intoxicaciones graves. Puede dar alergia (a veces fuerte en personas alérgicas o asmáticas) y molestias digestivas.',sintomas:'Picor, ronchas, ahogo, hinchazón de cara; náuseas.',consecuencias:'Normalmente leves; la alergia puede ser grave.',hacer:['Si hay ahogo o hinchazón de cara o labios: 112.','Suspende.','Ante cualquier duda: 91 562 04 20.'],frenar:'Suspender; urgencias si hay alergia grave.'},
fuente:'Según la monografía de la EMA (HMPC) sobre equinácea (zumo de la planta fresca): uso bien establecido para la prevención y el tratamiento de corta duración del resfriado; a partir de 12 años; consultar si dura más de 10 días.'};

window.REM['hamamelis']={
resumen:'Por fuera: inflamación leve y sequedad de la piel; picor de hemorroides; enjuagues de encías.',
dosis:{adulto:'Decocción: 5–10 g de hoja o corteza (2 cucharadas) en 250 ml, para compresas o lavados 2–3 veces al día. Agua de hamamelis de farmacia: sin diluir o diluida, según el envase.',max:'3 aplicaciones al día.',ninos:'Piel (compresas o agua de hamamelis): desde los 6 años. Enjuagues de boca y hemorroides: solo adultos.',duracion:'Piel y boca: si no mejora en 1 semana, consulta. Hemorroides: si no mejora en 2 semanas, al médico.',inter:'Solo uso externo. No en heridas abiertas ni en los ojos.'},
recetas:[
{t:'Compresas de hamamelis',para:'Piel irritada o enrojecida',ing:['2 cucharadas de hoja seca','250 ml de agua'],pasos:['Hierve 10 minutos y cuela.','Deja enfriar del todo.','Aplica con una gasa 10 minutos, 2–3 veces al día.'],consejo:'Fría alivia más.',conserva:'En nevera, 2 días.'},
{t:'Tónico de agua de hamamelis',para:'Piel grasa o irritada',ing:['Agua de hamamelis de farmacia','Algodón'],pasos:['Empapa un algodón.','Pásalo por la piel limpia.','Deja secar.'],consejo:'Prueba antes en un trocito de piel.',conserva:'Según el envase.'},
{t:'Baño de asiento',para:'Picor y escozor de hemorroides',ing:['3 cucharadas de corteza o hoja','1 litro de agua'],pasos:['Hierve 15 minutos y cuela.','Añade a un barreño con agua templada.','Siéntate 10 minutos, 1–2 veces al día; seca con suavidad.'],consejo:'Solo adultos. Si hay sangrado, al médico.',conserva:'Recién hecho.'}
],
sobre:{hay:'Por fuera no se han descrito efectos graves; a veces irrita o da alergia en la piel.',sintomas:'Rojez, picor.',consecuencias:'Leves.',hacer:['Lava con agua.','Suspende.','Si alguien bebió el agua de hamamelis en cantidad: 91 562 04 20.','Si hay dificultad para respirar, hinchazón de cara o mucha afectación: 112.'],frenar:'Suspender.'},
fuente:'Según las monografías de la EMA (HMPC) sobre hoja, corteza y destilado de hamamelis: uso tradicional externo para inflamación leve y sequedad de la piel, hemorroides y enjuagues de boca.'};

window.REM['consolda']={
resumen:'Solo por fuera, en pomada de farmacia: esguinces leves, golpes y contusiones.',
dosis:{adulto:'Pomada o crema de farmacia: una capa fina sobre piel SANA, 2 veces al día o según el prospecto.',max:'Máximo 10 días seguidos (aquí, por prudencia, 10 días al año).',ninos:'Solo adultos.',duracion:'Máximo 10 días. Si el dolor o la hinchazón no mejoran, al médico.',inter:'NUNCA por boca. Nunca sobre heridas. No en embarazo ni lactancia.'},
recetas:[
{t:'Cómo usar la pomada',para:'Esguince leve o golpe',ing:['Pomada de consuelda de farmacia'],pasos:['Lava y seca la piel (que no tenga heridas).','Extiende una capa fina sin frotar fuerte.','Repite según el prospecto, máximo 10 días.'],consejo:'Lávate las manos después.',conserva:'Según el envase.'},
{t:'Frío y reposo (lo primero)',para:'Esguince recién hecho',ing:['Hielo envuelto en un trapo','Una venda'],pasos:['Pon frío 15 minutos cada 2–3 horas las primeras 48 horas.','Venda sin apretar y eleva la zona.','Descansa la articulación.'],consejo:'Si no puedes apoyar el pie o hay deformidad: urgencias.',conserva:'—'},
{t:'Abono de consuelda para el huerto',para:'Huerto (NO para personas)',ing:['1 kg de hojas de consuelda','10 litros de agua'],pasos:['Trocea las hojas y déjalas en un cubo con agua 2–3 semanas, tapado.','Cuela: huele muy mal, es normal.','Diluye 1 parte en 10 de agua para regar.'],consejo:'Etiqueta el cubo: no es para beber.',conserva:'1 mes.'}
],
sobre:{hay:'Sí: por boca, sus alcaloides pirrolizidínicos dañan el hígado (obstrucción de sus venas), sobre todo si se toma repetidamente. El riesgo agudo es confundirla con la dedalera, mortal.',sintomas:'Consuelda tomada: dolor en la parte derecha del abdomen, hinchazón de barriga, piel amarilla (semanas después). Dedalera: vómitos, visión amarilla o borrosa, pulso muy lento o irregular, mareo.',consecuencias:'Consuelda: daño grave de hígado. Dedalera: puede ser MORTAL.',hacer:['Si alguien tomó una infusión de «consuelda» y vomita o tiene el pulso raro: 112 YA (puede ser dedalera).','Llama al 91 562 04 20.','Lleva la planta al hospital.'],frenar:'Dedalera: hospital (hay antídoto).'},
fuente:'Según la monografía de la EMA (HMPC) sobre raíz de consuelda: uso tradicional SOLO en la piel para esguinces leves y contusiones; solo adultos, máximo 10 días; por sus alcaloides pirrolizidínicos, la exposición debe ser mínima.'};

/* ===== Pack 29: centaura, te-muntanya, matricaria ===== */
window.NEWPL.push(
{id:'centaura',ca:'Centaura menor',es:'Centaura menor',sci:'Centaurium erythraea',fam:'Gencianáceas',col:'#f6d6e2',risk:1,tags:['dig'],parts:'Parte aérea florida',harv:[6,7,8],flor:[6,7,8,9],
hab:'Claros de bosque, prados secos, taludes y márgenes de caminos de toda Cataluña.',
keys:['Hierba de 10–40 cm con una roseta de hojas en la base','Tallo CUADRANGULAR, erguido, ramificado arriba','Hojas OPUESTAS, enteras, con 3–5 nervios paralelos','Flores ROSA en estrella de 5 pétalos, en ramilletes planos; sabor amarguísimo'],
conf:'La murajes (Anagallis arvensis), TÓXICA, también tiene flores de 5 pétalos y hojas opuestas, pero es rastrera, sin roseta, sus flores salen SOLAS de las axilas en un rabillo largo y son rojo anaranjado o azules (rara vez rosas), y sus hojas tienen puntitos negros por debajo.',
rec:'Corta las sumidades en plena floración sin arrancar la roseta; sécalas en ramilletes a la sombra.',
prep:'Infusión amarga.',
uses:'Falta de apetito pasajera; digestiones pesadas.',
cult:'Bienal; difícil de cultivar.',
cul:'Era uno de los «amargos» de las tisanas de primavera para abrir el apetito.',
prec:'Solo adultos. NO con úlcera de estómago. No en embarazo ni lactancia. Si dura más de 2 semanas, al médico.',
prob:['digestion'],ci:{nin:'x',ado:'x',refl:'p',emb:'x',lact:'x'},
tr:{porte:['hierba','roseta'],flor:['rosa'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['si'],def:['no'],hab:['seco','bosque']}},
{id:'te-muntanya',ca:'Te de muntanya, herba de Sant Antoni',es:'Té de montaña, rabo de gato',sci:'Sideritis hyssopifolia, S. hirsuta y otras',fam:'Lamiáceas',col:'#f6f0c8',risk:2,tags:['resp','dig'],parts:'Sumidades floridas',harv:[6,7,8],flor:[6,7,8],
hab:'Pastos pedregosos y roquedos calizos del Pirineo y Prepirineo (S. hyssopifolia); garrigas y márgenes secos (S. hirsuta).',
keys:['Mata baja de 15–40 cm, de base leñosa, a menudo con pelos','Tallo CUADRADO; hojas opuestas, estrechas, a veces con algunos dientes','Flores AMARILLO pálido de DOS labios, en pisos a lo largo de la punta del tallo; cada piso, entre brácteas anchas en forma de corazón con dientes espinosos, distintas de las hojas','Aroma suave al frotarla'],
conf:'PELIGRO: los Teucrium (zamarrilla, camedrio, Teucrium montanum), que crecen en los mismos pastos y roquedos, también se toman en infusión y han causado hepatitis graves. Algunos tienen flores AMARILLAS o blanco amarillentas: el color NO basta. Mira la flor de cerca. En el te de muntanya tiene DOS labios (uno arriba, como una capucha, y otro abajo) y sale en pisos de entre brácteas anchas en forma de corazón, con dientes espinosos, distintas de las hojas. En el Teucrium la flor no tiene labio de arriba (solo una «lengua» hacia abajo) y las flores salen en cabezuelas apretadas en la punta o en racimos, sin brácteas espinosas. Si no ves las brácteas espinosas, no la recojas.',
rec:'Corta las puntas floridas sin arrancar la mata; sécalas en ramilletes a la sombra.',
prep:'Infusión.',
uses:'Tos del resfriado; molestias leves de estómago e intestino; infusión de sobremesa.',
cult:'Sol pleno, suelo calizo y pobre.',
cul:'El «te de roca» y el «te de muntanya» son tisanas típicas de las casas del Pirineo.',
prec:'Solo adultos. La monografía europea trata especies de los Balcanes; las nuestras se usan igual por tradición. Tos de más de 1 semana o que empeora: al médico. No con alergia a las labiadas. No en embarazo ni lactancia (no hay datos de seguridad).',
prob:['tos','resfriado','digestion'],ci:{nin:'x',ado:'x',emb:'x',lact:'x',lab:'x'},
tr:{porte:['arbusto','hierba'],flor:['amarilla'],umb:['no'],hoja:['entera','lineal'],olor:['si'],cuad:['si'],def:['espinas','no'],hab:['seco']}},
{id:'matricaria',ca:'Matricària',es:'Matricaria, hierba de Santa María',sci:'Tanacetum parthenium',fam:'Compuestas',col:'#f6f6e6',risk:2,tags:['rel'],parts:'Parte aérea (polvo en cápsulas)',harv:[6,7,8],flor:[6,7,8,9],
hab:'Cultivada en jardines y huertos; asilvestrada en muros, escombreras y bordes de pueblos.',
keys:['Mata de 30–70 cm, de olor fuerte y amargo al frotarla','Hojas verde amarillento, divididas en lóbulos ANCHOS y dentados (no en hilos)','Cabezuelas pequeñas como margaritas: lígulas blancas cortas y botón amarillo PLANO','Muchas cabezuelas en ramillete plano'],
conf:'Se confunde con la manzanilla (Matricaria), que tiene hojas en hilos finísimos, botón amarillo cónico y HUECO y olor dulce. No uses la matricaria como manzanilla ni la des a niños.',
rec:'Cultivada; corta las sumidades al florecer y sécalas. Mejor cápsulas de farmacia (dosis controlada).',
prep:'Polvo de la planta en cápsulas (dosis de 100 mg al día).',
uses:'Prevención de la migraña, después de que el médico haya descartado otras causas del dolor de cabeza.',
cult:'Sol, cualquier suelo; se resiembra sola.',
cul:'Su nombre (parthenium) y el castellano «matricaria» aluden a su uso antiguo en molestias de mujeres.',
prec:'Solo adultos y tras ver al médico. NO en embarazo ni lactancia. Con anticoagulantes, consulta. NO con alergia a las compuestas. Mascar hojas frescas puede dar llagas en la boca. Si se deja tras mucho tiempo, puede volver el dolor de cabeza.',
prob:[],ci:{emb:'x',lact:'x',nin:'x',ado:'x',antic:'p',comp:'x'},
tr:{porte:['hierba'],flor:['blanca'],umb:['no'],hoja:['dividida','lobulada'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada','ruderal']}}
);
window.PACKS.push({n:29,fecha:'2026-12-11 13:40',titulo:'Amargos y tisanas de montaña',ids:['centaura','te-muntanya','matricaria'],nota:'Centaura menor para el apetito, té de montaña del Pirineo para la tos y el estómago, y matricaria para prevenir la migraña. Ojo: el camedrio y las zamarrillas, que dañan el hígado, crecen con el té de montaña.'});

window.REM['centaura']={
resumen:'Falta de apetito pasajera y digestiones pesadas.',
dosis:{adulto:'Infusión: 1–2 g de planta seca (1 cucharadita) en 150 ml, hasta 3 veces al día, 30 minutos antes de comer.',max:'3 tazas al día.',ninos:'Solo adultos.',duracion:'Si dura más de 2 semanas, al médico.',inter:'NO con úlcera de estómago.'},
recetas:[
{t:'Infusión amarga de centaura',para:'Falta de apetito',ing:['1 cucharadita de centaura seca','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala a sorbos 30 minutos antes de comer.'],consejo:'Es muy amarga: no la endulces, el amargor es lo que actúa.',conserva:'Recién hecha.'},
{t:'Amargo de primavera',para:'Digestión pesada',ing:['1/2 cucharadita de centaura','1/2 cucharadita de diente de león','1 cucharadita de menta','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala antes de comer.'],consejo:'Con reflujo, quita la menta.',conserva:'Recién hecha.'},
{t:'Señales para ir al médico',para:'Falta de apetito',ing:['—'],pasos:['Pérdida de peso sin buscarla.','Falta de apetito más de 2 semanas.','Dolor de estómago, vómitos o heces negras.'],consejo:'No tapes estos síntomas con plantas.',conserva:'—'}
],
sobre:{hay:'No se han descrito intoxicaciones; en exceso irrita el estómago. El riesgo es confundirla con la murajes, tóxica.',sintomas:'Ardor de estómago, náuseas. Murajes: vómitos, diarrea, dolor de barriga.',consecuencias:'Leves.',hacer:['Suspende.','Si alguien tomó murajes: 91 562 04 20.','Si hay mucha afectación: 112.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre centaura menor: uso tradicional para la indigestión leve y la falta de apetito pasajera; solo adultos; no con úlcera de estómago; consultar a las 2 semanas.'};

window.REM['te-muntanya']={
resumen:'Tos del resfriado; molestias leves de estómago e intestino.',
dosis:{adulto:'Infusión: 2 g de sumidades secas (1 cucharada) en 150 ml, hasta 3 veces al día.',max:'3 tazas al día.',ninos:'Solo adultos como remedio.',duracion:'Tos: si dura más de 1 semana o empeora, al médico. Estómago: si dura más de 2 semanas, consulta.',inter:'Sin interacciones conocidas.'},
recetas:[
{t:'Té de montaña',para:'Infusión de sobremesa o estómago',ing:['1 cucharada de te de muntanya seco','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 5–10 minutos y cuela.','Tómalo después de comer.'],consejo:'Puedes endulzarlo con miel.',conserva:'Recién hecho.'},
{t:'Infusión para la tos',para:'Tos del resfriado',ing:['1 cucharada de te de muntanya','1/2 cucharadita de tomillo','200 ml de agua','Miel'],pasos:['Vierte el agua recién hervida sobre las plantas.','Tapa 10 minutos y cuela.','Añade miel (nunca a menores de 1 año) y tómala caliente.'],consejo:'Fiebre alta, ahogo o tos de más de 1 semana: al médico.',conserva:'Recién hecha.'},
{t:'Ramillete para secar',para:'Conservar',ing:['Puntas floridas'],pasos:['Corta las puntas sin arrancar la mata.','Átalas y cuélgalas boca abajo a la sombra.','Guárdalas en un tarro cuando crujan.'],consejo:'Comprueba cada planta: flores amarillas entre brácteas espinosas.',conserva:'1 año.'}
],
sobre:{hay:'No se han descrito intoxicaciones con el té de montaña. El riesgo grave es confundirlo con el camedrio o las zamarrillas (Teucrium), que dañan el hígado.',sintomas:'Teucrium: cansancio, náuseas, orina oscura y piel amarilla, semanas después de tomarlo seguido.',consecuencias:'Teucrium: hepatitis, a veces grave.',hacer:['Si has tomado «té de montaña» y notas la piel o los ojos amarillos: al médico YA.','Llama al 91 562 04 20.','Lleva la planta.','Si hay piel amarilla con confusión, somnolencia o sangrados: 112.'],frenar:'Suspender; control médico del hígado.'},
fuente:'Según la monografía de la EMA (HMPC) sobre Sideritis (especies de los Balcanes): uso tradicional para la tos del resfriado y molestias digestivas leves; solo adultos; consultar si la tos dura más de 1 semana. Nuestras especies se usan igual por tradición.'};

window.REM['matricaria']={
resumen:'Prevención de la migraña (solo adultos, tras ver al médico).',
dosis:{adulto:'Cápsulas de farmacia: 100 mg de polvo de la planta UNA vez al día, todos los días.',max:'100 mg al día.',ninos:'Solo adultos.',duracion:'El efecto tarda semanas. Si en 2–3 meses no mejora, o empeora, consulta. Para dejarla, mejor poco a poco.',inter:'Con anticoagulantes o antiagregantes, consulta. NO con alergia a las compuestas. NO en embarazo ni lactancia.'},
recetas:[
{t:'Cómo tomarla',para:'Prevenir la migraña',ing:['Cápsulas de matricaria (100 mg)'],pasos:['Ve antes al médico para descartar otras causas del dolor de cabeza.','Toma 1 cápsula al día con comida.','Apunta tus migrañas en un diario para ver si funciona.'],consejo:'No sirve para cortar una migraña ya empezada.',conserva:'Según el envase.'},
{t:'Diario de migrañas',para:'Saber qué la desencadena',ing:['Una libreta o una app'],pasos:['Apunta día, hora, duración e intensidad.','Anota sueño, comidas, regla, estrés y medicación.','Llévalo al médico.'],consejo:'Dormir y comer a horas fijas ayuda mucho.',conserva:'—'},
{t:'Señales de alarma',para:'Dolor de cabeza',ing:['—'],pasos:['El peor dolor de cabeza de tu vida, de golpe: 112.','Dolor con fiebre y rigidez de cuello, o con debilidad, confusión o pérdida de visión: urgencias.','Dolor de cabeza nuevo después de los 50 años: al médico.'],consejo:'No esperes con estas señales.',conserva:'—'}
],
sobre:{hay:'No se han descrito intoxicaciones graves. Puede dar llagas en la boca, molestias de estómago o alergia; al dejarla, a veces vuelve el dolor de cabeza.',sintomas:'Llagas en la boca, náuseas, picor; dolores de cabeza de rebote.',consecuencias:'Leves.',hacer:['Suspende.','Si hay ahogo o hinchazón de cara: 112.','Ante cualquier duda: 91 562 04 20.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre matricaria: uso tradicional para prevenir la migraña tras descartar causas graves; solo adultos; 100 mg de polvo al día.'};

/* ===== Pack 30: gram, gavo, herniaria (vías urinarias) ===== */
window.NEWPL.push(
{id:'gram',ca:'Gram, agram',es:'Grama, grama de las boticas',sci:'Elymus repens (Agropyron repens)',fam:'Gramíneas',col:'#eef2dc',risk:1,tags:['diu'],parts:'Rizoma',harv:[3,4,9,10],flor:[6,7,8],
hab:'Campos de cultivo, huertos, márgenes y cunetas: mala hierba muy común, sobre todo en zonas frescas.',
keys:['Gramínea de 30–100 cm con hojas planas, verde azuladas','Espiga larga y estrecha, con las espiguillas pegadas al eje en dos filas, de CARA (no de canto)','Rizoma largo, blanco amarillento, brillante, con nudos, que se extiende bajo tierra','En la base de la hoja, dos «orejitas» pequeñas (aurículas) que abrazan el tallo'],
conf:'La grama común (Cynodon dactylon, también «gram» en catalán) es rastrera, con espigas en dedos, y tiene usos populares parecidos. La cizaña (Lolium) tiene espiguillas de canto y puede llevar un hongo tóxico, pero de ella no se usa el rizoma. Lava muy bien el rizoma: crece en campos que pueden estar tratados.',
rec:'Rizomas en primavera u otoño, de huertos sin herbicidas; lava, quita las raicillas, trocea y seca.',
prep:'Infusión o decocción del rizoma.',
uses:'Aumentar la orina para lavar las vías urinarias en molestias urinarias leves.',
cult:'Mala hierba invasora: no la plantes.',
cul:'Los perros y gatos mastican sus hojas cuando tienen el estómago revuelto.',
prec:'Solo adultos. Bebe mucha agua. NO con hinchazones por problemas de corazón o riñón. Si hay fiebre, sangre en la orina, dolor al orinar o espasmos, al médico. No en embarazo ni lactancia (no hay datos de seguridad).',
prob:['liquidos'],ci:{nin:'x',ado:'x',cor:'x',ren:'x',emb:'x',lact:'x'},
tr:{porte:['hierba'],flor:['verde','ninguna'],umb:['no'],hoja:['lineal'],olor:['no'],cuad:['no'],def:['no'],hab:['ruderal','cultivada']}},
{id:'gavo',ca:'Gavó, ruca',es:'Gatuña, uña de gato',sci:'Ononis spinosa',fam:'Leguminosas',col:'#f6d8e4',risk:1,tags:['diu'],parts:'Raíz',harv:[9,10,3],flor:[6,7,8,9],
hab:'Prados secos, márgenes de caminos y pastos, sobre todo en el interior y la montaña media.',
keys:['Mata de 30–60 cm, leñosa en la base, con ESPINAS fuertes en las ramas','Hojas pequeñas de 1–3 folíolos dentados, algo pegajosas','Flores ROSA en forma de mariposa (como las del guisante), solas o de dos en dos','Raíz larga y leñosa, muy dura, difícil de arrancar («ruca» del arado)'],
conf:'La aliaga (Genista scorpius) también es espinosa y de flor en mariposa, pero sus flores son AMARILLAS; no es la misma planta. La Ononis natrix tiene flores amarillas y es pegajosa. No hay confusiones tóxicas habituales.',
rec:'Raíz en otoño o a finales de invierno; lávala y trocéala en fresco: seca es durísima.',
prep:'Decocción de la raíz.',
uses:'Aumentar la orina para lavar las vías urinarias en molestias leves.',
cult:'No se cultiva.',
cul:'Su raíz frenaba los arados: de ahí nombres como «detiene-bueyes».',
prec:'A partir de 12 años. Con mucha agua. NO con hinchazones por problemas de corazón o riñón. Si dura más de 1 semana o empeora, al médico. No en embarazo ni lactancia (no hay datos de seguridad).',
prob:['liquidos'],ci:{nin:'x',cor:'x',ren:'x',emb:'x',lact:'x'},
tr:{porte:['arbusto'],flor:['rosa'],umb:['no'],hoja:['compuesta','entera'],olor:['no'],cuad:['no'],def:['espinas'],hab:['seco','ruderal']}},
{id:'herniaria',ca:'Herniària, trencapedra',es:'Herniaria, quebrantapiedras',sci:'Herniaria glabra',fam:'Cariofiláceas',col:'#e4ecd4',risk:2,tags:['diu'],parts:'Planta entera florida',harv:[6,7,8],flor:[5,6,7,8,9],
hab:'Suelos arenosos y pisoteados, caminos, eras y bordes de campos.',
keys:['Mata RASTRERA que forma alfombras planas verde claro','Tallos finos, muy ramificados, pegados al suelo','Hojas diminutas (2–5 mm), ovaladas, opuestas, SIN látex','Florecillas verdes diminutas en grupitos en las axilas'],
conf:'PELIGRO: las lechetreznas rastreras (Euphorbia prostrata, E. maculata), tóxicas e irritantes, forman alfombras parecidas en los mismos caminos. Rompe un tallo: si sale LÁTEX blanco, es una lechetrezna. Sus hojas suelen tener una mancha rojiza y los tallos son rojizos.',
rec:'Planta entera en flor, de lugares limpios (no caminos de perros ni cunetas). Lávala bien y sécala.',
prep:'Infusión.',
uses:'Uso tradicional para aumentar la orina en molestias urinarias leves.',
cult:'No se cultiva.',
cul:'Su nombre catalán, «trencapedra», viene de su uso antiguo para las «piedras» del riñón.',
prec:'Solo adultos. Bebe agua abundante. NO con hinchazones por problemas de corazón o riñón. No en embarazo ni lactancia. Las piedras del riñón no se tratan con plantas: al médico.',
prob:['liquidos'],ci:{nin:'x',ado:'x',cor:'x',ren:'x',emb:'x',lact:'x'},
tr:{porte:['hierba'],flor:['verde'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['seco','ruderal']}}
);
window.PACKS.push({n:30,fecha:'2026-12-11 14:00',titulo:'Para lavar las vías urinarias',ids:['gram','gavo','herniaria'],nota:'Grama, gatuña y herniaria para orinar más en molestias urinarias leves, siempre con mucha agua. Ojo: las lechetreznas rastreras (con látex) se parecen a la herniaria.'});

window.REM['gram']={
resumen:'Aumentar la orina para lavar las vías urinarias en molestias leves.',
dosis:{adulto:'Infusión o decocción: 3–5 g de rizoma troceado (1 cucharada) en 150 ml, hasta 3 veces al día, con 2 litros de agua al día.',max:'3 tazas al día.',ninos:'Solo adultos.',duracion:'Máximo 2 semanas. Fiebre, sangre en la orina o dolor: al médico.',inter:'NO con hinchazones por problemas de corazón o riñón.'},
recetas:[
{t:'Decocción de grama',para:'Molestias urinarias leves',ing:['1 cucharada de rizoma troceado','150 ml de agua'],pasos:['Hierve el rizoma 5 minutos.','Deja reposar 10 minutos y cuela.','Tómala por la mañana y a mediodía, no por la noche.'],consejo:'Bebe además agua abundante durante el día.',conserva:'En nevera, 1 día.'},
{t:'Rizoma limpio y seco',para:'Preparar la planta',ing:['Rizomas frescos'],pasos:['Lávalos bien con cepillo.','Quita las raicillas y córtalos en trocitos de 1 cm.','Sécalos a la sombra hasta que crujan.'],consejo:'Solo de huertos sin herbicidas.',conserva:'1 año en tarro.'},
{t:'Señales de alarma urinarias',para:'Saber cuándo ir al médico',ing:['—'],pasos:['Fiebre o dolor en la espalda, por encima de la cintura.','Sangre en la orina.','En hombres, en embarazadas y en niños, cualquier molestia urinaria.'],consejo:'Una infección de orina no se cura con infusiones.',conserva:'—'}
],
sobre:{hay:'No se han descrito intoxicaciones; puede dar alergia en personas sensibles a las gramíneas.',sintomas:'Picor, ronchas; orinar mucho.',consecuencias:'Leves.',hacer:['Suspende.','Si hay ahogo o hinchazón de cara: 112.','Ante cualquier duda: 91 562 04 20.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre rizoma de grama (Agropyron repens): uso tradicional para aumentar la orina en molestias urinarias leves, en adultos y con mucha agua.'};

window.REM['gavo']={
resumen:'Aumentar la orina para lavar las vías urinarias en molestias leves.',
dosis:{adulto:'Decocción: 2–3 g de raíz troceada (1 cucharadita colmada) en 150 ml, hasta 3 veces al día, con mucha agua durante el día.',max:'3 tazas al día.',ninos:'Solo a partir de 12 años.',duracion:'Si dura más de 1 semana o empeora, al médico.',inter:'NO con hinchazones por problemas de corazón o riñón.'},
recetas:[
{t:'Decocción de gatuña',para:'Molestias urinarias leves',ing:['1 cucharadita colmada de raíz troceada','150 ml de agua'],pasos:['Pon la raíz en agua fría y lleva a ebullición.','Hierve 10 minutos y cuela.','Tómala por la mañana y a mediodía.'],consejo:'Bebe 1,5–2 litros de agua al día.',conserva:'En nevera, 1 día.'},
{t:'Infusión urinaria combinada',para:'Molestias urinarias leves',ing:['1 cucharadita de raíz de gatuña','1 cucharadita de hoja de abedul','250 ml de agua'],pasos:['Hierve la gatuña 10 minutos.','Apaga, añade el abedul y tapa 10 minutos.','Cuela y tómala por la mañana.'],consejo:'A partir de 12 años; máximo 1 semana.',conserva:'Recién hecha.'},
{t:'Cómo trocear la raíz',para:'Preparar la planta',ing:['Raíz fresca'],pasos:['Lávala recién arrancada.','Córtala en rodajas finas con tijeras de podar en fresco.','Sécala a la sombra.'],consejo:'Seca es tan dura que no se puede cortar.',conserva:'1 año.'}
],
sobre:{hay:'No se han descrito intoxicaciones.',sintomas:'En exceso, molestias digestivas y orinar mucho.',consecuencias:'Leves.',hacer:['Suspende.','Bebe agua.','Ante cualquier duda: 91 562 04 20.','Si hay dificultad para respirar, hinchazón de cara o mucha afectación: 112.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre raíz de gatuña: uso tradicional para aumentar la orina en molestias urinarias leves; a partir de 12 años, con mucho líquido; consultar si dura más de 1 semana.'};

window.REM['herniaria']={
resumen:'Uso tradicional para aumentar la orina en molestias urinarias leves.',
dosis:{adulto:'Infusión: 1,5 g de planta seca (1 cucharadita) en 150 ml, hasta 2 veces al día, con agua abundante.',max:'2 tazas al día.',ninos:'Solo adultos.',duracion:'Si dura más de 2 semanas, al médico. Fiebre, sangre en la orina o dolor de riñón: al médico.',inter:'NO con hinchazones por problemas de corazón o riñón.'},
recetas:[
{t:'Infusión de herniaria',para:'Molestias urinarias leves',ing:['1 cucharadita de herniaria seca','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala por la mañana.'],consejo:'Bebe agua abundante durante el día.',conserva:'Recién hecha.'},
{t:'Prueba del látex',para:'Comprobar que no es una lechetrezna',ing:['Un tallito de la planta'],pasos:['Rómpelo con cuidado.','Si sale gota BLANCA de látex, es una lechetrezna: tírala y lávate las manos.','La herniaria no suelta látex.'],consejo:'No te toques los ojos con látex en los dedos.',conserva:'—'},
{t:'Piedras del riñón: qué hacer',para:'Cólico o piedras',ing:['—'],pasos:['Dolor muy fuerte en un costado que baja hacia la ingle: urgencias.','Con fiebre: urgencias YA.','Para prevenir: bebe agua abundante y sigue la dieta que te indique el médico.'],consejo:'Las plantas no deshacen piedras.',conserva:'—'}
],
sobre:{hay:'No se han descrito intoxicaciones con dosis normales; tiene saponinas que en exceso irritan el estómago. El riesgo es confundirla con lechetreznas.',sintomas:'Herniaria: náuseas. Lechetrezna: ardor de boca, vómitos, diarrea; en la piel u ojos, quemaduras.',consecuencias:'Leves o moderadas.',hacer:['Si alguien tomó lechetrezna o le entró látex en el ojo: lava con mucha agua y llama al 91 562 04 20.','Si hay mucha afectación: 112.','Suspende.'],frenar:'Lavado; tratamiento de los síntomas.'},
fuente:'Según la monografía de la EMA (HMPC, 2020) sobre herniaria: uso tradicional para aumentar la orina en molestias urinarias leves; 1,5–3 g por taza, 3–5 veces al día (máximo 10 g); solo adultos; no si hay que beber poco líquido. Aquí se usa una dosis más baja.'};

/* ===== Pack 31: heura, serpol, hisop (tos) ===== */
window.NEWPL.push(
{id:'heura',ca:'Heura',es:'Hiedra',sci:'Hedera helix',fam:'Araliáceas',col:'#dce8d0',risk:3,tags:['resp'],parts:'Hoja (SOLO jarabes y extractos de farmacia)',harv:[],flor:[9,10,11],
hab:'Bosques, muros, troncos y rocas de toda Cataluña; muy plantada en jardines.',
keys:['Trepadora leñosa perenne que se agarra con RAICILLAS a muros y troncos','Hojas jóvenes con 3–5 lóbulos angulosos y nervios claros; en las ramas con flor, hojas enteras, ovaladas','Flores verde amarillentas en bolas (umbelas) en otoño','Bayas negras en bolas en invierno y primavera: TÓXICAS'],
conf:'Sus bayas negras son TÓXICAS. La nueza (Bryonia dioica), también tóxica, trepa con zarcillos (no raicillas), tiene hojas ásperas de 5 lóbulos y bayas rojas. Las hojas frescas de hiedra irritan la piel en personas sensibles.',
rec:'NO se prepara en casa: las hojas frescas irritan y la dosis útil depende de extractos estandarizados.',
prep:'Jarabes, gotas o comprimidos de farmacia.',
uses:'Tos con mucosidad (ayuda a expulsar las flemas).',
cult:'Sombra o sol; muy resistente. Cuidado con niños y mascotas por las bayas.',
cul:'Símbolo de fidelidad y de Baco: las coronas de hiedra acompañaban al dios del vino.',
prec:'Solo preparados de farmacia. NUNCA en menores de 2 años. De 2 a 4 años, solo si el médico ha visto la tos. Si hay ahogo, fiebre o flemas con pus, o la tos dura más de 1 semana, al médico. Las bayas, fuera del alcance de los niños. No en embarazo ni lactancia (no hay datos de seguridad). Con gastritis o úlcera de estómago, consulta antes.',
prob:['tos'],ci:{nin:'p',emb:'x',lact:'x',refl:'p'},
tr:{porte:['arbusto'],flor:['verde','amarilla'],umb:['si'],hoja:['lobulada','entera'],olor:['no'],cuad:['no'],def:['no'],hab:['bosque','ruderal']}},
{id:'serpol',ca:'Serpoll, farigola de muntanya',es:'Serpol',sci:'Thymus serpyllum, T. praecox y afines',fam:'Lamiáceas',col:'#ecd6ec',risk:1,tags:['resp','coc'],parts:'Sumidades floridas',harv:[6,7,8],flor:[6,7,8],
hab:'Pastos y roquedos de montaña del Pirineo y Prepirineo, formando cojines rastreros.',
keys:['Mata RASTRERA que forma alfombras, con tallos que enraízan','Tallos finos, peludos en dos caras o alrededor','Hojas pequeñas, ovaladas, planas (no enrolladas), opuestas','Flores rosa púrpura en cabezuelas en la punta de los tallos; olor a tomillo suave'],
conf:'El tomillo común (farigola, Thymus vulgaris) es una mata ERGUIDA de hojas estrechas enrolladas y flor blanquecina; se usa igual. OJO: en los mismos pastos del Pirineo crece el Teucrium pyrenaicum, también rastrero, del género que daña el hígado (ver te de muntanya). Tiene hojas redondeadas con el borde festoneado, flores blanco crema y lila sin labio de arriba, y NO huele a tomillo. Estruja siempre una ramita: si no huele a tomillo, no es serpol.',
rec:'Corta las puntas floridas con tijeras, sin arrancar el cojín; sécalas a la sombra.',
prep:'Infusión; jarabe.',
uses:'Tos con mucosidad del resfriado.',
cult:'Sol, suelo pobre y bien drenado; ideal entre las piedras de un camino.',
cul:'Los pastores lo usaban para aromatizar el queso y la carne de cordero.',
prec:'A partir de 12 años. No con alergia a las labiadas. Puede dar molestias de estómago. Si la tos dura más de 1 semana o hay fiebre alta, ahogo o flemas con sangre, al médico. Nunca el aceite esencial por boca.',
prob:['tos','resfriado'],ci:{nin:'x',emb:'p',lact:'p',lab:'x'},
tr:{porte:['hierba','arbusto'],flor:['rosa','lila'],umb:['no'],hoja:['entera'],olor:['si'],cuad:['si'],def:['no'],hab:['seco']}},
{id:'hisop',ca:'Hisop',es:'Hisopo',sci:'Hyssopus officinalis',fam:'Lamiáceas',col:'#d8dcf2',risk:2,tags:['resp'],parts:'Sumidades floridas',harv:[7,8],flor:[7,8,9],
hab:'Roquedos y pastos secos calizos de montaña (Prepirineo); también cultivado en huertos y jardines.',
keys:['Mata de 20–60 cm, leñosa en la base','Tallos cuadrados; hojas estrechas, lineales, opuestas, enteras','Flores AZUL VIOLETA en espigas que miran hacia un lado','Olor fuerte, entre alcanfor y menta'],
conf:'Se parece al espliego (espígol), de flores en espigas con largo rabo sin hojas, y a la ajedrea (sajolida), de flores blanquecinas. Ninguno es tóxico, pero tienen usos distintos.',
rec:'Puntas floridas en verano, de plantas bien identificadas; sécalas a la sombra.',
prep:'Infusión suave; gárgaras.',
uses:'Uso tradicional para la tos con flemas y el catarro; gárgaras para la garganta.',
cult:'Sol pleno y suelo calizo y seco; atrae abejas.',
cul:'Es una de las plantas del licor Chartreuse.',
prec:'No hay monografía europea: uso tradicional con prudencia. Su aceite esencial puede causar CONVULSIONES: nunca por boca. Solo adultos, como máximo 2 tazas al día y 1 semana. NO en embarazo, lactancia ni con epilepsia. No con alergia a las labiadas.',
prob:['tos','resfriado','garganta'],ci:{emb:'x',lact:'x',nin:'x',ado:'x',epi:'x',lab:'x'},
tr:{porte:['arbusto'],flor:['lila'],umb:['no'],hoja:['lineal','entera'],olor:['si'],cuad:['si'],def:['no'],hab:['seco','cultivada']}}
);
window.PACKS.push({n:31,fecha:'2026-12-11 14:20',titulo:'Para la tos con flemas',ids:['heura','serpol','hisop'],nota:'Hiedra (solo jarabe de farmacia), serpol de la montaña e hisopo con prudencia. Ojo: las bayas de la hiedra son tóxicas, y el aceite de hisopo puede dar convulsiones.'});

window.REM['heura']={
resumen:'Tos con mucosidad. Solo preparados de farmacia.',
dosis:{adulto:'Jarabe, gotas o comprimidos de extracto de hoja de hiedra según el prospecto.',max:'La del prospecto.',ninos:'NUNCA en menores de 2 años. De 2 a 4 años, solo si el médico ha visto la tos. Desde los 4 años, la dosis infantil del prospecto.',duracion:'Si dura más de 1 semana o empeora, al médico.',inter:'Con gastritis o úlcera de estómago, consulta antes. No la mezcles con jarabes que cortan la tos sin consejo médico. No prepares la planta en casa.'},
recetas:[
{t:'Cómo tomar el jarabe',para:'Tos con flemas',ing:['Jarabe de hiedra de farmacia'],pasos:['Usa la cuchara o jeringa dosificadora del envase.','Respeta la dosis según la edad.','Bebe agua abundante: ayuda a soltar las flemas.'],consejo:'No lo combines con jarabes que cortan la tos.',conserva:'Según el envase.'},
{t:'Vahos de agua caliente',para:'Congestión',ing:['Agua caliente','Una toalla'],pasos:['Pon agua caliente (no hirviendo) en un bol.','Respira el vapor tapado con la toalla 5–10 minutos.','Hazlo 2 veces al día.'],consejo:'No en niños pequeños: riesgo de quemaduras. No añadas aceites esenciales.',conserva:'—'},
{t:'Señales de alarma de la tos',para:'Saber cuándo ir al médico',ing:['—'],pasos:['Ahogo, pitos o dolor en el pecho.','Fiebre alta o flemas con pus o sangre.','Tos de más de 3 semanas, o en bebés.'],consejo:'En bebés con tos, siempre al pediatra.',conserva:'—'}
],
sobre:{hay:'Las BAYAS son tóxicas (saponinas); las hojas frescas irritan la piel. El jarabe puede dar molestias digestivas.',sintomas:'Bayas: vómitos, diarrea, dolor de barriga; en niños, en cantidad, agitación. Hojas: rojez, picor, ampollas en la piel.',consecuencias:'Normalmente moderadas; los niños se deshidratan rápido.',hacer:['Si un niño comió bayas: llama al 91 562 04 20 y di cuántas.','Si hay vómitos o diarrea intensos: 112.','Piel irritada: lava con agua y jabón.'],frenar:'Sueros y tratamiento de los síntomas.'},
fuente:'Según la monografía de la EMA (HMPC) sobre hoja de hiedra: extractos como expectorantes en la tos con flemas; contraindicada en menores de 2 años; consultar si dura más de 1 semana.'};

window.REM['serpol']={
resumen:'Tos con mucosidad del resfriado.',
dosis:{adulto:'Infusión: 1–2 g de planta seca (1 cucharadita) en 150 ml, hasta 3 veces al día.',max:'3 tazas al día.',ninos:'Solo a partir de 12 años.',duracion:'Si dura más de 1 semana o empeora, al médico.',inter:'No con alergia a las labiadas (tomillo, romero, menta…).'},
recetas:[
{t:'Infusión de serpol',para:'Tos con flemas',ing:['1 cucharadita de serpol seco','150 ml de agua','Miel'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos (tapada, no se escapa el aroma).','Cuela, añade miel (nunca a menores de 1 año) y tómala caliente.'],consejo:'Bebe además mucha agua para soltar las flemas.',conserva:'Recién hecha.'},
{t:'Jarabe casero de serpol',para:'Tos (a partir de 12 años)',ing:['2 cucharadas de serpol seco','250 ml de agua','250 g de miel'],pasos:['Prepara una infusión concentrada: tapa 15 minutos y cuela.','Templa (no caliente) y mezcla con la miel.','Toma 1 cucharada 3 veces al día.'],consejo:'Etiqueta el frasco con la fecha.',conserva:'2 semanas en nevera.'},
{t:'Cordero con serpol',para:'Cocina',ing:['Costillas de cordero','Ramitas de serpol','Aceite, sal, ajo'],pasos:['Unta las costillas con aceite, ajo y sal.','Pon ramitas de serpol por encima.','Ásalas a la brasa o al horno.'],consejo:'El aroma es más suave que el del tomillo.',conserva:'2 días en nevera.'}
],
sobre:{hay:'La planta no da intoxicaciones en dosis normales; el aceite esencial sí puede ser tóxico.',sintomas:'Infusión en exceso: molestias de estómago. Aceite: vómitos, somnolencia, convulsiones.',consecuencias:'Leves con la planta; graves con el aceite.',hacer:['Si alguien tomó aceite esencial: 91 562 04 20.','Si hay convulsiones o somnolencia intensa: 112.','Con la infusión, suspende.'],frenar:'Hospital si fue aceite.'},
fuente:'No hay monografía de la EMA para el serpol: la del tomillo es solo para Thymus vulgaris y T. zygis. Se usa como el tomillo por tradición; dosis prudentes, a partir de 12 años.'};

window.REM['hisop']={
resumen:'Uso tradicional para la tos con flemas y el catarro; gárgaras para la garganta.',
dosis:{adulto:'Infusión: 1–2 g de planta seca (1 cucharadita rasa) en 150 ml, tapada 10 minutos.',max:'2 tazas al día.',ninos:'Solo adultos.',duracion:'Máximo 1 semana. Tos de más de 1 semana, fiebre alta o ahogo: al médico.',inter:'NUNCA el aceite esencial por boca. NO con epilepsia, embarazo ni lactancia.'},
recetas:[
{t:'Infusión suave de hisopo',para:'Tos con flemas (adultos)',ing:['1 cucharadita rasa de hisopo seco','150 ml de agua','Miel'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Añade miel y tómala caliente; máximo 2 al día.'],consejo:'No la hagas más cargada: más no es mejor.',conserva:'Recién hecha.'},
{t:'Gárgaras de hisopo',para:'Garganta irritada',ing:['1 cucharadita de hisopo','200 ml de agua','Una pizca de sal'],pasos:['Prepara la infusión y deja templar.','Añade la sal.','Haz gárgaras 3 veces al día y escupe.'],consejo:'Gárgaras: no se traga.',conserva:'Recién hecho.'},
{t:'Hisopo en el huerto',para:'Atraer abejas',ing:['Planta de hisopo'],pasos:['Plántalo a pleno sol en suelo seco.','Pódalo tras la floración.','Las abejas visitan sus flores azules todo el verano.'],consejo:'Etiquétalo para no confundirlo.',conserva:'—'}
],
sobre:{hay:'Sí con el aceite esencial: su pinocanfona puede provocar convulsiones, incluso con pocas gotas en niños. La infusión suave en dosis normales es poco tóxica.',sintomas:'Aceite: náuseas, temblores, convulsiones, pérdida de conciencia.',consecuencias:'Convulsiones graves con el aceite.',hacer:['Si alguien tomó aceite esencial: 112 YA.','Llama al 91 562 04 20.','No provoques el vómito.'],frenar:'Hospital (control de convulsiones).'},
fuente:'No hay monografía de la EMA para el hisopo; la Comisión E alemana no lo avala. Uso tradicional con dosis prudentes. Su aceite esencial ha causado convulsiones.'};

/* ===== Pack 32: melilot, salicaria, freixe ===== */
window.NEWPL.push(
{id:'melilot',ca:'Melilot, almegó',es:'Meliloto',sci:'Melilotus officinalis',fam:'Leguminosas',col:'#f6eeb0',risk:2,tags:['cor','piel'],parts:'Parte aérea florida, bien seca',harv:[6,7,8],flor:[6,7,8,9],
hab:'Márgenes de caminos, solares, cunetas y campos abandonados de toda Cataluña.',
keys:['Hierba de 40–120 cm, muy ramificada','Hojas de 3 folíolos alargados y dentados, como un trébol estirado','Racimos largos y finos de florecillas AMARILLAS en mariposa, colgantes','Seca, huele a heno recién cortado (cumarina)'],
conf:'El meliloto blanco (M. albus) es igual pero de flor blanca. La lupulina (Medicago lupulina) es rastrera, con flores en bolitas. PELIGRO: el meliloto mal secado o enmohecido forma dicumarol, un anticoagulante que provoca hemorragias: tira la planta si huele a moho o está ennegrecida.',
rec:'Corta las sumidades en flor en tiempo seco; sécalas rápido en capa fina, con aire. Si se enmohece, tírala.',
prep:'Infusión; compresas por fuera.',
uses:'Piernas pesadas por mala circulación leve; por fuera, inflamación leve de la piel.',
cult:'No se cultiva para uso doméstico; es buena planta melífera.',
cul:'Su olor a heno se usaba para perfumar la ropa y el tabaco.',
prec:'Solo adultos. NO con anticoagulantes ni problemas de hígado (la cumarina en dosis altas daña el hígado). No en embarazo ni lactancia. Con problemas de corazón o riñón, consulta. Si una pierna se hincha de golpe: al médico YA. Nunca planta enmohecida.',
prob:['piel'],ci:{antic:'x',hig:'x',nin:'x',ado:'x',emb:'x',lact:'x',cor:'p',ren:'p'},
tr:{porte:['hierba'],flor:['amarilla','blanca'],umb:['no'],hoja:['compuesta'],olor:['si'],cuad:['no'],def:['no'],hab:['ruderal']}},
{id:'salicaria',ca:'Salicària, herba de les set sagnies',es:'Salicaria, arroyuela',sci:'Lythrum salicaria',fam:'Litráceas',col:'#ecd2ea',risk:1,tags:['dig'],parts:'Sumidades floridas',harv:[7,8],flor:[6,7,8,9],
hab:'Orillas de ríos, acequias, balsas y prados húmedos.',
keys:['Hierba de 50–150 cm, de tallo CUADRANGULAR o de 6 aristas','Hojas lanceoladas, sin rabillo, opuestas o en grupos de 3','Espigas largas de flores ROSA PÚRPURA de 6 pétalos arrugados, en anillos','Siempre con los pies en el agua o en suelo encharcado'],
conf:'PELIGRO: la dedalera (Digitalis purpurea), MORTAL, también tiene una espiga larga púrpura, pero con flores en DEDAL colgantes hacia un lado, y crece en claros de bosque ácidos, no en el agua. La adelfilla (Epilobium) tiene 4 pétalos. Además, la dedalera tiene hojas ALTERNAS, anchas, aterciopeladas y con rabillo; la salicaria, estrechas, sin rabillo y opuestas o de 3 en 3.',
rec:'Sumidades en flor, de aguas limpias; sécalas a la sombra.',
prep:'Infusión.',
uses:'Uso popular para la diarrea leve (astringente).',
cult:'Orilla de estanque o suelo encharcado; muy decorativa.',
cul:'En América del Norte es una invasora que se intenta controlar.',
prec:'No hay monografía europea: uso popular con dosis prudentes. Solo adultos. Diarrea de más de 3 días, con fiebre o sangre: al médico. No en embarazo ni lactancia (no hay datos de seguridad).',
prob:['diarrea'],ci:{nin:'x',emb:'x',lact:'x',ado:'x'},
tr:{porte:['hierba'],flor:['rosa','lila'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['si'],def:['no'],hab:['humedo']}},
{id:'freixe',ca:'Freixe',es:'Fresno',sci:'Fraxinus angustifolia, F. excelsior',fam:'Oleáceas',col:'#e4ecd8',risk:1,tags:['diu'],parts:'Hojas',harv:[5,6,7],flor:[2,3,4],
hab:'Riberas, fondos de valle húmedos y márgenes de prados (F. angustifolia en el llano; F. excelsior en la montaña).',
keys:['Árbol de corteza gris, de 10–25 m','Hojas OPUESTAS, compuestas de 7–13 folíolos estrechos y dentados','Yemas de invierno negras (F. excelsior) o pardas (F. angustifolia)','Frutos con un ala alargada, en racimos colgantes (sàmares)'],
conf:'El saúco (saüc) también tiene hojas opuestas compuestas, pero es un arbusto de olor desagradable, con folíolos anchos, médula blanca y flores blancas en platos; sus partes verdes y frutos crudos son tóxicos. El nogal y el ailanto tienen hojas ALTERNAS.',
rec:'Hojas jóvenes sanas a finales de primavera; sécalas a la sombra.',
prep:'Infusión.',
uses:'Dolores articulares leves; aumentar la orina en molestias urinarias leves.',
cult:'Árbol de ribera; necesita suelo fresco.',
cul:'Con su madera, flexible y fuerte, se hacían mangos de herramientas y horcas.',
prec:'Solo adultos. NO con hinchazones por problemas de corazón o riñón. Dolor articular con hinchazón, rojez o fiebre: al médico. No en embarazo ni lactancia (no hay datos de seguridad).',
prob:['liquidos','musculos'],ci:{nin:'x',ado:'x',cor:'x',ren:'x',emb:'x',lact:'x'},
tr:{porte:['arbol'],flor:['verde','ninguna'],umb:['no'],hoja:['compuesta'],olor:['no'],cuad:['no'],def:['no'],hab:['humedo','bosque']}}
);
window.PACKS.push({n:32,fecha:'2026-12-11 14:40',titulo:'Circulación, ribera y articulaciones',ids:['melilot','salicaria','freixe'],nota:'Meliloto para las piernas pesadas, salicaria de las orillas y hoja de fresno para las articulaciones. Ojo: el meliloto enmohecido es peligroso, y la dedalera se parece de lejos a la salicaria.'});

window.REM['melilot']={
resumen:'Piernas pesadas por mala circulación leve; por fuera, inflamación leve de la piel.',
dosis:{adulto:'Infusión: 1 g de planta seca (1 cucharadita rasa) en 150 ml, 2 veces al día (máximo 2,4 g al día). Por fuera: compresas con la misma infusión.',max:'2 tazas al día.',ninos:'Solo adultos.',duracion:'Piernas: si en 2 semanas no mejora, al médico. Piel: si en 1 semana no mejora, al médico.',inter:'NO con anticoagulantes ni con enfermedad del hígado. Nunca planta enmohecida. Si una pierna se hincha de golpe, se pone roja y caliente o duele: al médico YA (puede ser un trombo). Con problemas de corazón o de riñón, consulta.'},
recetas:[
{t:'Infusión de meliloto',para:'Piernas pesadas',ing:['1 cucharadita rasa de meliloto seco','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala 2 veces al día.'],consejo:'Camina a diario y pon las piernas en alto.',conserva:'Recién hecha.'},
{t:'Compresas para la piel',para:'Piel irritada leve',ing:['2 cucharadas de meliloto seco','250 ml de agua'],pasos:['Prepara la infusión y deja enfriar.','Moja una gasa y aplícala 10 minutos.','Repite 2 veces al día.'],consejo:'No sobre heridas abiertas.',conserva:'En nevera, 1 día.'},
{t:'Cómo secarlo bien',para:'Evitar el moho',ing:['Ramas floridas'],pasos:['Córtalas en tiempo seco, nunca con rocío.','Extiéndelas en capa fina en un lugar aireado a la sombra.','Guárdalas solo cuando crujan; si huelen a moho, tíralas.'],consejo:'El moho lo convierte en un anticoagulante peligroso.',conserva:'6 meses en tarro hermético.'}
],
sobre:{hay:'Sí: en dosis altas la cumarina puede dañar el hígado, y el meliloto enmohecido (dicumarol) provoca hemorragias.',sintomas:'Dolor de cabeza, náuseas; piel amarilla (hígado); moratones, sangrado de encías o nariz (dicumarol).',consecuencias:'Daño de hígado o hemorragias.',hacer:['Si hay sangrados o moratones sin golpe: 112.','Llama al 91 562 04 20.','Suspende y consulta al médico.'],frenar:'Hospital: hay antídoto (vitamina K) para el dicumarol.'},
fuente:'Según la monografía de la EMA (HMPC) sobre meliloto: 1–1,2 g por taza, 2 veces al día, para piernas pesadas por problemas leves de circulación; en la piel, para la inflamación leve; solo adultos.'};

window.REM['salicaria']={
resumen:'Uso popular para la diarrea leve.',
dosis:{adulto:'Infusión: 1,5–2 g de sumidades secas (1 cucharadita colmada) en 150 ml, hasta 3 veces al día.',max:'3 tazas al día.',ninos:'Solo adultos.',duracion:'Diarrea: si dura más de 3 días, al médico.',inter:'Taninos: separa 2 horas de otros medicamentos y del hierro.'},
recetas:[
{t:'Infusión de salicaria',para:'Diarrea leve',ing:['1 cucharadita colmada de salicaria seca','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala a sorbos, hasta 3 al día.'],consejo:'Bebe además mucha agua o suero oral.',conserva:'Recién hecha.'},
{t:'Suero oral casero',para:'Diarrea',ing:['1 litro de agua','6 cucharaditas rasas de azúcar','1/2 cucharadita rasa de sal'],pasos:['Disuelve el azúcar y la sal en el agua.','Bebe a sorbos frecuentes.','Prepara uno nuevo cada día.'],consejo:'En bebés y niños, mejor el suero de farmacia y consultar al pediatra.',conserva:'24 h en nevera.'},
{t:'Dieta astringente',para:'Diarrea',ing:['Arroz blanco','Manzana rallada o al horno','Pollo o pescado a la plancha'],pasos:['Come poco y a menudo.','Evita leche, grasas y fritos unos días.','Vuelve poco a poco a la dieta normal.'],consejo:'Diarrea con sangre o fiebre alta: al médico.',conserva:'—'}
],
sobre:{hay:'No se han descrito intoxicaciones. El riesgo es confundirla con la dedalera.',sintomas:'Dedalera: vómitos, visión amarilla, pulso muy lento o irregular.',consecuencias:'Dedalera: puede ser MORTAL.',hacer:['Si tras tomar «salicaria» hay vómitos o pulso raro: 112 YA.','Llama al 91 562 04 20.','Lleva la planta.'],frenar:'Hospital (hay antídoto para la dedalera).'},
fuente:'No hay monografía de la EMA para la salicaria (sí está en la Farmacopea Europea). Uso popular como astringente; dosis prudentes.'};

window.REM['freixe']={
resumen:'Dolores articulares leves; aumentar la orina en molestias urinarias leves.',
dosis:{adulto:'Infusión: 2–3 g de hoja seca (1 cucharada) en 150 ml, hasta 3 veces al día, con agua abundante.',max:'3 tazas al día.',ninos:'Solo adultos.',duracion:'Dolor articular: si no mejora en 1–2 semanas, consulta. Urinario: máximo 2 semanas.',inter:'NO con hinchazones por problemas de corazón o riñón.'},
recetas:[
{t:'Infusión de hoja de fresno',para:'Dolor articular leve',ing:['1 cucharada de hoja seca','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala hasta 3 veces al día.'],consejo:'Acompáñala de movimiento suave y calor local.',conserva:'Recién hecha.'},
{t:'Infusión urinaria',para:'Molestias urinarias leves',ing:['1 cucharadita de hoja de fresno','1 cucharadita de hoja de abedul','250 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala por la mañana.'],consejo:'Bebe 1,5–2 litros de agua al día.',conserva:'Recién hecha.'},
{t:'Señales de alarma articulares',para:'Saber cuándo ir al médico',ing:['—'],pasos:['Articulación roja, caliente e hinchada.','Dolor con fiebre.','Dolor que no deja dormir o que dura semanas.'],consejo:'Puede ser gota o una infección: no esperes.',conserva:'—'}
],
sobre:{hay:'No se han descrito intoxicaciones.',sintomas:'Molestias digestivas leves.',consecuencias:'Leves.',hacer:['Suspende.','Ante cualquier duda: 91 562 04 20.','Si hay mucha afectación: 112.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre hoja de fresno: uso tradicional para dolores articulares leves y para aumentar la orina en molestias urinarias leves.'};

/* ===== Pack 33: frangula, fenigrec, celidonia ===== */
window.NEWPL.push(
{id:'frangula',ca:'Frangula, arraclà',es:'Frángula, arraclán',sci:'Frangula alnus (Rhamnus frangula)',fam:'Ramnáceas',col:'#e8dccc',risk:3,tags:['dig'],parts:'Corteza envejecida al menos 1 año (mejor de farmacia)',harv:[],flor:[5,6,7],
hab:'Bosques de ribera, sotos húmedos y bordes de bosque en suelos ácidos, sobre todo en el norte de Cataluña.',
keys:['Arbusto de 2–5 m, SIN espinas','Hojas ALTERNAS, ovaladas, de borde ENTERO, con 7–9 pares de nervios curvados y paralelos','Corteza gris oscura con rayitas blancas (lenticelas); raspada, AMARILLA por dentro','Flores verdosas diminutas y frutos que pasan de verde a rojo y a negro a la vez en la misma rama'],
conf:'El sanguino (Cornus sanguinea) tiene nervios curvados parecidos, pero hojas OPUESTAS. El espino cerval (Rhamnus cathartica) tiene ESPINAS, hojas dentadas y es un purgante aún más violento. Sus frutos son tóxicos: no confundirlos con bayas comestibles.',
rec:'NO recomendada en casa: la corteza FRESCA provoca vómitos y diarrea violentos; solo se puede usar tras envejecerla al menos un año (o calentarla). Compra preparados de farmacia estandarizados.',
prep:'Preparado de farmacia o tisana de farmacia, por la noche.',
uses:'Estreñimiento ocasional, uso corto.',
cult:'No se cultiva para uso doméstico.',
cul:'Su carbón, muy fino, se usaba para fabricar pólvora.',
prec:'Laxante estimulante: máximo 1 semana. NO en menores de 12 años, embarazo ni lactancia. NO con obstrucción intestinal, apendicitis, enfermedad inflamatoria intestinal, dolor de barriga sin causa conocida ni deshidratación. Cuidado con diuréticos, corticoides y medicamentos del corazón (pérdida de potasio). Con enfermedad del riñón, consulta antes. Nunca corteza fresca ni frutos.',
prob:['estrenimiento'],ci:{emb:'x',lact:'x',nin:'x',diur:'p',cor:'p',med:'p',ren:'p'},
tr:{porte:['arbusto'],flor:['verde'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['humedo','bosque']}},
{id:'fenigrec',ca:'Fenigrec',es:'Fenogreco, alholva',sci:'Trigonella foenum-graecum',fam:'Leguminosas',col:'#f0e4c0',risk:2,tags:['dig','piel','coc'],parts:'Semillas (compradas)',harv:[],flor:[4,5,6],
hab:'Cultivada; a veces escapada en márgenes de campos. Las semillas se compran en herbolarios y tiendas de especias.',
keys:['Hierba anual de 20–50 cm, con olor fuerte a curry o arce','Hojas de 3 folíolos dentados, como un trébol','Flores blanco amarillentas, solitarias, en las axilas','Vaina larga y estrecha (hasta 10 cm) con pico; semillas ocres, angulosas, con un surco'],
conf:'Se compra la semilla: no hay confusiones habituales. Ojo con la ALERGIA: comparte alérgenos con el cacahuete, la soja y otras legumbres.',
rec:'Compra semilla para uso alimentario de buena calidad.',
prep:'Maceración en frío o infusión de semillas trituradas; cataplasma por fuera.',
uses:'Falta de apetito pasajera; por fuera, inflamaciones leves de la piel.',
cult:'Anual de primavera; siembra directa al sol.',
cul:'Es una especia del curry y en el antiguo Egipto se usaba en ungüentos.',
prec:'Solo adultos. NO en embarazo ni lactancia. NO si eres alérgico al cacahuete, la soja u otras legumbres. Diabéticos: puede bajar el azúcar, contrólalo. Puede dar olor a curry al sudor y a la orina (inofensivo). Con anticoagulantes, consulta.',
prob:['digestion','piel'],ci:{emb:'x',lact:'x',nin:'x',ado:'x',diab:'p',antic:'p'},
tr:{porte:['hierba'],flor:['blanca','amarilla'],umb:['no'],hoja:['compuesta'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada']}},
{id:'celidonia',ca:'Celidònia, herba de les berrugues',es:'Celidonia mayor, golondrinera',sci:'Chelidonium majus',fam:'Papaveráceas',col:'#f4e8b0',risk:3,tags:[],parts:'NINGUNA: ficha para reconocerla y NO usarla',harv:[],flor:[4,5,6,7,8,9],
hab:'Muros viejos, pies de pared, escombros, márgenes de caminos y sotos sombríos, cerca de pueblos.',
keys:['Hierba de 30–80 cm, frágil, de hojas verde azuladas','Hojas profundamente divididas en lóbulos redondeados','Flores AMARILLAS de 4 pétalos, en ramilletes pequeños','Al romperla sale un LÁTEX NARANJA que mancha la piel'],
conf:'La ficaria o celidonia menor (Ficaria verna), también tóxica, tiene hojas en corazón brillantes y flores amarillas de 8–12 pétalos, sin látex. La amapola de California (escolzia) tiene látex incoloro y hojas finísimas.',
rec:'NO se recolecta. Si la tocas, lávate las manos: el látex irrita.',
prep:'Ninguna en casa.',
uses:'Ninguno recomendado. Se usó contra las verrugas y para el hígado, pero puede causar HEPATITIS: la EMA no la aprueba para tomar.',
cult:'Crece sola en muros; si hay niños, mejor arrancarla con guantes.',
cul:'Su nombre viene de «golondrina»: se decía que florecía cuando llegaban y se marchitaba cuando se iban.',
prec:'NUNCA por boca: puede dañar el hígado (hepatitis). El látex irrita la piel y los ojos. Para verrugas, usa tratamientos de farmacia o ve al médico.',
prob:[],ci:{emb:'x',lact:'x',nin:'x',ado:'x',hig:'x'},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['dividida','lobulada'],olor:['no'],cuad:['no'],def:['no'],hab:['ruderal','bosque']}}
);
window.PACKS.push({n:33,fecha:'2026-12-11 15:05',titulo:'Tres plantas con riesgo: una de farmacia, una especia y una que no se toma',ids:['frangula','fenigrec','celidonia'],nota:'Frángula solo de farmacia y una semana como máximo; fenogreco para el apetito (ojo, alergia al cacahuete); y la celidonia, para reconocerla y NO tomarla: puede dañar el hígado.'});

window.REM['frangula']={
resumen:'Estreñimiento ocasional, uso corto, con preparados de farmacia.',
dosis:{adulto:'Preparado o tisana de farmacia según el prospecto (equivale a 10–30 mg de derivados hidroxiantracénicos), una vez al día por la noche. Toma la dosis más baja que funcione.',max:'Una toma al día; suele bastar 2–3 veces por semana.',ninos:'NO en menores de 12 años.',duracion:'Máximo 1 semana. Si no mejora, al médico.',inter:'Separa 2 h de otros medicamentos. Cuidado con diuréticos, corticoides, regaliz y medicamentos del corazón (pérdida de potasio).'},
recetas:[
{t:'Tisana de farmacia de frángula',para:'Estreñimiento ocasional',ing:['1 sobre de tisana de frángula de farmacia','150 ml de agua'],pasos:['Sigue exactamente el prospecto.','Tómala por la noche: actúa en 8–12 horas.','No repitas si ya has ido al baño.'],consejo:'La orina puede volverse amarilla o rojiza: es inofensivo.',conserva:'Según el envase.'},
{t:'Primero, lo suave',para:'Estreñimiento',ing:['Agua (1,5–2 litros al día)','Fruta, verdura y legumbres','Ciruelas pasas o kiwi','Ispágula o lino (fibra)'],pasos:['Aumenta la fibra y el agua unos días.','Camina cada día.','Ve al baño a la misma hora, sin prisas.'],consejo:'La fibra es más segura que los laxantes estimulantes.',conserva:'—'},
{t:'Señales de alarma',para:'Saber cuándo ir al médico',ing:['—'],pasos:['Sangre en las heces o heces negras.','Dolor de barriga fuerte, vómitos o barriga hinchada.','Cambio del ritmo intestinal que dura semanas, o pérdida de peso.'],consejo:'No tomes laxantes si hay dolor de barriga sin causa conocida.',conserva:'—'}
],
sobre:{hay:'Sí: la corteza fresca, los frutos o las dosis altas provocan vómitos, diarrea violenta con calambres y pérdida de sales.',sintomas:'Vómitos, diarrea intensa, retortijones, debilidad, calambres, mareo.',consecuencias:'Deshidratación y falta de potasio (alteraciones del ritmo del corazón).',hacer:['Si hay mucha diarrea, debilidad o palpitaciones, o un niño comió frutos: 112.','Llama al 91 562 04 20.','Bebe suero oral a sorbos.'],frenar:'Suspender y rehidratar; en el hospital, reponer sales.'},
fuente:'Según la EMA (HMPC): la corteza de frángula se puede usar a corto plazo para el estreñimiento ocasional, solo en adultos y mayores de 12 años y como máximo una semana; está contraindicada en embarazo y lactancia.'};

window.REM['fenigrec']={
resumen:'Falta de apetito pasajera; por fuera, inflamaciones leves de la piel.',
dosis:{adulto:'Por boca: 1 g de semilla triturada (1/2 cucharadita) en maceración o infusión, hasta 3 veces al día, antes de las comidas. Por fuera: cataplasma de 50 g de semilla en polvo en 250 ml de agua caliente.',max:'3 tomas al día.',ninos:'Solo adultos (no en menores de 18 años).',duracion:'Por boca: si no mejora en 2 semanas, consulta. Por fuera: máximo 1 semana.',inter:'Diabéticos: puede bajar el azúcar. Puede reforzar los anticoagulantes. Separa 1–2 h de otros medicamentos (su mucílago retrasa su absorción).'},
recetas:[
{t:'Maceración de fenogreco',para:'Falta de apetito',ing:['1/2 cucharadita de semillas trituradas','150 ml de agua fría'],pasos:['Deja las semillas en el agua fría 3 horas.','Cuela.','Tómala templada 30 minutos antes de comer.'],consejo:'Sabe amarga y a curry.',conserva:'Recién hecha.'},
{t:'Cataplasma para la piel',para:'Inflamación leve de la piel',ing:['50 g de semilla en polvo','250 ml de agua caliente'],pasos:['Mezcla hasta hacer una pasta.','Ponla tibia sobre una gasa en la zona, 15 minutos.','Repite 1–2 veces al día.'],consejo:'Pruébala antes en un trocito de piel: puede dar alergia.',conserva:'Recién hecha.'},
{t:'Fenogreco en la cocina',para:'Abrir el apetito',ing:['1 cucharadita de semillas','Aceite'],pasos:['Tuéstalas un minuto en una sartén.','Machácalas.','Úsalas en curris, lentejas o guisos.'],consejo:'No las quemes: amargan mucho.',conserva:'Tarro cerrado, 6 meses.'}
],
sobre:{hay:'No se han descrito intoxicaciones graves. El riesgo es la alergia.',sintomas:'Picor, ronchas, hinchazón de labios, dificultad para respirar; molestias digestivas.',consecuencias:'Alergia grave (anafilaxia) en alérgicos al cacahuete o legumbres.',hacer:['Si hay dificultad para respirar o se hinchan labios o lengua: 112 YA.','Llama al 91 562 04 20.','Suspende.'],frenar:'Hospital: tratamiento de la alergia.'},
fuente:'Según la monografía de la EMA (HMPC) sobre semilla de fenogreco: uso tradicional para la falta de apetito pasajera y, por fuera, para inflamaciones leves de la piel; no en menores de 18 años, embarazo, lactancia ni alergia a cacahuete, soja u otras legumbres.'};

window.REM['celidonia']={
resumen:'NO se usa: puede dañar el hígado. Esta ficha sirve para reconocerla.',
dosis:{adulto:'NINGUNA. No la tomes ni en infusión ni en tintura.',max:'—',ninos:'Nunca. Tampoco dejes que jueguen con su látex.',duracion:'—',inter:'—'},
recetas:[
{t:'Si tienes verrugas',para:'Alternativa segura',ing:['Tratamiento de farmacia (ácido salicílico o crioterapia)'],pasos:['Pregunta en la farmacia.','Sigue el prospecto y protege la piel sana.','Si están en la cara, en los genitales o cambian de aspecto: al médico.'],consejo:'No uses el látex de celidonia: irrita y puede quemar la piel.',conserva:'—'},
{t:'Si te ha caído látex',para:'Piel u ojos',ing:['Agua y jabón'],pasos:['Lava la piel con agua y jabón.','En los ojos: aclara 15 minutos con agua abundante.','Si hay dolor o visión borrosa: urgencias.'],consejo:'Las manchas naranjas tardan en irse: no frotes.',conserva:'—'},
{t:'Quitarla del jardín',para:'Casas con niños',ing:['Guantes','Bolsa'],pasos:['Arráncala con guantes, con la raíz.','Tírala a la basura, no al compost si hay niños.','Lávate las manos.'],consejo:'Vuelve a salir: revísalo cada primavera.',conserva:'—'}
],
sobre:{hay:'Sí: por boca puede causar hepatitis (daño de hígado), a veces grave, incluso con infusiones o preparados comerciales.',sintomas:'Cansancio, náuseas, pérdida de apetito, orina oscura, ojos y piel amarillos (días o semanas después). Grandes cantidades: vómitos, dolor de barriga, somnolencia.',consecuencias:'Hepatitis tóxica.',hacer:['Si alguien la ha tomado y vomita o está somnoliento: 112.','Llama al 91 562 04 20.','Si la tomaste días atrás y tienes la piel amarilla u orina oscura: al médico, y dile que la tomaste.'],frenar:'Suspender; control del hígado en el hospital.'},
fuente:'La EMA (HMPC) no aprobó ninguna monografía para la celidonia: su evaluación del uso por boca fue desfavorable por casos de daño hepático.'};

/* ===== Pack 34: menta-pebrera, taronger, gingebre ===== */
window.NEWPL.push(
{id:'menta-pebrera',ca:'Menta pebrera',es:'Menta piperita, menta de huerto',sci:'Mentha x piperita',fam:'Lamiáceas',col:'#d8e8d0',risk:1,tags:['dig','coc'],parts:'Hojas',harv:[6,7,8],flor:[7,8,9],
hab:'Cultivada en huertos y macetas; a veces asilvestrada junto a acequias. Es un híbrido: no da semillas fértiles.',
keys:['Tallo CUADRADO, a menudo rojizo o violáceo','Hojas OPUESTAS, lanceoladas, dentadas, con RABILLO corto, casi lisas','Olor muy fuerte y frío a mentol','Espigas terminales de flores lila, gruesas y cortas'],
conf:'El poleo (Mentha pulegium) tiene flores en pisos a lo largo del tallo y es tóxico en cantidad: no lo mezcles. La herba sana (M. spicata) no tiene rabillo y huele más suave, sin frío de mentol.',
rec:'Corta las puntas justo antes de la floración, en día seco; sécalas a la sombra.',
prep:'Infusión.',
uses:'Digestiones pesadas y gases.',
cult:'Muy fácil en maceta: invade, mejor sola. Se multiplica por esquejes o trozos de estolón.',
cul:'Se seleccionó en Inglaterra en el siglo XVII; es la menta del chicle y la pasta de dientes.',
prec:'Puede empeorar el ardor de estómago (reflujo). Cuidado con piedras en la vesícula. El ACEITE ESENCIAL nunca en la cara ni cerca de la nariz de bebés y niños pequeños: puede cortarles la respiración. No con alergia a las labiadas. En embarazo o lactancia, consulta antes de usarla como remedio (en la comida, sin problema).',
prob:['digestion','gases'],ci:{nin:'p',refl:'p',hig:'p',lab:'x',emb:'p',lact:'p'},
tr:{porte:['hierba'],flor:['lila'],umb:['no'],hoja:['entera'],olor:['si'],cuad:['si'],def:['no'],hab:['cultivada','humedo']}},
{id:'taronger',ca:'Taronger amarg (flor de taronger)',es:'Naranjo amargo (flor de azahar)',sci:'Citrus aurantium',fam:'Rutáceas',col:'#fbf6ec',risk:1,tags:['rel','coc'],parts:'Flores (azahar)',harv:[3,4,5],flor:[3,4,5],
hab:'Cultivado como árbol ornamental en calles y patios, sobre todo en el litoral.',
keys:['Árbol de hoja perenne, brillante, con espinas en las ramas','Hoja con el RABILLO ALADO (ala ancha en forma de corazón)','Flores BLANCAS de 5 pétalos gruesos, muy perfumadas, con muchos estambres amarillos','Naranjas amargas, de piel rugosa'],
conf:'El pitósporo (Pittosporum tobira), arbusto de setos, también tiene flores blancas muy perfumadas, pero sin espinas, con hojas espatuladas sin ala y frutos en cápsula. No es azahar.',
rec:'Recoge flores recién abiertas por la mañana, de árboles no tratados ni junto al tráfico; sécalas a la sombra.',
prep:'Infusión; agua de azahar (destilada) en cocina.',
uses:'Uso popular para el nerviosismo leve y para conciliar el sueño.',
cult:'Necesita sol y protección de heladas fuertes.',
cul:'Con sus naranjas se hace la mermelada amarga y con la flor, el agua de azahar de los roscones y las cocas.',
prec:'No hay monografía europea: uso popular, dosis prudentes. No confundir con los extractos de cáscara de naranja amarga para adelgazar (sinefrina), que pueden dar palpitaciones. Si tomas sedantes, consulta. En embarazo o lactancia, consulta antes.',
prob:['nervios','sueno'],ci:{sed:'p',emb:'p',lact:'p',nin:'p'},
tr:{porte:['arbol'],flor:['blanca'],umb:['no'],hoja:['entera'],olor:['si'],cuad:['no'],def:['espinas'],hab:['cultivada']}},
{id:'gingebre',ca:'Gingebre',es:'Jengibre',sci:'Zingiber officinale',fam:'Zingiberáceas',col:'#f2e4c8',risk:1,tags:['dig','resp','coc'],parts:'Rizoma (comprado)',harv:[],flor:[],
hab:'Planta tropical; aquí se compra el rizoma fresco o seco. Puede cultivarse en maceta en interior.',
keys:['Rizoma ramificado como «dedos», de piel beige fina','Por dentro, AMARILLO PÁLIDO, fibroso y picante','Hojas largas y estrechas en tallos como cañas (si lo plantas)','Olor fresco, cítrico y picante'],
conf:'Se compra: no hay confusiones peligrosas. La cúrcuma es parecida pero NARANJA por dentro; la galanga, más dura y de olor a pino.',
rec:'Compra rizomas firmes, sin moho ni zonas blandas.',
prep:'Polvo en cápsulas, infusión o decocción del rizoma fresco; en cocina.',
uses:'Prevenir el mareo de los viajes; gases e hinchazón; resfriado.',
cult:'Planta un trozo con yemas en maceta, en interior cálido y luminoso; riega poco.',
cul:'Llegó a Europa con los romanos y era tan caro como la pimienta.',
prec:'Cuidado con anticoagulantes y con piedras en la vesícula. En embarazo, mejor evitarlo como remedio; en lactancia, no. Puede dar ardor de estómago.',
prob:['digestion','gases','resfriado','garganta'],ci:{nin:'p',emb:'p',antic:'p',diab:'p',refl:'p',ado:'p',lact:'x'},
tr:{porte:['hierba'],flor:['ninguna'],umb:['no'],hoja:['lineal'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada']}}
);
window.PACKS.push({n:34,fecha:'2026-12-11 15:30',titulo:'De la cocina: menta, azahar y jengibre',ids:['menta-pebrera','taronger','gingebre'],nota:'Menta piperita para la digestión, flor de azahar para los nervios y el sueño, y jengibre para el mareo de los viajes. Ojo: el aceite esencial de menta, nunca cerca de la cara de los niños pequeños.'});

window.REM['menta-pebrera']={
resumen:'Digestiones pesadas y gases.',
dosis:{adulto:'Infusión: 1,5–3 g de hoja seca (1 cucharada) en 150 ml, 3 veces al día, entre comidas.',max:'3 tazas al día.',ninos:'De 4 a 11 años: 1–2 g en 150 ml, 2–3 veces al día. Menores de 4: no.',duracion:'Si no mejora en 2 semanas, al médico.',inter:'Puede empeorar el reflujo. Nada de aceite esencial en bebés ni niños pequeños.'},
recetas:[
{t:'Infusión de menta',para:'Digestión pesada y gases',ing:['1 cucharada de hoja seca (o un puñadito fresca)','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 5–10 minutos: así no se va el aroma.','Cuela y tómala después de comer.'],consejo:'Si te da ardor, cámbiala por manzanilla.',conserva:'Recién hecha.'},
{t:'Agua fría de menta',para:'Refrescar en verano',ing:['Un manojo de menta fresca','1 litro de agua fría','Rodajas de limón'],pasos:['Machaca un poco las hojas.','Déjalas en el agua en la nevera 2 horas.','Cuela y sirve.'],consejo:'Sin azúcar.',conserva:'Nevera, 1 día.'},
{t:'Infusión digestiva de 3 plantas',para:'Gases',ing:['1/2 cucharadita de menta','1/2 cucharadita de hinojo machacado','1/2 cucharadita de manzanilla','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala después de comer.'],consejo:'Apta desde los 4 años (media dosis).',conserva:'Recién hecha.'}
],
sobre:{hay:'La hoja es muy segura. El ACEITE ESENCIAL es peligroso tragado o en la cara de niños pequeños.',sintomas:'Aceite esencial en niños: tos, ahogo, espasmo de la garganta; tragado: vómitos, somnolencia, convulsiones.',consecuencias:'Dificultad grave para respirar en bebés.',hacer:['Si un niño se ahoga o convulsiona tras aceite de menta: 112 YA.','Llama al 91 562 04 20.','No provoques el vómito.'],frenar:'Hospital: vigilar respiración.'},
fuente:'Según la EMA (HMPC): la hoja de menta piperita se usa tradicionalmente para molestias digestivas como la indigestión y los gases, en adultos y niños mayores de 4 años.'};

window.REM['taronger']={
resumen:'Uso popular para el nerviosismo leve y para dormir.',
dosis:{adulto:'Infusión: 1–2 g de flores secas (1 cucharadita) en 150 ml, 1–3 veces al día; la última antes de dormir.',max:'3 tazas al día.',ninos:'Mayores de 12 años: media dosis. Menores: consulta.',duracion:'Si el insomnio o los nervios duran más de 2 semanas, consulta.',inter:'Puede sumarse a otros sedantes.'},
recetas:[
{t:'Infusión de azahar',para:'Nervios y sueño',ing:['1 cucharadita de flores secas','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 5 minutos y cuela.','Tómala media hora antes de acostarte.'],consejo:'Combina bien con tila o melisa.',conserva:'Recién hecha.'},
{t:'Tila con azahar',para:'Relajarse',ing:['1 cucharadita de tila','1/2 cucharadita de azahar','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos.','Cuela y endulza con miel si quieres.'],consejo:'Rutina: misma hora, luz baja, sin pantallas.',conserva:'Recién hecha.'},
{t:'Leche con agua de azahar',para:'Antes de dormir',ing:['1 vaso de leche o bebida vegetal','1 cucharadita de agua de azahar alimentaria','Una pizca de canela'],pasos:['Calienta la leche sin que hierva.','Añade el agua de azahar y la canela.','Tómala templada.'],consejo:'Usa agua de azahar de cocina, no cosmética.',conserva:'Recién hecha.'}
],
sobre:{hay:'La flor es muy segura. Los extractos de cáscara de naranja amarga para adelgazar (sinefrina) sí tienen riesgo.',sintomas:'Extractos de sinefrina: palpitaciones, tensión alta, dolor de cabeza.',consecuencias:'Problemas de corazón en personas sensibles (con extractos, no con la flor).',hacer:['Si hay dolor en el pecho o palpitaciones fuertes: 112.','Llama al 91 562 04 20.','Suspende.'],frenar:'Suspender.'},
fuente:'No hay monografía de la EMA para la flor de azahar (sí está en la Farmacopea Europea). Uso popular como sedante suave; dosis prudentes.'};

window.REM['gingebre']={
resumen:'Prevenir el mareo de los viajes; gases e hinchazón; resfriado.',
dosis:{adulto:'Mareo: 1–2 g de jengibre en polvo (cápsulas) 1 hora antes del viaje, una sola toma. Digestión o resfriado: infusión de 1–2 cm de raíz fresca en rodajas en 250 ml, hasta 3 al día.',max:'Mareo: 2,5 g de polvo al día. Digestión: 3 g de polvo al día.',ninos:'Mareo: de 6 a 11 años, 250–500 mg de polvo media hora antes del viaje; de 12 a 17, 500–750 mg. Menores de 6: no. Para la digestión o el resfriado, como remedio solo adultos (en la comida, sí).',duracion:'Si el malestar dura más de 2 semanas, consulta.',inter:'Cuidado con anticoagulantes, diabetes y piedras en la vesícula. En embarazo, mejor evitarlo como remedio; en lactancia, no.'},
recetas:[
{t:'Decocción de jengibre fresco',para:'Gases, digestión o resfriado',ing:['2 cm de jengibre fresco en rodajas','250 ml de agua','Limón y miel (opcional)'],pasos:['Hierve el jengibre 10 minutos a fuego bajo.','Cuela.','Añade limón y miel si quieres.'],consejo:'Cuanto más hierva, más pica.',conserva:'Nevera, 1 día.'},
{t:'Para el mareo del viaje',para:'Mareo en coche o barco',ing:['Cápsulas de jengibre en polvo (1–2 g)','Agua'],pasos:['Tómalo 1 hora antes de salir.','Siéntate mirando al frente y ventila.','Evita leer en el trayecto.'],consejo:'Dosis de adulto. De 6 a 17 años, mira la dosis de niños. Las galletas o caramelos de jengibre llevan muy poca cantidad.',conserva:'Según el envase.'},
{t:'Jengibre en la cocina',para:'Digestión',ing:['Jengibre fresco rallado'],pasos:['Ralla un poco en sopas, salteados o caldos.','Añádelo al final para que conserve el picante.','Congela la raíz entera: se ralla mejor.'],consejo:'Pélalo con el borde de una cucharilla.',conserva:'Nevera 3 semanas; congelado, meses.'}
],
sobre:{hay:'No se han descrito intoxicaciones graves.',sintomas:'Ardor de estómago, molestias digestivas, irritación de la boca.',consecuencias:'Leves.',hacer:['Suspende.','Ante cualquier duda: 91 562 04 20.','Si hay sangrados con anticoagulantes: 112.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre rizoma de jengibre: el polvo previene las náuseas y vómitos del mareo de los viajes; uso tradicional para molestias digestivas leves con hinchazón y gases, y para el resfriado.'};

/* ===== Pack 35: cassis, centinodia, ruda ===== */
window.NEWPL.push(
{id:'cassis',ca:'Cassis, grosellera negra',es:'Grosellero negro, casis',sci:'Ribes nigrum',fam:'Grosulariáceas',col:'#e4e0ec',risk:1,tags:['diu'],parts:'Hojas',harv:[5,6,7],flor:[4,5],
hab:'Cultivado en huertos y jardines; muy raro silvestre en el Pirineo, en bosques húmedos.',
keys:['Arbusto de 1–2 m, SIN espinas','Hojas de 3–5 lóbulos dentados, como de parra pequeña','Por debajo, PUNTITOS AMARILLOS (glándulas): al frotarlas huelen fuerte, a cassis','Racimos colgantes de bayas NEGRAS brillantes'],
conf:'El grosellero rojo (R. rubrum) es parecido pero sin olor ni puntitos amarillos y con bayas rojas. La uva espina (R. uva-crispa) tiene espinas. El parecido peligroso son otros arbustos de bayas negras: la hoja con olor a cassis lo confirma.',
rec:'Hojas sanas tras la fructificación o en primavera; sécalas a la sombra.',
prep:'Infusión.',
uses:'Dolores articulares leves; aumentar la orina en molestias urinarias leves.',
cult:'Suelo fresco y algo de sombra; poda las ramas viejas en invierno.',
cul:'Sus bayas, riquísimas en vitamina C, dan el licor de cassis de Dijon.',
prec:'Solo adultos. NO con hinchazones por problemas de corazón o riñón. Dolor articular con hinchazón, rojez o fiebre: al médico. No en embarazo ni lactancia (no hay datos de seguridad).',
prob:['liquidos','musculos'],ci:{nin:'x',ado:'x',cor:'x',ren:'x',emb:'x',lact:'x'},
tr:{porte:['arbusto'],flor:['verde','rosa'],umb:['no'],hoja:['lobulada'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada']}},
{id:'centinodia',ca:'Centinodia, passacamins',es:'Centinodia, sanguinaria',sci:'Polygonum aviculare',fam:'Poligonáceas',col:'#ecdde0',risk:1,tags:['resp','diu'],parts:'Parte aérea florida',harv:[6,7,8,9],flor:[5,6,7,8,9,10],
hab:'Caminos pisoteados, entre adoquines, eras y solares: aguanta el pisoteo.',
keys:['Hierba rastrera o tumbada, de tallos duros con muchos NUDOS','En cada nudo, una vaina plateada y rasgada (ócrea) que abraza el tallo','Hojas pequeñas, elípticas, enteras, verde azuladas, ALTERNAS (las lechetreznas las tienen de dos en dos)','Florecillas diminutas blanco rosadas, en las axilas'],
conf:'PELIGRO: las lechetreznas rastreras (Euphorbia), tóxicas, forman alfombras en los mismos caminos: rompe un tallo; si sale LÁTEX blanco, no es centinodia. La centinodia no tiene látex y sí vainas plateadas en los nudos. Además, sus hojas salen de una en una; en las lechetreznas, de dos en dos.',
rec:'Corta en flor, lejos de caminos con perros, coches o herbicidas; lávala y sécala a la sombra.',
prep:'Infusión; gárgaras.',
uses:'Síntomas del resfriado; inflamación leve de boca y garganta; molestias urinarias leves.',
cult:'Crece sola; no se cultiva.',
cul:'«Centinodia» significa «cien nudos».',
prec:'A partir de 12 años. NO con hinchazones por problemas de corazón o riñón. No en embarazo ni lactancia (no hay datos de seguridad).',
prob:['resfriado','garganta','boca','liquidos'],ci:{nin:'x',cor:'x',ren:'x',emb:'x',lact:'x'},
tr:{porte:['hierba'],flor:['blanca','rosa'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['ruderal']}},
{id:'ruda',ca:'Ruda',es:'Ruda',sci:'Ruta graveolens, R. chalepensis, R. angustifolia',fam:'Rutáceas',col:'#e4ecd0',risk:3,tags:[],parts:'NINGUNA: ficha para reconocerla y NO usarla',harv:[],flor:[5,6,7,8],
hab:'Matorrales secos, roquedos y márgenes calcáreos (R. chalepensis y R. angustifolia); la R. graveolens se cultiva en huertos y patios.',
keys:['Mata de 30–80 cm, leñosa en la base, VERDE AZULADA','Hojas divididas en lóbulos pequeños y redondeados (espatulados), con puntitos translúcidos','Olor MUY fuerte y desagradable al tocarla','Flores AMARILLAS de 4–5 pétalos en cuchara, a menudo con flecos'],
conf:'Su olor es inconfundible. El hipérico también tiene puntitos translúcidos, pero hojas enteras y flores de 5 pétalos planos. El peligro no es confundirla: es la propia ruda.',
rec:'NO se recolecta. Si la tocas al sol, lávate: la savia quema la piel con la luz (fitofotodermatitis).',
prep:'Ninguna en casa.',
uses:'Ninguno recomendado. Se usó como abortiva y «para la regla», con muertes por intoxicación.',
cult:'Si la tienes en el jardín, manipúlala con guantes y manga larga, y no al sol.',
cul:'Se plantaba en las puertas contra el «mal de ojo»; con ella se aromatiza el orujo de algunas zonas, una práctica peligrosa.',
prec:'NUNCA por boca: es tóxica para el hígado y los riñones y abortiva. Su savia, con el sol, produce quemaduras y ampollas que dejan manchas. Ni en embarazo ni en niños, ni siquiera tocarla.',
prob:[],ci:{emb:'x',lact:'x',nin:'x',ado:'x',hig:'x',ren:'x'},
tr:{porte:['hierba','arbusto'],flor:['amarilla'],umb:['no'],hoja:['dividida'],olor:['si'],cuad:['no'],def:['no'],hab:['seco','cultivada']}}
);
window.PACKS.push({n:35,fecha:'2026-12-11 15:55',titulo:'Huerto, camino y una planta que no se toma',ids:['cassis','centinodia','ruda'],nota:'Hoja de grosellero negro para las articulaciones, centinodia para la garganta y la orina, y la ruda para reconocerla y NO tomarla: es abortiva y su savia quema con el sol.'});

window.REM['cassis']={
resumen:'Dolores articulares leves; aumentar la orina en molestias urinarias leves.',
dosis:{adulto:'Infusión: 2–4 g de hoja seca (1–2 cucharadas) en 250 ml, hasta 2–3 veces al día, con agua abundante.',max:'3 tazas al día.',ninos:'Solo adultos.',duracion:'Articulaciones: si no mejora en 4 semanas, al médico. Urinario: máximo 2 semanas.',inter:'NO con hinchazones por problemas de corazón o riñón.'},
recetas:[
{t:'Infusión de hoja de cassis',para:'Dolor articular leve',ing:['1–2 cucharadas de hoja seca','250 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala hasta 3 veces al día.'],consejo:'Acompáñala de movimiento suave.',conserva:'Recién hecha.'},
{t:'Infusión urinaria con fresno',para:'Molestias urinarias leves',ing:['1 cucharadita de hoja de cassis','1 cucharadita de hoja de fresno','250 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala por la mañana y bebe mucha agua.'],consejo:'Fiebre, dolor de riñones o sangre en la orina: al médico.',conserva:'Recién hecha.'},
{t:'Agua aromática de cassis',para:'Bebida de verano',ing:['3 hojas frescas de cassis','1 litro de agua fría','Unas bayas (opcional)'],pasos:['Frota un poco las hojas.','Déjalas en el agua en la nevera 2 horas.','Cuela y sirve.'],consejo:'Las bayas, mejor en mermelada o crudas: son comestibles.',conserva:'Nevera, 1 día.'}
],
sobre:{hay:'No se han descrito intoxicaciones.',sintomas:'Molestias digestivas leves.',consecuencias:'Leves.',hacer:['Suspende.','Ante cualquier duda: 91 562 04 20.','Si hay mucha afectación: 112.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre hoja de grosellero negro: uso tradicional para dolores articulares leves y para aumentar la orina en molestias urinarias leves; solo adultos.'};

window.REM['centinodia']={
resumen:'Resfriado; inflamación leve de boca y garganta; molestias urinarias leves.',
dosis:{adulto:'Infusión: 1,5–2 g (1 cucharada) en 150 ml, 3–4 veces al día. Gárgaras: la misma infusión, tibia, varias veces al día.',max:'4 tazas al día.',ninos:'Mayores de 12 años: como adultos. Menores: no.',duracion:'Resfriado o garganta: máximo 1 semana. Urinario: máximo 2 semanas.',inter:'NO con hinchazones por problemas de corazón o riñón.'},
recetas:[
{t:'Infusión de centinodia',para:'Resfriado o molestias urinarias',ing:['1 cucharada de centinodia seca','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala 3–4 veces al día.'],consejo:'Bebe también agua abundante.',conserva:'Recién hecha.'},
{t:'Gárgaras de centinodia',para:'Garganta o encías irritadas',ing:['1 cucharada (1,5 g) de centinodia seca','250 ml de agua'],pasos:['Prepara la infusión, tapa 15 minutos y cuela.','Haz gárgaras tibias 4–5 veces al día.','No la tragues si haces muchas.'],consejo:'Placas, fiebre alta o dificultad para tragar: al médico.',conserva:'Nevera, 1 día.'},
{t:'Gárgaras de centinodia y salvia',para:'Dolor de garganta',ing:['1 cucharada de centinodia','1 cucharadita de salvia','250 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Gárgaras tibias, 3 al día.'],consejo:'Solo gárgaras: la salvia no se toma en cantidad.',conserva:'Recién hecha.'}
],
sobre:{hay:'No se han descrito intoxicaciones. El riesgo es confundirla con una lechetrezna.',sintomas:'Lechetrezna: ardor de boca, vómitos, diarrea; en la piel u ojos, irritación fuerte.',consecuencias:'Lechetrezna: irritación digestiva y ocular.',hacer:['Si hay vómitos o dolor de barriga: 91 562 04 20.','Si el látex fue a los ojos: aclara 15 minutos y a urgencias.','Si hay mucha afectación: 112.'],frenar:'Lavar y tratar los síntomas.'},
fuente:'Según la monografía de la EMA (HMPC) sobre centinodia: uso tradicional para el resfriado, la inflamación leve de boca y garganta y las molestias urinarias leves; adultos y mayores de 12 años.'};

window.REM['ruda']={
resumen:'NO se usa: es tóxica, abortiva y su savia quema con el sol. Esta ficha sirve para reconocerla.',
dosis:{adulto:'NINGUNA. No la tomes ni en infusión, ni en licor, ni en aceite.',max:'—',ninos:'Nunca. Que no jueguen con ella.',duracion:'—',inter:'—'},
recetas:[
{t:'Si te ha quemado la ruda',para:'Ampollas tras tocarla al sol',ing:['Agua y jabón','Compresas frías'],pasos:['Lava la piel con agua y jabón en cuanto puedas.','Tápala del sol 48 horas.','Compresas frías; si hay muchas ampollas, al médico.'],consejo:'Las manchas pueden durar meses: protégelas del sol.',conserva:'—'},
{t:'Trabajar con ruda en el jardín',para:'Podarla sin quemarse',ing:['Guantes','Manga larga'],pasos:['Pódala en un día nublado o al atardecer.','Usa guantes y manga larga.','Lávate al terminar.'],consejo:'Mejor no tenerla donde jueguen niños.',conserva:'—'},
{t:'Si te falta la regla',para:'Alternativa segura',ing:['Test de embarazo de farmacia'],pasos:['Haz un test de embarazo.','Pide cita en tu centro de salud o de atención a la salud sexual.','Nunca tomes plantas para «bajar la regla».'],consejo:'Hay muertes por intentarlo con ruda o poleo.',conserva:'—'}
],
sobre:{hay:'Sí: por boca daña el hígado y los riñones y puede provocar abortos con hemorragias graves; la savia con el sol produce quemaduras.',sintomas:'Vómitos, dolor de barriga, sangrado vaginal, temblores, somnolencia; en la piel, rojez y ampollas a las 24–48 h de tocarla al sol.',consecuencias:'Aborto con hemorragia, daño de hígado y riñón; puede ser MORTAL.',hacer:['Si alguien la ha tomado: 112 YA, sobre todo si está embarazada o sangra.','Llama al 91 562 04 20.','En la piel: lava y protege del sol.'],frenar:'Hospital.'},
fuente:'No hay monografía de la EMA para la ruda. Un informe del comité veterinario de la EMA (1999) recoge que su infusión se ha usado para abortar; además es fotosensibilizante.'};

/* ===== Pack 36: aloc, pilosella, pensament ===== */
window.NEWPL.push(
{id:'aloc',ca:'Aloc, pebre de monjos',es:'Sauzgatillo, agnocasto',sci:'Vitex agnus-castus',fam:'Lamiáceas',col:'#e2dcf0',risk:2,tags:[],parts:'Frutos maduros (mejor preparados de farmacia)',harv:[9,10],flor:[6,7,8,9],
hab:'Ramblas, rieras y orillas de cursos de agua del litoral y prelitoral; también cultivado como ornamental.',
keys:['Arbusto de 1–4 m, aromático, de ramas cuadradas cuando son jóvenes','Hojas OPUESTAS, palmeadas, de 5–7 folíolos estrechos como dedos, blanquecinos por debajo','Espigas largas de florecillas LILA o azuladas, en verano','Frutos pequeños, redondos y negruzcos, de sabor picante como la pimienta'],
conf:'PELIGRO: en las mismas ramblas crece la adelfa (baladre), MORTAL, también arbusto de flores en verano, pero con hojas ENTERAS, gruesas, en grupos de 3, y flores rosas o blancas grandes de 5 pétalos. El aloc tiene hojas en mano de 5–7 dedos y espigas lila. El cáñamo tiene hojas parecidas, pero dentadas y alternas arriba.',
rec:'Frutos maduros y secos en otoño, de plantas seguras (no junto a adelfas). Para tomar, mejor cápsulas de farmacia con la dosis controlada.',
prep:'Polvo de fruto en cápsulas o extracto de farmacia.',
uses:'Molestias leves de los días antes de la regla (síndrome premenstrual).',
cult:'Muy resistente a la sequía y al calor; atrae a las abejas.',
cul:'Se creía que calmaba el deseo: de ahí «agnocasto» y «pimienta de monjes».',
prec:'Solo mujeres adultas. NO en embarazo ni lactancia (puede cortar la leche). Consulta antes si tomas anticonceptivos u hormonas, medicamentos para el párkinson o antipsicóticos, si has tenido un cáncer sensible a hormonas o un problema de hipófisis. Puede dar alergia, granos, dolor de cabeza y cambios en la regla. No con alergia a las labiadas.',
prob:[],ci:{emb:'x',lact:'x',nin:'x',ado:'x',contr:'p',med:'p',lab:'x'},
tr:{porte:['arbusto'],flor:['lila'],umb:['no'],hoja:['compuesta'],olor:['si'],cuad:['si'],def:['no'],hab:['humedo','cultivada']}},
{id:'pilosella',ca:'Pilosel·la, orella de rata',es:'Pilosela, vellosilla',sci:'Pilosella officinarum (Hieracium pilosella)',fam:'Compuestas',col:'#f4ecbc',risk:1,tags:['diu'],parts:'Planta entera florida, con la raíz',harv:[5,6,7,8],flor:[5,6,7,8,9],
hab:'Prados secos, pastos pedregosos, taludes y claros de pinar, del llano a la alta montaña.',
keys:['Roseta plana de hojas ENTERAS, alargadas, con PELOS largos y blancos por arriba','Por debajo, las hojas son BLANCAS por un fieltro de pelos','Estolones rastreros con hojitas que forman nuevas rosetas','Una sola cabezuela AMARILLO limón por tallo; las lígulas de fuera, con una raya ROJIZA por debajo'],
conf:'El diente de león tiene hojas recortadas en dientes, sin pelos, y no hace estolones. Otras Hieracium y Hypochaeris tienen varias cabezuelas por tallo o hojas sin fieltro blanco por debajo. No hay confusiones tóxicas habituales, pero recoge solo con todas las claves.',
rec:'Arranca la planta entera en flor, lejos de caminos y campos tratados; lávala y sécala a la sombra.',
prep:'Infusión.',
uses:'Molestias urinarias leves, junto con beber mucha agua.',
cult:'Tapiza suelos secos y soleados; buena cubierta para rocallas.',
cul:'Su nombre catalán, «orella de rata», viene de sus hojas peludas.',
prec:'Solo adultos. NO con alergia a las compuestas. NO en embarazo ni lactancia. NO si te han dicho que bebas poco líquido (problemas de corazón o riñón). Fiebre, escozor fuerte, espasmos o sangre en la orina: al médico.',
prob:['liquidos'],ci:{nin:'x',ado:'x',emb:'x',lact:'x',comp:'x',cor:'x',ren:'x'},
tr:{porte:['roseta'],flor:['amarilla'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['seco']}},
{id:'pensament',ca:'Pensament, viola tricolor',es:'Pensamiento silvestre, trinitaria',sci:'Viola tricolor, V. arvensis',fam:'Violáceas',col:'#ece6f4',risk:1,tags:['piel'],parts:'Parte aérea florida',harv:[4,5,6],flor:[3,4,5,6,7,8,9],
hab:'Campos de cereal, barbechos, huertos y prados de montaña (V. tricolor); la V. arvensis, de flor crema, es muy común en campos.',
keys:['Hierba de 10–30 cm, de tallo ramificado','Hojas alternas, ovaladas y festoneadas, con ESTÍPULAS grandes y recortadas como hojas pequeñas en la base','Flores de 5 pétalos desiguales, como las de jardín pero pequeñas: lila, amarillo y blanco, o crema (V. arvensis)','Fruto: cápsula que se abre en 3 valvas'],
conf:'La violeta de olor tiene hojas en corazón que salen de la base, sin estípulas grandes, y flores violeta perfumadas: es otra planta, también medicinal. No hay confusiones tóxicas habituales.',
rec:'Corta las sumidades en flor de campos no tratados; sécalas a la sombra.',
prep:'Infusión para tomar; compresas y baños por fuera.',
uses:'Problemas leves de la piel grasa o con descamación (seborrea).',
cult:'Siembra en otoño o primavera; se resiembra sola.',
cul:'Es el antepasado de los pensamientos de jardín.',
prec:'Por boca, solo adultos; por fuera, desde 12 años. NO con alergia a los salicilatos (como la aspirina). NO sobre heridas abiertas ni piel muy dañada. No en embarazo ni lactancia. Personas con déficit de G6PD (favismo): no la tomen. Si dura más de 4 semanas, al médico.',
prob:['piel'],ci:{nin:'x',ado:'p',emb:'x',lact:'x'},
tr:{porte:['hierba'],flor:['lila','amarilla','blanca'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['ruderal','cultivada']}}
);
window.PACKS.push({n:36,fecha:'2026-12-11 17:30',titulo:'Regla, orina y piel',ids:['aloc','pilosella','pensament'],nota:'Sauzgatillo (solo de farmacia) para las molestias antes de la regla, pilosela para las molestias urinarias leves y pensamiento silvestre para la piel grasa. Ojo: el sauzgatillo crece junto a la adelfa, mortal.'});

window.REM['aloc']={
resumen:'Molestias leves de los días antes de la regla, con preparados de farmacia.',
dosis:{adulto:'Polvo de fruto en cápsulas de farmacia: 400 mg, 2 veces al día (o la dosis del prospecto del extracto).',max:'800 mg de polvo al día.',ninos:'No en menores de 18 años.',duracion:'Todos los días, de forma continuada; el efecto se valora a los 3 meses. Si no mejora en 3 meses o empeora, al médico.',inter:'Consulta si tomas anticonceptivos, hormonas, medicamentos para el párkinson o antipsicóticos.'},
recetas:[
{t:'Cómo tomar el sauzgatillo',para:'Molestias antes de la regla',ing:['Cápsulas de sauzgatillo de farmacia'],pasos:['Tómalas cada día, no solo los días malos.','Sigue la dosis del prospecto.','Valora el efecto tras 2–3 ciclos.'],consejo:'Apunta los síntomas en un calendario para ver si mejoran.',conserva:'Según el envase.'},
{t:'Hábitos que ayudan',para:'Síndrome premenstrual',ing:['Ejercicio','Sueño regular','Menos sal, café y alcohol'],pasos:['Camina o haz ejercicio suave a diario.','Reduce sal y café la semana antes.','Duerme a horas regulares.'],consejo:'Si las molestias te impiden hacer vida normal, consulta.',conserva:'—'},
{t:'Infusión para la hinchazón',para:'Pesadez antes de la regla',ing:['1 cucharadita de melisa','1/2 cucharadita de manzanilla','200 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala por la noche.'],consejo:'No lleva sauzgatillo: es una alternativa suave.',conserva:'Recién hecha.'}
],
sobre:{hay:'No se han descrito intoxicaciones graves. Puede dar alergia fuerte en personas sensibles.',sintomas:'Hinchazón de cara, dificultad para respirar o tragar; granos, dolor de cabeza, mareo, náuseas, cambios en la regla.',consecuencias:'Alergia grave (rara).',hacer:['Si hay dificultad para respirar o se hincha la cara: 112 YA.','Llama al 91 562 04 20.','Suspende.'],frenar:'Hospital: tratamiento de la alergia.'},
fuente:'Según la monografía de la EMA (HMPC) sobre fruto de sauzgatillo: uso tradicional para las molestias leves de los días antes de la regla; 400 mg de polvo 2 veces al día; solo mujeres adultas; no en embarazo ni lactancia.'};

window.REM['pilosella']={
resumen:'Molestias urinarias leves, junto con beber mucha agua.',
dosis:{adulto:'Infusión: 2–4 g de planta seca (1–2 cucharadas) en 250 ml, 3 veces al día.',max:'3 tazas al día.',ninos:'Solo adultos.',duracion:'Si dura más de 2 semanas, al médico.',inter:'NO si tienes que beber poco líquido.'},
recetas:[
{t:'Infusión de pilosela',para:'Molestias urinarias leves',ing:['1–2 cucharadas de pilosela seca','250 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala 3 veces al día y bebe 2 litros de agua.'],consejo:'Fiebre, sangre en la orina o dolor de riñones: al médico.',conserva:'Recién hecha.'},
{t:'Infusión urinaria con cola de caballo',para:'Arrastre urinario',ing:['1 cucharada de pilosela','1 cucharadita de cola de caballo','250 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala por la mañana.'],consejo:'Máximo 2 semanas.',conserva:'Recién hecha.'},
{t:'Cómo reconocerla',para:'Recolectar bien',ing:['—'],pasos:['Roseta plana de hojas peludas, blancas por debajo.','Estolones con rositas nuevas.','Una sola cabezuela amarillo limón por tallo, con rayas rojizas por debajo.'],consejo:'Si falta alguna clave, no la recojas.',conserva:'—'}
],
sobre:{hay:'No se han descrito intoxicaciones.',sintomas:'Molestias digestivas o alergia en personas sensibles a las compuestas.',consecuencias:'Leves.',hacer:['Suspende.','Ante cualquier duda: 91 562 04 20.','Si hay dificultad para respirar o se hincha la cara: 112.'],frenar:'Suspender.'},
fuente:'Según la monografía de la EMA (HMPC) sobre pilosela: uso tradicional para las molestias urinarias leves junto con beber mucho líquido; 2–4 g en 250 ml, 3 veces al día; solo adultos.'};

window.REM['pensament']={
resumen:'Piel grasa o con descamación leve (seborrea).',
dosis:{adulto:'Infusión: 3 g (1 cucharada colmada) en 150 ml, 1–3 veces al día. Por fuera: compresas con infusión de 5–20 g por litro, 2–3 veces al día.',max:'3 tazas al día.',ninos:'Por boca, solo adultos. Por fuera, desde 12 años.',duracion:'Si no mejora en 4 semanas, al médico.',inter:'No con alergia a los salicilatos (aspirina). Déficit de G6PD: no la tomes.'},
recetas:[
{t:'Infusión de pensamiento',para:'Piel grasa con granitos leves',ing:['1 cucharada colmada de pensamiento seco','150 ml de agua'],pasos:['Vierte el agua recién hervida.','Tapa 10 minutos y cuela.','Tómala 1–3 veces al día.'],consejo:'Solo adultos.',conserva:'Recién hecha.'},
{t:'Compresas para la piel',para:'Descamación o rojez leve',ing:['2 cucharadas de pensamiento seco','500 ml de agua'],pasos:['Prepara la infusión y deja templar.','Moja una gasa y aplícala 10 minutos.','Repite 2–3 veces al día.'],consejo:'No sobre heridas abiertas.',conserva:'Nevera, 1 día.'},
{t:'Baño de pensamiento',para:'Piel irritada en zonas amplias',ing:['5–10 g de pensamiento seco','1 litro de agua','Agua del baño'],pasos:['Prepara 1 litro de infusión y cuela.','Añádela al agua del baño templada.','Báñate 10–15 minutos.'],consejo:'No te bañes en agua caliente con fiebre, problemas de corazón o tensión alta.',conserva:'Recién hecho.'}
],
sobre:{hay:'No se han descrito intoxicaciones. Se describió un caso de rotura de glóbulos rojos en un niño con déficit de G6PD.',sintomas:'Alergia en la piel; en personas con déficit de G6PD: cansancio, palidez, orina oscura.',consecuencias:'Leves, salvo en el déficit de G6PD.',hacer:['Suspende.','Llama al 91 562 04 20.','Si hay palidez intensa, orina oscura o dificultad para respirar: 112.'],frenar:'Suspender; hospital si hay hemólisis.'},
fuente:'Según la monografía de la EMA (HMPC) sobre pensamiento silvestre: uso tradicional para la piel seborreica leve; infusión de 3 g, 1–3 veces al día (solo adultos) y compresas o baños por fuera (desde 12 años).'};

/* ===== HUERTO · Pack 37: tomaquet, patata, ceba ===== */
window.NEWPL.push(
{id:'tomaquet',ca:'Tomaquera (tomàquet)',es:'Tomatera (tomate)',sci:'Solanum lycopersicum',fam:'Solanáceas',col:'#f2d21a',risk:1,tags:['huerto','coc'],parts:'Fruto maduro',harv:[6,7,8,9,10],flor:[5,6,7,8,9],
hab:'Cultivada en huertos, bancales y macetas grandes a pleno sol. No sobrevive a las heladas.',
keys:['Planta de 0,5–2 m, de tallo peludo y pegajoso, que huele fuerte al tocarla','Hojas compuestas de folíolos dentados de tamaños distintos','Flores AMARILLAS en estrella, colgantes, en racimos','Frutos verdes que maduran a rojo (o amarillo, naranja, negro)'],
conf:'La hierba mora (Solanum nigrum), mala hierba muy común en el huerto, tiene flores BLANCAS parecidas y racimos de bayas pequeñas NEGRAS, tóxicas (sobre todo verdes): no las comas. El falso pimiento (Solanum pseudocapsicum), de maceta, tiene bayas redondas rojo anaranjadas como tomates cherry: también tóxicas. El estramonio (Datura), MORTAL, sale entre las tomateras en verano: flores blancas grandes en trompeta y fruto con espinas. Arráncalos con guantes.',
rec:'Coge los tomates cuando tengan todo el color y cedan un poco al apretar; gíralos o córtalos por el nudo del rabillo.',
prep:'Crudo en ensalada o en pa amb tomàquet; en sofrito, salsa, conserva o seco.',
uses:'Alimento rico en vitamina C, potasio y licopeno.',
cult:'Ver la pestaña Huerto.',
cul:'Llegó de América en el siglo XVI; el tomàquet de penjar se cuelga en ramilletes y aguanta todo el invierno.',
prec:'Las HOJAS y los tallos no se comen (contienen alcaloides tóxicos). No comas tomates verdes en cantidad. Fuera del alcance de perros y gatos.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['compuesta'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{semillero:[2,3],trasplante:[4,5],cosecha:[6,7,8,9,10],
sol:'Pleno sol, al menos 6–8 horas al día.',suelo:'Profundo, suelto y rico: añade 2–3 kg de compost por m² antes de plantar.',
riego:'Regular y al pie, sin mojar las hojas. Mejor pocos riegos abundantes que muchos pequeños; el riego irregular agrieta el fruto y da la «culata negra».',
marco:'50–60 cm entre plantas y 80–100 cm entre filas.',necesita:'Tutor o caña de 1,8 m para las variedades de crecimiento alto.',
pasos:['Siembra en semillero protegido (casa o invernadero) en febrero–marzo, a 0,5 cm de profundidad.','Trasplanta cuando no haya riesgo de heladas y la planta tenga 15–20 cm (abril–mayo).','Entierra un poco el tallo al plantar: echará más raíces.','Ata la planta al tutor a medida que crezca.','Quita los «chupones» (brotes entre la hoja y el tallo) en las variedades altas.','Acolcha el suelo con paja para guardar la humedad.'],
asociar:'albahaca, zanahoria, cebolla, ajo, perejil, lechuga, caléndula.',noasociar:'patata (comparten enfermedades), hinojo, coles.',
rotacion:'No repitas tomate, patata, pimiento ni berenjena en el mismo sitio en 3–4 años.',
plagas:['Mildiu: manchas pardas en hojas y frutos con tiempo húmedo. Riega al pie, ventila y retira las hojas bajas.','Culata negra (podredumbre apical): mancha negra en la punta del fruto por riego irregular. Riega con regularidad.','Mosca blanca y pulgón: jabón potásico.','Tuta absoluta: galerías en hojas y frutos; trampas de feromonas.','Araña roja en verano seco: hojas punteadas y telitas; aumenta la humedad.'],
cosechar:'Cuando el fruto tenga todo el color y ceda un poco al apretarlo. Al final de temporada, los verdes maduran en casa junto a una manzana.',
conservar:'A temperatura ambiente, no en la nevera (pierde sabor). El de penjar, colgado en un sitio fresco y seco, hasta la primavera.',
variedades:'Cor de bou, Montserrat, Pera, Muchamiel, Rosa de Barbastro; de penjar o Ramellet para guardar; cherry para maceta.',
toxico:'Hojas, tallos y tomates verdes contienen alcaloides (tomatina): no comas hojas ni tallos ni se los des a los animales. Lávate las manos tras podar: la planta irrita algunas pieles. La hierba mora y el estramonio (MORTAL) salen entre las tomateras. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112.'}},
{id:'patata',ca:'Patatera (patata)',es:'Patatera (patata)',sci:'Solanum tuberosum',fam:'Solanáceas',col:'#ece4f4',risk:2,tags:['huerto','coc'],parts:'Tubérculo maduro, nunca verde',harv:[5,6,7,8,9],flor:[5,6,7],
hab:'Cultivada en huertos y campos, del litoral a la montaña; prefiere climas templados y frescos.',
keys:['Planta de 40–80 cm, de tallos angulosos','Hojas compuestas de folíolos grandes alternando con otros pequeños','Flores BLANCAS o LILA en estrella con un cono amarillo en el centro','Bajo tierra, tubérculos en la punta de unos tallos subterráneos; a veces bayas verdes como tomatitos'],
conf:'PELIGRO: las bayas verdes de la patatera parecen tomates cherry, pero son TÓXICAS: que los niños no las coman. La hierba mora y el estramonio también salen en los patatares.',
rec:'Arranca cuando las matas se sequen (patata de guarda) o al florecer (patata nueva). Deja secar las patatas al aire unas horas, a la sombra.',
prep:'Siempre cocinada: hervida, al horno, frita o en guisos. Quita con margen cualquier manchita verde u ojo; si está muy verde, tírala. No aproveches el agua de cocción.',
uses:'Alimento básico rico en almidón, potasio y vitamina C.',
cult:'Ver la pestaña Huerto.',
cul:'Llegó de los Andes en el siglo XVI; en Europa se cultivó primero como planta ornamental por sus flores.',
prec:'NUNCA comas patatas VERDES, muy grilladas (con brotes largos), arrugadas o amargas, ni las hojas, flores o bayas: tienen solanina, y cocinarlas no la elimina. Si solo tiene un ojo o una manchita verde, córtalo con un buen margen; si está muy verde o muy grillada, tírala. Los niños pequeños, sin piel.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['blanca','lila'],umb:['no'],hoja:['compuesta'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{trasplante:[2,3,4],cosecha:[5,6,7,8,9],
sol:'Pleno sol.',suelo:'Suelto, profundo y sin encharcar; abonado el año anterior o con compost bien hecho (no estiércol fresco).',
riego:'Moderado; más abundante al florecer, que es cuando se forman los tubérculos. Deja de regar 2 semanas antes de arrancar.',
marco:'30–35 cm entre plantas y 60–70 cm entre surcos; a 10–15 cm de profundidad.',necesita:'Patata de siembra certificada (no uses las del súper: pueden llevar antigerminante o enfermedades).',
pasos:['Pon las patatas de siembra a la luz 2–3 semanas antes para que echen brotes cortos y fuertes.','Corta las grandes en trozos con 2–3 ojos y deja secar el corte un día.','Plántalas en surcos con los brotes hacia arriba (febrero–marzo en la costa; abril–mayo en la montaña).','Aporca (amontona tierra al pie) cuando las matas tengan 15–20 cm, y otra vez 3 semanas después: así las patatas no se ponen verdes.','Arranca con una horca, desde fuera de la mata, para no pincharlas.'],
asociar:'judía, haba, maíz, col, rábano.',noasociar:'tomate, berenjena, pimiento (mismas enfermedades), pepino, calabaza.',
rotacion:'No repitas patata ni otras solanáceas en el mismo sitio en 3–4 años.',
plagas:['Escarabajo de la patata: larvas rojizas que se comen las hojas; recógelos a mano cada pocos días.','Mildiu: manchas pardas en las hojas con tiempo húmedo; no mojes las hojas y arranca a tiempo.','Gusano de alambre: agujeros en los tubérculos; evita plantar tras un prado.','Polilla de la patata: guárdalas tapadas y a oscuras.'],
cosechar:'Patata nueva: al empezar a florecer, escarbando con cuidado. Patata de guarda: cuando las matas estén secas; deja que la piel se endurezca 1–2 semanas antes en la tierra.',
conservar:'A OSCURAS, en un lugar fresco (6–10 °C), seco y aireado; nunca junto a cebollas. La luz las pone verdes y tóxicas.',
variedades:'Kennebec, Monalisa, Agria, Red Pontiac; Bufet, tradicional de Osona.',
toxico:'Partes verdes, brotes (grillos), hojas, flores y bayas contienen solanina: vómitos, diarrea, dolor de cabeza. Cuidado con las bayas verdes: parecen tomatitos. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112.'}},
{id:'ceba',ca:'Ceba',es:'Cebolla',sci:'Allium cepa',fam:'Amarilidáceas',col:'#ecece6',risk:1,tags:['huerto','coc'],parts:'Bulbo (y hojas tiernas como cebolleta)',harv:[4,5,6,7,8],flor:[6,7],
hab:'Cultivada en huertos de todo el país; necesita sol y suelo que no se encharque.',
keys:['Hojas HUECAS, cilíndricas, verde azuladas, con olor fuerte a cebolla','Bulbo de capas carnosas envuelto en pieles secas','El segundo año, un tallo hueco e hinchado con una bola de florecillas blancas','Al cortarla, hace llorar'],
conf:'PELIGRO: los bulbos de NARCISO (y de otras plantas de jardín) se han comido por error como cebollas y son tóxicos: no huelen a cebolla y sus hojas son planas. Guardados sin hojas se parecen mucho, y por dentro también tienen capas. Corta y huele cada bulbo dudoso con las manos limpias (si has pelado cebollas, todo te olerá a cebolla): si no huele a cebolla, no es cebolla. Guarda los bulbos de flores lejos de la cocina.',
rec:'Arranca cuando las hojas se doblen y amarilleen; deja las cebollas al sol 2–3 días para que se sequen las pieles.',
prep:'Cruda o cocinada: sofrito, escalivada, sopas, al horno. Las tiernas (cebolletas) se comen con hojas.',
uses:'Alimento y condimento básico.',
cult:'Ver la pestaña Huerto.',
cul:'Las calçotades del Camp de Tarragona son cebollas blancas tardías replantadas y aporcadas para que echen brotes largos.',
prec:'Tóxica para perros y gatos (también cocinada): no se la des. Puede dar ardor de estómago.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['blanca'],umb:['si'],hoja:['lineal'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{semillero:[1,2,9,10],trasplante:[3,4,11,12],cosecha:[4,5,6,7,8],
sol:'Pleno sol.',suelo:'Suelto y sin encharcar. NO pongas estiércol fresco: pudre los bulbos.',
riego:'Moderado y regular mientras crece; deja de regar 2–3 semanas antes de cosecharla para que se conserve.',
marco:'10–15 cm entre plantas y 25–30 cm entre filas.',necesita:'Escardar a menudo: compite mal con las malas hierbas.',
pasos:['Siembra en semillero: en septiembre–octubre (cebollas de primavera) o enero–febrero (de verano).','Trasplanta cuando el plantel tenga el grosor de un lápiz, recortando un poco raíces y hojas.','Plántala poco profunda: el bulbo debe quedar casi en superficie.','Escarda y riega con regularidad.','Cuando las hojas empiecen a doblarse, deja de regar.'],
asociar:'zanahoria (se protegen de sus moscas), lechuga, tomate, remolacha, fresa.',noasociar:'judía, guisante, haba.',
rotacion:'No repitas cebolla, ajo ni puerro en el mismo sitio en 3 años.',
plagas:['Mosca de la cebolla: plantitas que amarillean y se pudren; asóciala con zanahoria y no dejes restos.','Trips: hojas plateadas en verano seco.','Mildiu: manchas grisáceas con humedad; no riegues por encima.','Subida a flor: si se planta demasiado pronto o pasa frío, sube a flor y no engorda.'],
cosechar:'Cuando la mayoría de las hojas estén dobladas y amarillas. Arráncalas y déjalas secar al sol 2–3 días.',
conservar:'Secas, trenzadas o en mallas, en un sitio fresco, seco y aireado, lejos de las patatas. Las de verano duran meses; las tiernas, pocos días.',
variedades:'Cebolla de Figueres (rosada, dulce), Grossa de Lleida, blanca de Lleida para calçots, Babosa, morada de Amposta.',
toxico:'No confundas sus bulbos con los de narcisos u otras flores de jardín: son tóxicos y NO huelen a cebolla. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112. Tóxica para perros y gatos: si se la comen, al veterinario.'}}
);
window.PACKS.push({n:37,fecha:'2026-12-12 20:30',titulo:'Huerto 1: tomate, patata y cebolla',ids:['tomaquet','patata','ceba'],nota:'Empiezan los cultivos del huerto, con una pestaña nueva «Huerto»: calendario de siembra y cosecha, distancias, riego, vecinos, plagas y conservación. Ojo con las partes verdes de tomateras y patatas, que son tóxicas.'});

/* ===== HUERTO · Pack 38: enciam, pebrot, carbasso ===== */
window.NEWPL.push(
{id:'enciam',ca:'Enciam',es:'Lechuga',sci:'Lactuca sativa',fam:'Compuestas',col:'#f2e04a',risk:1,tags:['huerto','coc'],parts:'Hojas',harv:[1,2,3,4,5,6,7,8,9,10,11,12],flor:[6,7,8],
hab:'Cultivada en huertos y jardineras todo el año; en pleno verano, solo variedades de verano y a media sombra, porque sube a flor enseguida.',
keys:['Roseta de hojas tiernas, lisas o rizadas, verdes o rojizas, que puede cerrarse en cogollo','Al cortarla suelta un poco de LÁTEX blanco','Si se espiga, sube un tallo de hasta 1 m con hojas que abrazan el tallo','Flores en cabezuelas AMARILLAS pequeñas, como de diente de león'],
conf:'La lechuga silvestre venenosa (Lactuca virosa) y la lechuga borde (L. serriola) son altas, con hojas espinosas por el nervio de debajo y mucho látex amargo: no se comen. Las plántulas de lechuga se pueden confundir con malas hierbas: siembra en líneas y marca dónde.',
rec:'Corta la lechuga entera por la base cuando esté formada, o ve cogiendo hojas de fuera. Mejor por la mañana, con la planta fresca.',
prep:'Cruda, en ensalada. Lávala hoja a hoja con agua abundante.',
uses:'Verdura de hoja con mucha agua, fibra y vitaminas.',
cult:'Ver la pestaña Huerto.',
cul:'Los romanos la tomaban por la noche porque el látex de la lechuga espigada daba sueño.',
prec:'Lávala bien, hoja a hoja (tierra, babosas, huevos de insectos). Si se ha espigado y amarga, ya no está buena. Las lechugas de hoja verde oscura (romana, hoja de roble) aportan bastante vitamina K: si tomas Sintrom (acenocumarol) u otro anticoagulante de ese tipo, no las evites, pero toma cantidades parecidas cada semana y consulta a tu médico.',
prob:[],ci:{antic:'p'},
tr:{porte:['roseta','hierba'],flor:['amarilla'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{semillero:[1,2,3,4,5,6,7,8,9,10,11],siembra:[2,3,4,9,10],trasplante:[2,3,4,5,6,7,8,9,10,11],cosecha:[1,2,3,4,5,6,7,8,9,10,11,12],
sol:'Sol suave; en verano, media sombra (junto a tomateras o maíz).',suelo:'Suelto y fresco, con compost bien hecho.',
riego:'Frecuente y poco cada vez: la tierra siempre húmeda, sin encharcar. Riega por la mañana para que no pasen la noche mojadas.',
marco:'25–30 cm entre plantas y 30–35 cm entre filas.',necesita:'Sembrar poco y a menudo (cada 2–3 semanas) para tener lechugas sin parar.',
pasos:['Siembra muy superficial en semillero o bandeja: la semilla necesita luz para germinar.','Trasplanta cuando tenga 4–5 hojas, dejando el cuello por encima de la tierra (enterrado se pudre).','Riega justo después de plantar.','Escarda las malas hierbas cuando sean pequeñas.','En verano, siembra variedades de verano y ponlas a media sombra.'],
asociar:'zanahoria, rábano, cebolla, fresa, tomate (le da sombra en verano).',noasociar:'perejil, apio, girasol.',
rotacion:'Ciclo corto: sirve para aprovechar huecos entre cultivos más largos.',
plagas:['Babosas y caracoles: recógelos al anochecer o pon trampas de cerveza.','Pulgón: jabón potásico.','Mildiu: manchas amarillas arriba y moho gris debajo; no mojes las hojas.','Podredumbre del cuello: por plantar hondo o regar demasiado.','Subida a flor: por calor y días largos; se vuelve amarga.'],
cosechar:'Cuando el cogollo esté formado y firme, cortando por la base. En las de hoja suelta, coge las hojas de fuera y deja crecer el centro.',
conservar:'En la nevera, en una bolsa o táper con papel absorbente, 3–5 días.',
variedades:'Maravilla de verano, Meravella de quatre estacions, Romana, Trocadero, Hoja de roble, Iceberg, Llarga d\'hivern para invierno.',
toxico:'No es tóxica. Las lechugas silvestres (Lactuca virosa) sí lo son: no confundirlas.'}},
{id:'pebrot',ca:'Pebrotera (pebrot)',es:'Pimentera (pimiento)',sci:'Capsicum annuum',fam:'Solanáceas',col:'#f4f4ec',risk:1,tags:['huerto','coc'],parts:'Fruto',harv:[7,8,9,10,11],flor:[5,6,7,8,9],
hab:'Cultivada en huertos y macetas a pleno sol; muy sensible al frío.',
keys:['Planta ramificada de 40–80 cm, de tallos que se vuelven algo leñosos','Hojas ovaladas, enteras, lisas y brillantes','Flores BLANCAS pequeñas, de 5–6 pétalos, solas y colgantes','Frutos huecos con semillas planas en el centro, verdes que maduran a rojo, amarillo o naranja'],
conf:'El estramonio (Datura stramonium), MORTAL, sale como mala hierba en los huertos en verano: hojas grandes muy dentadas y malolientes, flor blanca en trompeta larga y fruto con espinas. Arráncalo con guantes.',
rec:'Corta los pimientos con tijera, dejando un trozo de rabillo, verdes (ya formados) o maduros (de color).',
prep:'Asado (escalivada), frito, en sofrito o crudo en ensalada. Los picantes, en poca cantidad.',
uses:'Muy rico en vitamina C, sobre todo maduro.',
cult:'Ver la pestaña Huerto.',
cul:'Llegó de América con Colón; el pimentón se hace moliendo pimientos secos.',
prec:'Las hojas no se comen. Al cortar pimientos PICANTES usa guantes y no te toques los ojos; que los niños no los muerdan.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['blanca'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{semillero:[1,2,3],trasplante:[4,5],cosecha:[7,8,9,10,11],
sol:'Pleno sol y calor.',suelo:'Rico, suelto y que drene bien; compost antes de plantar.',
riego:'Regular y al pie; la falta de agua al florecer hace caer las flores y da la «culata negra».',
marco:'40–50 cm entre plantas y 60–70 cm entre filas.',necesita:'Calor para germinar (20–25 °C) y una caña o hilo para que el peso no tumbe la planta.',
pasos:['Siembra en semillero en casa, en enero–marzo: tarda en nacer y necesita calor.','Pasa las plántulas a macetitas cuando tengan 2 hojas verdaderas.','Trasplanta al huerto en abril–mayo, cuando haga calor de verdad (noches por encima de 12 °C).','Pon una caña o hilo y ata los tallos cuando carguen fruto.','Acolcha con paja para guardar la humedad.'],
asociar:'albahaca, cebolla, zanahoria, lechuga, perejil.',noasociar:'judía, hinojo.',
rotacion:'No repitas pimiento, tomate, patata ni berenjena en el mismo sitio en 3–4 años.',
plagas:['Pulgón y mosca blanca: jabón potásico.','Araña roja con calor seco: riega el pasillo y aumenta la humedad.','Trips: transmiten el virus del bronceado (manchas en anillo); arranca las plantas enfermas.','Culata negra: mancha negra en la punta por riego irregular.','Caída de flores: por calor extremo o falta de agua.'],
cosechar:'Verdes cuando tengan su tamaño, o maduros cuando cambien de color (más dulces). Córtalos con tijera para no romper las ramas.',
conservar:'En la nevera, 1–2 semanas. Asados y pelados se congelan muy bien. Los picantes se secan colgados en ristra.',
variedades:'De Padrón, del Piquillo, Morro de vaca, Lamuyo, Italiano, Najerano, Bitxo (picante).',
toxico:'Las hojas y tallos, como en todas las solanáceas, no se comen. El picante (capsaicina) quema los ojos y la piel: guantes al manipular guindillas. El estramonio es MORTAL: si alguien lo ha comido, 112 (boca seca, pupilas dilatadas, confusión); también 91 562 04 20.'}},
{id:'carbasso',ca:'Carbassó',es:'Calabacín',sci:'Cucurbita pepo',fam:'Cucurbitáceas',col:'#f2b21a',risk:2,tags:['huerto','coc'],parts:'Fruto tierno y flores',harv:[6,7,8,9,10],flor:[5,6,7,8,9],
hab:'Cultivado en huertos a pleno sol en primavera y verano.',
keys:['Planta grande, de mata, con hojas enormes lobuladas, ásperas y a menudo con manchas plateadas','Rabillos huecos y pinchosos','Flores grandes AMARILLO naranja, en campana: las femeninas con un calabacín diminuto debajo','Frutos alargados, verdes, amarillos o con rayas'],
conf:'PELIGRO: un calabacín (o calabaza) AMARGO puede tener cucurbitacinas y provocar intoxicaciones graves; cocinarlo no las quita. Pasa sobre todo con semillas guardadas de plantas cruzadas con calabazas ornamentales, y también con calor, sequía o frutos pasados. Prueba un trocito crudo antes de cocinarlo: si amarga, escúpelo y tira todo el fruto.',
rec:'Corta los calabacines con 15–25 cm, con cuchillo, dejando un trozo de rabillo; cógelos cada 2–3 días.',
prep:'A la plancha, en crema, en tortilla, al horno o crudo en láminas. Las flores, rebozadas o rellenas.',
uses:'Verdura ligera, con mucha agua y poca energía.',
cult:'Ver la pestaña Huerto.',
cul:'El calabacín es una calabaza que se come tierna; la variedad italiana de fruto largo se difundió en el siglo XIX.',
prec:'Si un calabacín sabe AMARGO, no lo comas (ni cocinado): cucurbitacinas. No guardes semillas si hay calabazas ornamentales cerca. Las calabacitas decorativas no se comen.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['amarilla','naranja'],umb:['no'],hoja:['lobulada'],olor:['no'],cuad:['no'],def:['pica'],hab:['cultivada']},
huerto:{semillero:[3,4],siembra:[4,5,6],trasplante:[4,5],cosecha:[6,7,8,9,10],
sol:'Pleno sol.',suelo:'Muy rico: una buena palada de compost o estiércol bien hecho en cada hoyo.',
riego:'Abundante y al pie, sin mojar las hojas (oídio). Más con calor y fruto.',
marco:'80–100 cm entre plantas y 1 m entre filas: ocupa mucho.',necesita:'Abejas para polinizar; si no hay, poliniza a mano.',
pasos:['Siembra 2–3 semillas por hoyo, de canto, a 2–3 cm, cuando la tierra esté templada (abril–junio); deja la más fuerte.','O siembra en macetitas en marzo–abril y trasplanta sin romper el cepellón.','Acolcha alrededor con paja.','Si los calabacines pequeños se pudren y caen, poliniza a mano: pasa el polen de una flor masculina a la femenina por la mañana.','Cosecha a menudo: si dejas crecer los calabacines, la planta produce menos.'],
asociar:'maíz, judía, cebolla, capuchina, borraja.',noasociar:'patata, pepino (comparten plagas).',
rotacion:'No repitas calabacín, calabaza, pepino ni melón en el mismo sitio en 3 años.',
plagas:['Oídio: polvo blanco en las hojas a final de verano; quita las hojas peores y no mojes las hojas.','Pulgón y mosca blanca: jabón potásico.','Caída de frutos pequeños: falta de polinización; poliniza a mano.','Virus del mosaico: hojas abolladas y frutos deformes; arranca la planta.','Babosas en las plántulas.'],
cosechar:'Con 15–25 cm, tiernos y brillantes, cada 2–3 días en verano.',
conservar:'En la nevera, 1 semana. Rallado y escurrido, se congela para cremas.',
variedades:'Black Beauty, Grisette de Provence (gris claro), redondo de Niza, amarillo Gold Rush.',
toxico:'Si un calabacín o calabaza sabe AMARGO, escúpelo y tíralo: las cucurbitacinas provocan vómitos y diarrea fuertes. Ante una ingestión con síntomas: 91 562 04 20; si es grave, 112.'}}
);
window.PACKS.push({n:38,fecha:'2026-12-12 20:30',titulo:'Huerto 2: lechuga, pimiento y calabacín',ids:['enciam','pebrot','carbasso'],nota:'Lechuga casi todo el año, pimiento para el verano y calabacín, que no para de dar. Ojo: un calabacín AMARGO no se come.'});

/* ===== HUERTO · Pack 39: mongeta, blat-de-moro, albergina ===== */
window.NEWPL.push(
{id:'mongeta',ca:'Mongetera (mongeta)',es:'Judía, alubia',sci:'Phaseolus vulgaris',fam:'Leguminosas',col:'#f4f0f8',risk:2,tags:['huerto','coc'],parts:'Vainas tiernas (judía verde) o granos secos, siempre cocinados',harv:[6,7,8,9,10],flor:[5,6,7,8,9],
hab:'Cultivada en huertos de primavera y verano; las de enrame trepan por cañas.',
keys:['Planta de mata baja o trepadora que enrosca el tallo (de enrame)','Hojas de 3 folíolos ovalados y puntiagudos','Flores pequeñas en mariposa, blancas, lilas o rosadas','Vainas verdes, amarillas o moteadas con granos en forma de riñón'],
conf:'PELIGRO: las semillas del RICINO (Ricinus communis), MORTALES, parecen judías pintas. Son ovaladas (no en forma de riñón), muy brillantes, jaspeadas de gris y pardo, con un bultito blanco en una punta; la judía tiene la marca blanca en el centro de su lado curvo hacia dentro. El ricino es un arbusto de hojas grandes en mano y frutos con pinchos que crece silvestre en solares, rieras y la costa. Tampoco comas semillas de vainas de glicina o de lluvia de oro del jardín. Nunca guardes ni comas «judías» de origen dudoso.',
rec:'Judía verde: cuando la vaina esté tierna, antes de que se marquen los granos, cada 2–3 días. Judía seca: cuando las vainas estén secas y crujientes.',
prep:'SIEMPRE COCINADA: judía verde hervida o salteada; la seca, en remojo 8–12 horas, se tira el agua y se hierve a fuego fuerte al menos 10 minutos y luego hasta que esté tierna.',
uses:'Legumbre rica en proteína y fibra; la judía verde, verdura ligera.',
cult:'Ver la pestaña Huerto.',
cul:'La mongeta del ganxet, de grano blanco en forma de gancho, es típica del Vallès y el Maresme y se come con botifarra.',
prec:'CRUDAS son tóxicas (fitohemaglutinina): vómitos y diarrea fuertes. Cocínalas siempre a fuego vivo; la olla lenta a baja temperatura no basta.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['blanca','lila','rosa'],umb:['no'],hoja:['compuesta'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[4,5,6,7],cosecha:[6,7,8,9,10],
sol:'Pleno sol, protegida del viento.',suelo:'Suelto, sin encharcar y sin abono fresco: fija su propio nitrógeno.',
riego:'Regular, al pie y sin mojar las hojas; más abundante al florecer y formar vainas. No encharques: se pudren las raíces.',
marco:'De mata: golpes de 3–4 semillas cada 40 cm. De enrame: cada 50 cm, en filas a 70–80 cm, con cañas de 2–2,5 m.',necesita:'Cañas o red para las de enrame; tierra templada (más de 12 °C) para germinar.',
pasos:['Siembra directa de abril a julio, cuando la tierra esté templada, a 3–4 cm de profundidad.','Pon 3–4 semillas por golpe y no las riegues mucho hasta que nazcan (se pudren).','Coloca las cañas al sembrar, formando tiendas o en fila.','Aporca un poco cuando tengan 10–15 cm.','Cosecha las vainas tiernas a menudo: así la planta sigue dando.'],
asociar:'maíz (le sirve de tutor), calabaza, patata, zanahoria, lechuga, pepino.',noasociar:'cebolla, ajo, puerro, hinojo.',
rotacion:'Mejora el suelo: planta detrás tomates o coles. No repitas legumbres en el mismo sitio en 2–3 años.',
plagas:['Pulgón negro: colonias en las puntas; jabón potásico.','Araña roja con calor seco.','Roya: pústulas anaranjadas en las hojas; no mojes las hojas.','Antracnosis: manchas hundidas en las vainas; usa semilla sana.','Gorgojo en las judías secas: congélalas 3 días antes de guardarlas.'],
cosechar:'Verdes: con la vaina tierna y lisa, sin granos marcados. Secas: arranca las plantas con las vainas secas, déjalas secar a la sombra y desgrana.',
conservar:'Las verdes, 4–5 días en la nevera o escaldadas y congeladas. Las secas, en tarro cerrado tras congelarlas 3 días.',
variedades:'Mongeta del ganxet, de Santa Pau, Perona, Helda (plana), Bobby, Contender, Garrafal.',
toxico:'Crudas o poco hechas son tóxicas (fitohemaglutinina): hierve siempre a fuego fuerte. No confundas sus semillas con las del ricino, MORTALES. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112.'}},
{id:'blat-de-moro',ca:'Blat de moro',es:'Maíz',sci:'Zea mays',fam:'Gramíneas',col:'#f2e0a0',risk:1,tags:['huerto','coc'],parts:'Mazorcas (granos)',harv:[7,8,9,10],flor:[6,7,8],
hab:'Cultivado en huertos y grandes campos de regadío.',
keys:['Gramínea alta (1,5–3 m) de tallo grueso, macizo y con nudos','Hojas largas como cintas, con el nervio central blanco y el borde ondulado','Arriba, un penacho de flores masculinas; en las axilas, mazorcas envueltas en hojas con «barbas»','Raíces que salen de los nudos bajos y sujetan la caña'],
conf:'El sorgo de Alepo (Sorghum halepense), mala hierba de los regadíos, se parece de joven, pero es más fino, con rizomas y panículas abiertas; sus brotes jóvenes son tóxicos para el ganado.',
rec:'Maíz dulce: cuando las barbas estén secas y marrones y, al apretar un grano, salga líquido lechoso. Maíz de grano: cuando las hojas de la mazorca estén secas.',
prep:'Mazorca hervida o a la brasa; granos en ensalada; el de grano, para harina o palomitas (variedades especiales).',
uses:'Cereal y verdura de verano.',
cult:'Ver la pestaña Huerto.',
cul:'Llegó de América en el siglo XVI; en Cataluña se llamó «blat de moro» por ser un trigo extranjero.',
prec:'No comas mazorcas con moho (blanco, rosado, verdoso o negro): pueden tener micotoxinas, que no se van al cocinar. Las que tienen carbón (bultos grises que se vuelven polvo negro), tampoco.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['verde','amarilla'],umb:['no'],hoja:['lineal'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[4,5,6],cosecha:[7,8,9,10],
sol:'Pleno sol.',suelo:'Profundo y muy rico: es muy exigente en abono.',
riego:'Abundante, sobre todo cuando salen el penacho y las barbas: si falta agua entonces, las mazorcas salen con huecos.',
marco:'25–30 cm entre plantas y 70–80 cm entre filas, siempre en BLOQUE de al menos 4 filas.',necesita:'Plantar en bloque (no en una sola fila): el viento lleva el polen del penacho a las barbas.',
pasos:['Siembra directa de abril a junio, con la tierra templada, 2 semillas por golpe a 4–5 cm.','Deja la planta más fuerte cuando tengan 10 cm.','Aporca cuando tengan 30–40 cm para que no las tumbe el viento.','Riega mucho en la floración.','El maíz dulce, lejos de otros maíces (se cruzan y pierde el dulzor).'],
asociar:'judía (trepa por la caña), calabaza (cubre el suelo), pepino, guisante, melón.',noasociar:'tomate (comparten el gusano de la mazorca).',
rotacion:'Muy exigente: detrás, siembra legumbres para recuperar la tierra.',
plagas:['Taladro: orugas dentro de la caña y la mazorca; al acabar, tritura los restos y entiérralos o llévalos al compost.','Gusano de la mazorca: come los granos de la punta.','Pulgón en el penacho.','Carbón del maíz: bultos grises que se vuelven polvo negro; arráncalos antes de que se abran.','Pájaros y jabalíes: protege las mazorcas.'],
cosechar:'Dulce: barbas secas y marrones, mazorca llena y grano lechoso al apretarlo; cómelo cuanto antes. De grano: deja secar en la planta.',
conservar:'El dulce pierde el azúcar en horas: cocínalo el mismo día o escáldalo y congélalo. El de grano, seco y desgranado, en sitio seco.',
variedades:'Dulce: Golden Bantam, Sweet Nugget; de palomitas: Pop corn.',
toxico:'Las mazorcas con moho pueden tener micotoxinas: tíralas.'}},
{id:'albergina',ca:'Albergínia',es:'Berenjena',sci:'Solanum melongena',fam:'Solanáceas',col:'#b08ad8',risk:1,tags:['huerto','coc'],parts:'Fruto, cocinado',harv:[7,8,9,10],flor:[6,7,8,9],
hab:'Cultivada en huertos a pleno sol; necesita mucho calor.',
keys:['Mata de 50–100 cm, con hojas grandes, ovaladas, algo onduladas y aterciopeladas','A menudo, pequeños PINCHOS en tallos, nervios y cáliz','Flores LILA en estrella con un cono amarillo, solas o en grupitos','Frutos grandes, morados (o blancos, rayados), con el cáliz pinchoso'],
conf:'PELIGRO: la manzana de Sodoma (Solanum linnaeanum), arbusto silvestre de la costa, tiene flores lila iguales y hojas recortadas llenas de PINCHOS amarillos, y frutos redondos verdes que se vuelven amarillos: son tóxicos.',
rec:'Corta las berenjenas con tijera cuando tengan su tamaño y la piel brille; si la piel pierde el brillo, ya tienen semillas duras y amargan.',
prep:'Siempre cocinada: escalivada, al horno, rellena, frita o en samfaina.',
uses:'Verdura de verano con mucha fibra.',
cult:'Ver la pestaña Huerto.',
cul:'Llegó de la India a través de los árabes; la escalivada catalana la asa con pimiento y cebolla.',
prec:'Mejor cocinada: cruda es indigesta y lleva algo de alcaloides, como todas las solanáceas. Las hojas no se comen. Cuidado con los pinchos del cáliz al cosechar.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['lila'],umb:['no'],hoja:['entera','lobulada'],olor:['no'],cuad:['no'],def:['espinas'],hab:['cultivada']},
huerto:{semillero:[1,2,3],trasplante:[4,5],cosecha:[7,8,9,10],
sol:'Pleno sol y mucho calor.',suelo:'Rico y profundo, con compost.',
riego:'Regular y abundante en verano, sin encharcar; al pie.',
marco:'50–60 cm entre plantas y 80 cm entre filas.',necesita:'Calor para germinar (25 °C) y un tutor cuando cargue frutos.',
pasos:['Siembra en semillero caliente en enero–marzo; tarda en nacer.','Trasplanta en abril–mayo, con noches templadas.','Pon un tutor y ata la planta.','Deja 5–6 frutos por planta en las variedades grandes.','Cosecha a menudo, antes de que la piel pierda el brillo.'],
asociar:'judía, albahaca, lechuga, tagetes.',noasociar:'patata y tomate (comparten plagas y enfermedades).',
rotacion:'No repitas berenjena, tomate, patata ni pimiento en el mismo sitio en 3–4 años.',
plagas:['Escarabajo de la patata: recógelo a mano.','Araña roja y mosca blanca con calor seco.','Pulgón: jabón potásico.','Pulguilla: agujeritos en hojas jóvenes.','Verticilosis: la planta se marchita de un lado; arranca y rota.'],
cosechar:'Con el tamaño de la variedad y la piel brillante; córtalas con tijera, con un trozo de rabillo. Cuidado con los pinchos.',
conservar:'En un sitio fresco o en la nevera, pocos días. Asadas y peladas, se congelan.',
variedades:'Negra de Barbentane, Black Beauty, Listada de Gandía, Blanca, Almagro (pequeña, para encurtir).',
toxico:'Las hojas y tallos, como en todas las solanáceas, no se comen. No confundir con la manzana de Sodoma, de frutos amarillos tóxicos. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112.'}}
);
window.PACKS.push({n:39,fecha:'2026-12-12 21:00',titulo:'Huerto 3: judía, maíz y berenjena',ids:['mongeta','blat-de-moro','albergina'],nota:'Judías (siempre cocinadas), maíz plantado en bloque y berenjenas para la escalivada. Ojo: las semillas de ricino parecen judías y son mortales.'});

/* ===== HUERTO · Pack 40: pastanaga, cogombre, bleda ===== */
window.NEWPL.push(
{id:'pastanaga',ca:'Pastanaga',es:'Zanahoria',sci:'Daucus carota subsp. sativus',fam:'Apiáceas (umbelíferas)',col:'#f4f2ea',risk:2,tags:['huerto','coc'],parts:'Raíz',harv:[1,5,6,7,8,9,10,11,12],flor:[5,6,7],
hab:'Cultivada en huertos de suelo suelto; la zanahoria silvestre es muy común en cunetas y prados.',
keys:['Roseta de hojas muy divididas, como plumas finas, con los RABILLOS PELUDOS; al estrujarlas huelen a zanahoria','Raíz gruesa, naranja (o morada, amarilla, blanca)','El segundo año, tallo PELUDO con una umbela blanca plana, a menudo con una florecilla PÚRPURA en el centro','Brácteas recortadas bajo la umbela; al madurar, la umbela se cierra como un nido'],
conf:'PELIGRO MORTAL: la CICUTA (Conium maculatum) y el perejil de perro (Aethusa cynapium), de la misma familia, nacen en huertos, márgenes y solares, a veces DENTRO de la línea de zanahorias. Cuando se arranca la zanahoria aún no hay tallo: mira las hojas y huele. La zanahoria tiene los rabillos con PELILLOS ásperos y, al estrujar una hoja, huele a zanahoria. La cicuta es toda LISA, sin pelos, a menudo con MANCHAS PÚRPURA en la base de los rabillos, y huele a ratón. El perejil de perro es liso, de hojas verde oscuro muy brillantes por debajo, y huele mal. El segundo año, el tallo lo confirma: peludo en la zanahoria, liso y con manchas en la cicuta. Ante la duda, no la comas.',
rec:'Arranca las zanahorias cuando tengan el grosor de un dedo (tiernas) o más; afloja la tierra antes con una horca si está dura.',
prep:'Cruda rallada, al vapor, en guisos, cremas o pasteles.',
uses:'Raíz rica en betacarotenos y fibra.',
cult:'Ver la pestaña Huerto.',
cul:'Las zanahorias antiguas eran moradas o amarillas; la naranja se seleccionó en los Países Bajos en el siglo XVII.',
prec:'NO recojas «zanahorias silvestres» ni ninguna umbelífera del campo para comer: la cicuta y el perejil de perro, MORTALES, se les parecen mucho. También pueden nacer entre tus zanahorias: arranca solo las de tu línea que tengan los rabillos peludos y huelan a zanahoria. La raíz blanca no es prueba: la de la cicuta también lo es.',
prob:[],ci:{},
tr:{porte:['roseta','hierba'],flor:['blanca'],umb:['si'],hoja:['dividida'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada','ruderal']},
huerto:{siembra:[2,3,4,5,6,7,8,9],cosecha:[1,5,6,7,8,9,10,11,12],
sol:'Sol o media sombra ligera.',suelo:'Muy suelto, profundo y SIN piedras ni estiércol fresco: si no, las raíces se tuercen y se bifurcan.',
riego:'Mantén la tierra húmeda hasta que nazcan (tardan 2–3 semanas); luego, regular. El riego irregular las agrieta.',
marco:'Aclara a 5–8 cm entre plantas; filas a 25–30 cm.',necesita:'Paciencia al germinar y aclarar a tiempo.',
pasos:['Siembra directa en surcos de 1 cm, mezclando la semilla con arena para repartirla mejor.','Siembra unos rabanitos en la misma línea: nacen antes y marcan el surco.','Mantén la tierra húmeda (un saco de arpillera encima ayuda) hasta que nazcan.','Aclara en dos veces hasta dejarlas a 5–8 cm; las que arrancas ya se comen.','Aporca un poco para que el cuello no se ponga verde.'],
asociar:'cebolla y puerro (se protegen de sus moscas), lechuga, rábano, tomate.',noasociar:'eneldo, perejil, apio (misma familia y plagas).',
rotacion:'No repitas zanahoria ni otras umbelíferas en el mismo sitio en 3 años.',
plagas:['Mosca de la zanahoria: galerías en la raíz; asóciala con cebolla o puerro, cubre con malla fina y aclara al atardecer.','Pulgón en las hojas.','Raíces bifurcadas: suelo pedregoso o con estiércol fresco.','Raíces agrietadas: riego irregular.'],
cosechar:'A los 3–4 meses de sembrar, desde que tengan el grosor de un dedo. Afloja la tierra antes de tirar de las hojas.',
conservar:'Sin las hojas, en la nevera 2–3 semanas; o en un cajón con arena en un sitio fresco todo el invierno.',
variedades:'Nantesa, Chantenay, Danvers, Parisina (redonda, para maceta), morada y amarilla.',
toxico:'La zanahoria no es tóxica, pero sus parientes silvestres sí: CICUTA y perejil de perro, MORTALES. No comas umbelíferas del campo. Si alguien ha comido una umbelífera dudosa: 112 enseguida; también 91 562 04 20.'}},
{id:'cogombre',ca:'Cogombre',es:'Pepino',sci:'Cucumis sativus',fam:'Cucurbitáceas',col:'#f2d21a',risk:1,tags:['huerto','coc'],parts:'Fruto tierno',harv:[6,7,8,9],flor:[5,6,7,8,9],
hab:'Cultivado en huertos en verano, rastrero o en espaldera.',
keys:['Planta trepadora o rastrera con zarcillos','Hojas grandes, ásperas, en forma de corazón con 3–5 picos','Flores AMARILLAS en estrella de 5 pétalos; las femeninas con un pepinito detrás','Frutos alargados, verdes, lisos o con verrugas y pinchitos'],
conf:'PELIGRO: el cohombrillo amargo (Ecballium elaterium), muy común en solares, cunetas y la costa, es una mata rastrera SIN zarcillos, de hojas grises, gruesas y ásperas, con pepinillos PELUDOS de 4–5 cm que al madurar EXPLOTAN lanzando semillas y jugo. Es tóxico y quema los ojos y la piel. NUNCA pongas su jugo en la nariz «para la sinusitis»: ha causado hinchazones graves de garganta. No lo toques.',
rec:'Corta los pepinos tiernos, antes de que amarilleen, con tijera; cógelos cada 2 días.',
prep:'Crudo en ensalada, gazpacho o encurtido.',
uses:'Verdura fresca con mucha agua.',
cult:'Ver la pestaña Huerto.',
cul:'Viene de la India; los pepinillos en vinagre son variedades pequeñas cosechadas muy jóvenes.',
prec:'Si un pepino sabe muy AMARGO, no lo comas (cucurbitacinas). No confundir con el cohombrillo amargo silvestre.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['lobulada'],olor:['no'],cuad:['no'],def:['pica'],hab:['cultivada']},
huerto:{semillero:[3,4],siembra:[4,5,6],trasplante:[4,5],cosecha:[6,7,8,9],
sol:'Pleno sol, resguardado del viento.',suelo:'Rico y suelto, con compost.',
riego:'Abundante y REGULAR, al pie: la sed vuelve amargos los pepinos.',
marco:'40–50 cm entre plantas en espaldera; 1 m si va rastrero. Filas a 1 m.',necesita:'Malla o espaldera de 1,5–2 m: así los frutos salen rectos y limpios.',
pasos:['Siembra 2–3 semillas por golpe a 2 cm cuando la tierra esté templada (abril–junio), o en macetitas y trasplanta sin romper el cepellón.','Guía los tallos hacia la malla; se agarran con los zarcillos.','Acolcha con paja.','Riega con regularidad, sin mojar las hojas.','Cosecha a menudo: los pepinos grandes paran la producción.'],
asociar:'judía, maíz, lechuga, eneldo, girasol.',noasociar:'patata, aromáticas fuertes (salvia), calabacín junto a él (comparten plagas).',
rotacion:'No repitas cucurbitáceas en el mismo sitio en 3 años.',
plagas:['Oídio: polvo blanco en las hojas.','Mildiu: manchas amarillas angulosas con humedad.','Pulgón, araña roja y mosca blanca.','Frutos amargos o deformes: falta de agua o calor excesivo.'],
cosechar:'Verdes y tiernos, de 15–20 cm (pepinillos de 5–8 cm), antes de que amarilleen.',
conservar:'En la parte menos fría de la nevera, 1 semana; en vinagre, meses.',
variedades:'Marketmore, Holandés largo, Corto español, pepinillo de Bourbonne para encurtir.',
toxico:'Pepinos muy amargos: no los comas. El cohombrillo amargo silvestre es tóxico e irritante: si te salpica los ojos, lávalos 15 minutos con agua. Ante una ingestión: 91 562 04 20; si se hincha la garganta o hay mucha afectación, 112.'}},
{id:'bleda',ca:'Bleda',es:'Acelga',sci:'Beta vulgaris var. cicla',fam:'Amarantáceas',col:'#c8d8a0',risk:1,tags:['huerto','coc'],parts:'Hojas y pencas',harv:[1,2,3,4,5,6,9,10,11,12],flor:[5,6,7],
hab:'Cultivada en huertos casi todo el año; la acelga silvestre (Beta maritima) crece en la costa.',
keys:['Roseta de hojas grandes, brillantes y abolladas','Pencas (nervios centrales) anchas, blancas, amarillas o rojas','El segundo año, tallo alto con espigas de florecillas verdes','Semillas en glomérulos rugosos con varias semillas cada uno'],
conf:'Las hojas del RUIBARBO (Rheum), de penca roja como algunas acelgas, son TÓXICAS: del ruibarbo solo se comen los tallos. Las hojas de ruibarbo son más anchas, de borde ondulado y casi redondas.',
rec:'Corta las hojas de fuera por la base, dejando el centro: la planta seguirá dando meses.',
prep:'Hervidas con patata, salteadas con pasas y piñones, en tortilla o canelones; las pencas, rebozadas.',
uses:'Verdura de hoja con hierro, calcio, fibra y vitaminas.',
cult:'Ver la pestaña Huerto.',
cul:'Es la misma especie que la remolacha y el azúcar de remolacha: seleccionada por la hoja en vez de por la raíz.',
prec:'Tiene oxalatos: con piedras de riñón de oxalato, con moderación. Nitratos: a menores de 1 año, no les des acelgas ni espinacas (si van en un puré, menos de la quinta parte); de 1 a 3 años, no más de una ración al día; y a ningún niño con una infección de estómago. Cocinadas, a la nevera si se comen ese día; si no, congélalas. Mucha vitamina K: si tomas Sintrom (acenocumarol) u otro anticoagulante de ese tipo, no la evites, pero toma cantidades parecidas cada semana y consulta a tu médico.',
prob:[],ci:{ren:'p',antic:'p'},
tr:{porte:['roseta','hierba'],flor:['verde'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{semillero:[2,3,8,9],siembra:[3,4,8,9,10],trasplante:[3,4,9,10,11],cosecha:[1,2,3,4,5,6,9,10,11,12],
sol:'Sol o media sombra.',suelo:'Rico, con compost, y fresco.',
riego:'Regular: la tierra húmeda sin encharcar.',
marco:'30–40 cm entre plantas y 40–50 cm entre filas.',necesita:'Poco: es de las más fáciles y productivas del huerto.',
pasos:['Siembra en semillero o directa (2–3 semillas por golpe: cada «semilla» es un glomérulo con varias).','Aclara o trasplanta dejando la mejor planta.','Riega y escarda con regularidad.','Cosecha hoja a hoja desde fuera.','Arráncala cuando suba a flor (el segundo año).'],
asociar:'cebolla, lechuga, judía, coles.',noasociar:'espinaca y remolacha juntas (mismas plagas).',
rotacion:'Ciclo largo pero poco exigente: buen relleno entre cultivos de verano.',
plagas:['Pulgón negro en el envés.','Minador: galerías claras dentro de la hoja; arranca las hojas afectadas.','Cercospora: manchas redondas con borde rojizo.','Caracoles y babosas.','Subida a flor: por frío o en el segundo año.'],
cosechar:'Hoja a hoja desde fuera, cuando tengan 20–30 cm, con la penca entera.',
conservar:'En la nevera, en bolsa, 3–5 días. Escaldada, se congela bien.',
variedades:'Verde de penca blanca, Amarilla de Lyon, Bressane (penca ancha), de penca roja o arcoíris (Bright Lights).',
toxico:'Las hojas de RUIBARBO son tóxicas (oxalatos en exceso): no las confundas con acelgas rojas. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112.'}}
);
window.PACKS.push({n:40,fecha:'2026-12-12 21:30',titulo:'Huerto 4: zanahoria, pepino y acelga',ids:['pastanaga','cogombre','bleda'],nota:'Zanahorias de suelo suelto, pepinos en espaldera y acelgas casi todo el año. Ojo: la cicuta se parece a la zanahoria silvestre, y el cohombrillo amargo de los solares es tóxico.'});

/* ===== HUERTO · Pack 41: carbassa, pesol, melo ===== */
window.NEWPL.push(
{id:'carbassa',ca:'Carbassera (carbassa)',es:'Calabaza',sci:'Cucurbita maxima, C. moschata, C. ficifolia',fam:'Cucurbitáceas',col:'#f2a020',risk:2,tags:['huerto','coc'],parts:'Fruto maduro, semillas y flores',harv:[9,10,11],flor:[6,7,8,9],
hab:'Cultivada en huertos y márgenes de campos; rastrera, ocupa mucho espacio.',
keys:['Planta rastrera de tallos largos que echan raíces y zarcillos','Hojas enormes, redondeadas o algo lobuladas, ásperas','Flores grandes AMARILLO naranja en campana','Frutos grandes y duros: naranjas, verdes, grises o color crema'],
conf:'La nueza (Bryonia dioica), trepadora silvestre de setos, es de la misma familia: hojas lobuladas más pequeñas, flores verdosas pequeñas y bayas ROJAS, muy tóxicas, como toda la planta. Las calabazas de adorno tampoco se comen.',
rec:'Cosecha cuando el rabillo esté seco y como de corcho y la piel tan dura que la uña no la marque; corta con 5–10 cm de rabillo.',
prep:'Al horno, en crema, en guisos, en buñuelos o dulces; las pipas, tostadas.',
uses:'Fruto rico en betacarotenos y fibra; se guarda todo el invierno.',
cult:'Ver la pestaña Huerto.',
cul:'Con la carbassa de cabell d\'àngel (C. ficifolia) se hace el relleno de las ensaïmades y las cocas.',
prec:'Si una calabaza sabe AMARGA, no la comas: cucurbitacinas. Las calabazas de adorno no se comen.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['amarilla','naranja'],umb:['no'],hoja:['lobulada','entera'],olor:['no'],cuad:['no'],def:['pica'],hab:['cultivada']},
huerto:{semillero:[3,4],siembra:[4,5],trasplante:[4,5],cosecha:[9,10,11],
sol:'Pleno sol.',suelo:'Muy rico: un buen montón de compost o estiércol hecho en cada hoyo.',
riego:'Abundante y al pie mientras crece; menos al final, cuando maduran los frutos.',
marco:'1,5–2 m entre plantas y 2 m entre filas: ocupa mucho.',necesita:'Espacio, abono y una tabla o paja bajo cada fruto para que no se pudra.',
pasos:['Siembra 2–3 semillas por hoyo en abril–mayo, sobre un montoncito de compost; deja la mejor.','Acolcha con paja todo alrededor.','Guía los tallos donde no molesten; echan raíces en los nudos.','Deja 2–4 frutos por planta en las variedades grandes.','Pon una tabla o paja bajo cada calabaza.'],
asociar:'maíz y judía (las «tres hermanas»), capuchina.',noasociar:'patata.',
rotacion:'No repitas cucurbitáceas en el mismo sitio en 3 años.',
plagas:['Oídio: polvo blanco en las hojas a final de verano.','Pulgón y mosca blanca.','Podredumbre del fruto que toca la tierra húmeda.','Caída de frutos pequeños: falta de polinización; poliniza a mano.'],
cosechar:'Antes de las heladas, cuando el rabillo esté seco y la piel muy dura, con 5–10 cm de rabillo.',
conservar:'Déjalas curar 1–2 semanas al sol; luego, en un sitio fresco y seco, sin tocarse, duran meses (las de piel dura, hasta la primavera).',
variedades:'Violín o Butternut (moschata), Potimarron (Hokkaido), Totanera, de cabell d\'àngel (C. ficifolia), Cacahuete.',
toxico:'Las calabazas AMARGAS (cucurbitacinas) y las de adorno no se comen. La nueza silvestre, de bayas rojas, es muy tóxica. Ante una ingestión con síntomas: 91 562 04 20; si es grave, 112.'}},
{id:'pesol',ca:'Pèsol',es:'Guisante',sci:'Pisum sativum',fam:'Leguminosas',col:'#f6f4ee',risk:1,tags:['huerto','coc'],parts:'Granos tiernos y vainas (tirabeque)',harv:[3,4,5,6],flor:[2,3,4,5],
hab:'Cultivado en huertos en otoño e invierno en el litoral y en primavera en el interior.',
keys:['Planta trepadora de tallos huecos, azulados y lisos','Hojas de 1–3 pares de folíolos que acaban en ZARCILLOS, con 2 ESTÍPULAS muy grandes en la base','Flores BLANCAS (o violáceas en algunas variedades) en mariposa','Vainas verdes lisas con granos redondos'],
conf:'PELIGRO: el guisante de olor (Lathyrus odoratus), flor de jardín, tiene las mismas flores en mariposa pero perfumadas y de colores vivos, tallos con ALAS y vainas peludas: sus semillas son TÓXICAS. Las almortas y otros Lathyrus también lo son en cantidad. OJO también con las vainas de GLICINA (aterciopeladas, grises y colgantes) y de LLUVIA DE ORO (Laburnum, de racimos amarillos colgantes), de jardines y pérgolas: parecen de guisante o de judía y sus semillas son tóxicas, sobre todo para los niños.',
rec:'Coge las vainas cuando estén llenas pero verdes y brillantes; los tirabeques, planos, antes de que se marquen los granos.',
prep:'Crudos muy tiernos o cocinados: con jamón, en arroces, sopas y menestras; el pèsol del Maresme, salteado.',
uses:'Legumbre tierna rica en proteína, fibra y vitaminas.',
cult:'Ver la pestaña Huerto.',
cul:'Con guisantes descubrió Mendel, en el siglo XIX, las leyes de la herencia.',
prec:'No confundir con el guisante de olor del jardín ni con las vainas de glicina o de lluvia de oro: sus semillas son tóxicas.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['blanca','lila'],umb:['no'],hoja:['compuesta'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[1,2,3,10,11,12],cosecha:[3,4,5,6],
sol:'Sol o media sombra; prefiere el fresco.',suelo:'Suelto y sin abono fresco: fija su propio nitrógeno.',
riego:'Moderado; más al florecer y llenar las vainas. No encharques.',
marco:'Semillas cada 5 cm en líneas dobles; 50–60 cm entre líneas.',necesita:'Malla, cañas o ramas de 1–1,5 m para las de enrame.',
pasos:['En el litoral, siembra de octubre a febrero; en el interior y la montaña, en primavera.','Siembra a 3–4 cm, una semilla cada 5 cm (remojarlas 12 horas acelera la nascencia).','Protege la siembra de los pájaros con una red.','Pon la malla o las ramas cuando tengan 10 cm.','Cosecha a menudo para que sigan floreciendo.'],
asociar:'zanahoria, lechuga, rábano, nabo, maíz.',noasociar:'ajo, cebolla, puerro.',
rotacion:'Mejora el suelo: detrás, siembra tomates o calabacines. No repitas legumbres en 3 años.',
plagas:['Pájaros: se comen semillas y brotes; cubre con red.','Pulgón verde en las puntas.','Oídio a final de primavera: polvo blanco.','Sitona: mordiscos en media luna en el borde de las hojas.','Gorgojo del guisante en los granos secos.'],
cosechar:'Vainas llenas, verdes y brillantes; si amarillean, el grano se endurece y pierde dulzor. Tirabeques: planos y tiernos.',
conservar:'Desgranados, en la nevera 2–3 días (pierden azúcar rápido). Escaldados 2 minutos, se congelan muy bien.',
variedades:'Pèsol garrofal y de la floreta del Maresme (Llavaneres), Lincoln, Teléfono (alto), Tirabeque.',
toxico:'No confundir con el guisante de olor (Lathyrus odoratus) ni con las vainas de glicina o de lluvia de oro del jardín: sus semillas son tóxicas. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112.'}},
{id:'melo',ca:'Meló',es:'Melón',sci:'Cucumis melo',fam:'Cucurbitáceas',col:'#f2d21a',risk:1,tags:['huerto','coc'],parts:'Fruto maduro',harv:[7,8,9],flor:[5,6,7,8],
hab:'Cultivado en huertos y campos con mucho sol y calor.',
keys:['Planta rastrera con zarcillos y tallos ásperos','Hojas redondeadas, con 3–5 lóbulos suaves, ásperas y peludas','Flores AMARILLAS pequeñas en estrella','Frutos grandes, de piel lisa, verde moteada («piel de sapo») o con red (cantalupo)'],
conf:'PELIGRO: la coloquíntida (Citrullus colocynthis), silvestre en arenales del sureste peninsular, da frutos como melones pequeños o sandías rayadas, muy AMARGOS y tóxicos (purgante violento). Sus hojas están muy recortadas.',
rec:'Cosecha cuando huela a melón, la base ceda un poco al apretar y, en los cantalupos, el rabillo se agriete y se suelte solo.',
prep:'Crudo, solo o con jamón; en sopas frías.',
uses:'Fruta de verano con mucha agua y potasio.',
cult:'Ver la pestaña Huerto.',
cul:'El «meló de tot l\'any» o piel de sapo se guardaba colgado en redes hasta Navidad.',
prec:'Lava la piel antes de cortarlo (bacterias de la tierra). Si un melón está muy AMARGO, no lo comas.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['lobulada'],olor:['no'],cuad:['no'],def:['pica'],hab:['cultivada']},
huerto:{semillero:[3,4],siembra:[4,5],trasplante:[4,5,6],cosecha:[7,8,9],
sol:'Pleno sol y calor.',suelo:'Rico, suelto y que drene bien.',
riego:'Profundo y regular mientras crece; REDUCE el riego cuando los frutos empiecen a madurar: salen más dulces y no se agrietan.',
marco:'1 m entre plantas y 1,5–2 m entre filas.',necesita:'Calor: la tierra por encima de 16 °C para germinar.',
pasos:['Siembra en macetitas en marzo–abril (en casa) o directa en abril–mayo, 2–3 semillas por golpe.','Trasplanta sin romper el cepellón cuando haga calor estable.','Despunta el tallo principal tras la 4.ª–5.ª hoja para que eche brazos laterales, que son los que dan frutos.','Deja 3–4 melones por planta.','Pon una tabla o paja bajo cada fruto.'],
asociar:'maíz, girasol, rábano, lechuga.',noasociar:'patata, pepino y calabaza (comparten plagas).',
rotacion:'No repitas cucurbitáceas en el mismo sitio en 3 años.',
plagas:['Oídio: polvo blanco en las hojas.','Pulgón, araña roja y mosca blanca.','Fusariosis: la planta se marchita de golpe; rota y no encharques.','Caracoles en las plántulas y frutos rajados por riego irregular.'],
cosechar:'Cuando huela, la base ceda un poco y el rabillo se agriete (cantalupo) o la piel tome un tono amarillento (piel de sapo).',
conservar:'Cantalupo y Galia, pocos días; piel de sapo, semanas o meses en un sitio fresco, colgado o sin tocarse.',
variedades:'Piel de sapo, Amarillo, Tendral, Cantalupo, Galia, Meló de tot l\'any.',
toxico:'No es tóxico. No confundir con la coloquíntida silvestre, de frutos amargos y tóxicos. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112.'}}
);
window.PACKS.push({n:41,fecha:'2026-12-12 22:00',titulo:'Huerto 5: calabaza, guisante y melón',ids:['carbassa','pesol','melo'],nota:'Calabazas para todo el invierno, guisantes de otoño en el litoral y melones de verano. Ojo con el guisante de olor del jardín y con la nueza de bayas rojas: son tóxicos.'});

/* ===== HUERTO 2 · Pack 42: porro, espinac, fava ===== */
window.NEWPL.push(
{id:'porro',ca:'Porro',es:'Puerro',sci:'Allium porrum (A. ampeloprasum)',fam:'Amarilidáceas',col:'#eaeef0',risk:1,tags:['huerto','coc'],parts:'Tallo blanco (falso tallo) y hojas tiernas',harv:[1,2,3,4,10,11,12],flor:[6,7],
hab:'Cultivado en huertos de otoño e invierno; el puerro silvestre (ajo porro) crece en márgenes y viñas.',
keys:['Hojas PLANAS, largas, verde azuladas, dobladas en V y dispuestas en abanico','Falso tallo blanco y grueso formado por las vainas de las hojas','Huele a cebolla o ajo al cortarlo','El segundo año, tallo alto con una bola de florecillas rosadas o blancas'],
conf:'PELIGRO: las hojas de NARCISO también son planas y verde azuladas, y se han cocinado por error como puerros o ajetes. No huelen a cebolla. Antes de cocinar, corta y huele: si no huele a cebolla o ajo, no es puerro. Haz la prueba con las manos limpias y con cada hoja: si ya tienes olor a ajo en los dedos, te engañará.',
rec:'Arranca los puerros cuando tengan 2–3 cm de grosor, aflojando antes la tierra con una horca.',
prep:'En cremas (vichyssoise), sofritos, caldos, al horno o a la brasa.',
uses:'Verdura de invierno muy versátil.',
cult:'Ver la pestaña Huerto.',
cul:'Es uno de los símbolos de Gales; en Cataluña es básico en caldos y escudellas.',
prec:'Tóxico para perros y gatos, como toda la familia de la cebolla. Lávalo bien entre las hojas: guarda tierra.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['rosa','blanca'],umb:['si'],hoja:['lineal'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{semillero:[2,3,4,8,9],trasplante:[5,6,7,10,11],cosecha:[1,2,3,4,10,11,12],
sol:'Sol.',suelo:'Profundo, suelto y con compost bien hecho.',
riego:'Regular, sobre todo en verano tras el trasplante.',
marco:'12–15 cm entre plantas y 30–40 cm entre filas.',necesita:'Plantarlo hondo y aporcarlo para que blanquee.',
pasos:['Siembra en semillero en febrero–abril (para otoño–invierno) o en agosto–septiembre (para primavera).','Trasplanta cuando tenga el grosor de un lápiz, recortando un poco las raíces y la punta de las hojas.','Plántalo en hoyos de 15 cm hechos con un palo, sin rellenarlos: el riego los llena de tierra.','Aporca 2–3 veces para alargar la parte blanca.','Riega y escarda con regularidad.'],
asociar:'zanahoria (se protegen de sus moscas), apio, fresa, lechuga.',noasociar:'judía, guisante, haba.',
rotacion:'No repitas puerro, cebolla ni ajo en el mismo sitio en 3 años.',
plagas:['Mosca minadora del puerro: galerías y pupas marrones dentro del fuste en otoño; cubre con malla fina en septiembre–octubre.','Polilla del puerro: galerías en las hojas; malla.','Trips en verano seco: hojas plateadas.','Roya: pústulas anaranjadas; evita el exceso de abono y riego por encima.'],
cosechar:'Desde que tenga 2–3 cm de grosor; en el litoral aguanta en la tierra todo el invierno.',
conservar:'En la nevera 1–2 semanas; en la tierra, hasta que suba a flor.',
variedades:'Carentan, Monstruoso de Elbeuf (de otoño), Bleu de Solaise (de invierno, aguanta el frío).',
toxico:'Las hojas de NARCISO se han confundido con puerros: son tóxicas y no huelen a cebolla. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112. Tóxico para perros y gatos.'}},
{id:'espinac',ca:'Espinac',es:'Espinaca',sci:'Spinacia oleracea',fam:'Amarantáceas',col:'#d8e0c0',risk:1,tags:['huerto','coc'],parts:'Hojas',harv:[1,2,3,4,5,10,11,12],flor:[4,5,6],
hab:'Cultivada en huertos en otoño, invierno y primavera; con calor y días largos sube a flor.',
keys:['Roseta de hojas tiernas verde oscuro, lisas o abolladas, en forma de punta de flecha u ovaladas','Rabillos largos y carnosos','Al espigarse, florecillas verdes diminutas en las axilas','Semillas lisas o con pinchos, según la variedad'],
conf:'PELIGRO: la MANDRÁGORA (Mandragora autumnalis), MORTAL, se ha comido por error como espinaca, acelga o borraja en España e Italia, a veces comprada suelta o salida en el propio huerto. Es una roseta perenne pegada al suelo, sin tallo, de hojas grandes (hasta unos 30 cm), arrugadas y onduladas, que se estrechan hasta un rabillo CORTO y ancho; rebrota cada otoño de una raíz gruesa y de septiembre a febrero da flores violeta en el centro, y luego bayas amarillas. La espinaca nace de la semilla que sembraste, en su línea, y sus hojas tiernas tienen un RABILLO LARGO y fino. Si una «espinaca» no tiene rabillo largo o rebrota de una raíz gruesa, no la comas.',
rec:'Corta las hojas de fuera a medida que crecen, o la planta entera por la base antes de que se espigue.',
prep:'Cruda (brotes tiernos) en ensalada; salteada con pasas y piñones, en tortilla, cremas o canelones.',
uses:'Verdura de hoja con hierro, ácido fólico y vitamina K.',
cult:'Ver la pestaña Huerto.',
cul:'Llegó de Persia a Al-Ándalus; los árabes la llamaron «la reina de las verduras».',
prec:'Tiene oxalatos: con piedras de riñón de oxalato, con moderación. Nitratos: a menores de 1 año no les des espinacas (si van en un puré, menos de la quinta parte); de 1 a 3 años, no más de una ración al día; y a ningún niño con una infección de estómago. Cocinadas, a la nevera si se comen ese día; si no, congélalas. Mucha vitamina K: si tomas Sintrom (acenocumarol) u otro anticoagulante de ese tipo, no la evites, pero toma cantidades parecidas cada semana y consulta a tu médico.',
prob:[],ci:{ren:'p',antic:'p'},
tr:{porte:['roseta','hierba'],flor:['verde'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[2,3,9,10,11],cosecha:[1,2,3,4,5,10,11,12],
sol:'Sol o media sombra; prefiere el fresco.',suelo:'Rico en compost y fresco.',
riego:'Regular: la tierra siempre algo húmeda.',
marco:'Aclara a 10–15 cm entre plantas; filas a 25–30 cm.',necesita:'Sembrar en otoño o a finales de invierno: en verano se espiga.',
pasos:['Siembra directa a 2 cm, en líneas, de septiembre a noviembre o en febrero–marzo.','Aclara cuando tengan 3–4 hojas; las que quitas ya se comen.','Riega con regularidad.','Cosecha las hojas de fuera para alargar la producción.','Cuando empiece a espigar, córtala entera.'],
asociar:'fresa, rábano, judía, col, lechuga.',noasociar:'acelga y remolacha (mismas plagas).',
rotacion:'Ciclo corto: buena para huecos de otoño e invierno.',
plagas:['Mildiu: manchas amarillas arriba y moho gris debajo con tiempo húmedo.','Pulgón en el envés.','Minador: galerías claras en la hoja.','Subida a flor por calor y días largos.'],
cosechar:'Hojas de fuera desde que tengan 10–15 cm, o la planta entera antes de espigar.',
conservar:'En la nevera, en bolsa, 3–4 días. Escaldada, se congela muy bien.',
variedades:'Gigante de invierno, Viroflay, Matador, Butterflay.',
toxico:'No confundir con la MANDRÁGORA, mortal: roseta de hojas grandes y arrugadas, casi sin rabillo, que rebrota de una raíz gruesa. Si tras comer verdura aparecen pupilas dilatadas, boca seca, cara roja, confusión o alucinaciones: 112; también 91 562 04 20.'}},
{id:'fava',ca:'Fava',es:'Haba',sci:'Vicia faba',fam:'Leguminosas',col:'#f2f2f2',risk:2,tags:['huerto','coc'],parts:'Granos tiernos (y vainas muy tiernas)',harv:[3,4,5],flor:[1,2,3,4],
hab:'Cultivada en huertos y campos de otoño a primavera; muy típica del litoral catalán.',
keys:['Planta erguida de 60–120 cm, de tallo CUADRADO y hueco','Hojas de 2–3 pares de folíolos ovalados, gruesos y verde azulados, sin zarcillos','Flores BLANCAS con una gran mancha NEGRA en las alas, muy perfumadas','Vainas gruesas y carnosas con granos grandes y planos dentro de un forro blanco algodonoso'],
conf:'El altramuz amargo (Lupinus), cultivado y asilvestrado, tiene semillas que crudas son TÓXICAS: es fácil distinguirlo por sus hojas en mano de 5–9 folíolos y sus espigas de flores azules, blancas o amarillas.',
rec:'Cosecha las vainas cuando estén llenas pero el grano siga tierno y verde, con la «uña» (la marca por donde se une a la vaina) aún verde o blanquecina: si se vuelve negra, ya está duro.',
prep:'Tiernas, a la catalana (con butifarra negra, panceta y menta), salteadas o en tortilla; peladas y escaldadas.',
uses:'Legumbre rica en proteína y fibra.',
cult:'Ver la pestaña Huerto.',
cul:'Las «faves a la catalana» son plato de primavera; antes, la haba seca alimentaba a toda Europa.',
prec:'FAVISMO: las personas con déficit de G6PD (frecuente en el Mediterráneo) pueden sufrir una anemia grave por comer habas, sobre todo crudas, o incluso por respirar su polen. Si en la familia hay favismo, no las tomes ni las cultives.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['blanca'],umb:['no'],hoja:['compuesta'],olor:['no'],cuad:['si'],def:['no'],hab:['cultivada']},
huerto:{siembra:[10,11,12,1],cosecha:[3,4,5],
sol:'Sol.',suelo:'Casi cualquiera, sin encharcar; no necesita abono (fija nitrógeno).',
riego:'Poco: las lluvias de invierno suelen bastar; riega al florecer si hay sequía.',
marco:'Golpes de 2–3 semillas cada 25–30 cm, en filas a 60–70 cm.',necesita:'Despuntar las puntas al cuajar las primeras vainas.',
pasos:['Siembra en octubre–enero en el litoral (en primavera en la montaña), a 4–5 cm de profundidad.','Aporca un poco cuando tengan 20 cm.','Cuando se formen las primeras vainas, corta la punta de cada tallo: frena el pulgón negro y engorda las vainas (las puntas se comen salteadas).','Pon cañas y cuerda si hace mucho viento.','Cosecha escalonadamente.'],
asociar:'patata, lechuga, espinaca, maíz.',noasociar:'ajo, cebolla, puerro.',
rotacion:'Mejora el suelo: detrás, tomates o calabacines. No repitas legumbres en 3 años.',
plagas:['Pulgón negro en las puntas: despunta y usa jabón potásico.','Jopo (Orobanche): planta parásita sin hojas que sale junto a las habas; arráncala antes de que suelte semillas.','Mancha de chocolate y roya con humedad.','Pájaros y ratones en la siembra.'],
cosechar:'Vainas llenas con el grano tierno; si la «uña» del grano se vuelve negra, ya está dura.',
conservar:'Desgranadas, en la nevera 2 días; escaldadas, se congelan. Las secas, en tarro tras congelarlas 3 días.',
variedades:'Muchamiel, Aguadulce, Reina mora.',
toxico:'FAVISMO: en personas con déficit de G6PD, comer habas (crudas o cocidas) o estar en un campo de habas en flor puede causar una anemia grave entre unas horas y 1–2 días después: cansancio, palidez, piel u ojos amarillos, orina oscura. También puede afectar a un bebé con el déficit si la madre que le da el pecho come habas. Si aparece: urgencias o 112; también 91 562 04 20. No comas semillas de siembra compradas en sobre: pueden ir tratadas con fungicidas (suelen estar teñidas de rosa, rojo o azul).'}}
);
window.PACKS.push({n:42,fecha:'2026-12-17 18:45',titulo:'Huerto 6: puerro, espinaca y haba',ids:['porro','espinac','fava'],nota:'Tres cultivos de otoño e invierno. Ojo: las hojas de narciso se confunden con puerros, y las habas son peligrosas para quien tiene favismo.'});

/* ===== HUERTO 2 · Pack 43: col, broquil, coliflor ===== */
window.NEWPL.push(
{id:'col',ca:'Col',es:'Col (repollo)',sci:'Brassica oleracea var. capitata',fam:'Crucíferas',col:'#e6f0d8',risk:1,tags:['huerto','coc'],parts:'Cogollo de hojas (la «cabeza»)',harv:[1,2,3,6,7,10,11,12],flor:[3,4,5],
hab:'Cultivada en huertos, sobre todo de otoño e invierno; su antepasada silvestre vive en acantilados de la costa atlántica.',
keys:['Hojas grandes, gruesas, lisas y verde azuladas, con una capa de cera (el agua resbala en gotas)','Las hojas del centro se aprietan en una cabeza redonda y dura','Nervio central blanco y grueso','Si se deja, al segundo año da espigas de flores AMARILLAS de 4 pétalos en cruz'],
conf:'En el huerto no tiene confusiones peligrosas. Ojo con las coles ornamentales de jardinería (rosetas blancas, rosas o moradas): son de la misma especie pero se tratan con productos que no están pensados para comer.',
rec:'Corta la cabeza por la base con un cuchillo cuando esté dura y apretada al tacto.',
prep:'Cruda en ensaladas (col lombarda, coleslaw), hervida con patata (trinxat), en escudella, salteada o fermentada (chucrut).',
uses:'Verdura de invierno con vitamina C, vitamina K y fibra.',
cult:'Ver la pestaña Huerto.',
cul:'El trinxat de la Cerdanya se hace con col de invierno, patata y panceta; la col era la verdura de invierno de toda Europa.',
prec:'Mucha vitamina K: si tomas Sintrom (acenocumarol) u otro anticoagulante de ese tipo, no la evites, pero toma cantidades parecidas cada semana y no cambies de golpe; consulta a tu médico. Puede dar gases.',
prob:[],ci:{antic:'p'},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{semillero:[2,3,6,7],trasplante:[4,8,9],cosecha:[1,2,3,6,7,10,11,12],
sol:'Sol.',suelo:'Rico, con mucho compost, que retenga la humedad; no le gusta el suelo ácido.',
riego:'Regular y abundante; sin dejar que se seque.',
marco:'50 cm entre plantas y 60 cm entre filas.',necesita:'Mucho abono y riego constante.',
pasos:['Siembra en semillero: en febrero–marzo (cosecha de verano) o en junio–julio (cosecha de invierno).','Trasplanta con 4–6 hojas, enterrando el tallo hasta las primeras hojas.','Riega bien y aporca un poco para que no se tumbe.','Revisa el envés de las hojas cada semana: quita huevos amarillos y orugas.','Cosecha cuando la cabeza esté dura.'],
asociar:'apio, lechuga, cebolla, remolacha, plantas aromáticas (alejan a la mariposa de la col).',noasociar:'otras coles seguidas en el mismo sitio, fresa.',
rotacion:'No repitas coles, brócoli, coliflor, nabo ni rábano en el mismo sitio en 3–4 años (hernia de la col).',
plagas:['Oruga de la col (mariposa blanca): huevos amarillos en el envés; quítalos a mano, cubre con malla o usa Bacillus thuringiensis.','Pulgón ceroso gris en el cogollo.','Altica: agujeritos en las hojas jóvenes con calor.','Hernia de la col: raíces hinchadas y planta mustia; rotación larga y encalar si el suelo es ácido.'],
cosechar:'Cuando la cabeza esté dura; si llueve mucho estando madura, puede rajarse.',
conservar:'Entera, en un lugar fresco o en la nevera, 2–3 semanas; quita las hojas de fuera al usarla.',
variedades:'Corazón de buey (puntiaguda), Copenhague, Col de Milán (hoja rizada), Lombarda (morada).',
toxico:'No es tóxica. Vitamina K: con Sintrom o similares, cantidades constantes y consulta médica.'}},
{id:'broquil',ca:'Bròquil',es:'Brócoli',sci:'Brassica oleracea var. italica',fam:'Crucíferas',col:'#dfead2',risk:1,tags:['huerto','coc'],parts:'Pella de botones florales (cerrada) y brotes laterales',harv:[1,2,3,5,10,11,12],flor:[2,3,4,5],
hab:'Cultivado en huertos de otoño e invierno.',
keys:['Planta de 60–90 cm con tallo grueso y hojas verde azuladas con cera, lobuladas en la base','En lo alto, una pella verde oscuro de botones florales cerrados, apretados en ramilletes','Tras cortarla salen brotes laterales más pequeños','Si se pasa, los botones se abren en flores AMARILLAS de 4 pétalos en cruz'],
conf:'No tiene confusiones peligrosas. Lo importante es cosecharlo a tiempo: con los botones amarilleando o abiertos ya está duro y amargo.',
rec:'Corta la pella central con unos 10 cm de tallo cuando esté firme y los botones bien cerrados; luego ve cogiendo los brotes laterales.',
prep:'Al vapor o hervido pocos minutos, salteado con ajo, al horno o en cremas. El tallo pelado también se come.',
uses:'Verdura con vitamina C, K y ácido fólico.',
cult:'Ver la pestaña Huerto.',
cul:'Viene del sur de Italia («broccoli» significa «brotecitos»); en catalán, «bròquil».',
prec:'Mucha vitamina K: con Sintrom (acenocumarol) u otro anticoagulante de ese tipo, toma cantidades parecidas cada semana y consulta a tu médico. Puede dar gases.',
prob:[],ci:{antic:'p'},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['lobulada'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{semillero:[1,2,6,7,8],trasplante:[3,7,8,9],cosecha:[1,2,3,5,10,11,12],
sol:'Sol.',suelo:'Rico en compost, fresco y bien drenado.',
riego:'Regular; la falta de agua hace pellas pequeñas.',
marco:'40–50 cm entre plantas y 60–70 cm entre filas.',necesita:'Abono abundante y cosechar a tiempo.',
pasos:['Siembra en semillero en junio–agosto (cosecha de otoño–invierno) o en enero–febrero (cosecha de primavera).','Trasplanta con 4–6 hojas, enterrando el tallo hasta las primeras hojas.','Riega con regularidad y aporca cuando crezca.','Vigila orugas y pulgón cada semana.','Corta la pella central y deja la planta: dará brotes laterales varias semanas.'],
asociar:'apio, lechuga, cebolla, remolacha, aromáticas.',noasociar:'otras crucíferas seguidas en el mismo sitio, fresa.',
rotacion:'No repitas crucíferas en el mismo sitio en 3–4 años.',
plagas:['Oruga de la col: huevos amarillos en el envés; malla o Bacillus thuringiensis.','Pulgón ceroso gris dentro de la pella: lávala bien en agua con sal.','Altica en verano.','Subida a flor con calor: cosecha antes.'],
cosechar:'Con la pella firme y los botones cerrados, antes de que amarilleen.',
conservar:'En la nevera, en bolsa, 3–5 días. Escaldado 2–3 min, se congela muy bien.',
variedades:'Calabrés, De Cicco, Romanesco (entre brócoli y coliflor, en espirales).',
toxico:'No es tóxico. Vitamina K: con Sintrom o similares, cantidades constantes y consulta médica.'}},
{id:'coliflor',ca:'Coliflor',es:'Coliflor',sci:'Brassica oleracea var. botrytis',fam:'Crucíferas',col:'#f5f2e6',risk:1,tags:['huerto','coc'],parts:'Pella blanca (inflorescencia sin abrir)',harv:[1,2,3,10,11,12],flor:[3,4,5],
hab:'Cultivada en huertos de otoño e invierno; es la crucífera más exigente.',
keys:['Planta grande de hojas largas, verde azuladas, con cera y nervio blanco','En el centro, una pella BLANCA y compacta, como una nube granulada','Las hojas interiores se curvan sobre la pella y la tapan','Si se pasa, la pella se abre, se alarga y acaba dando flores amarillas'],
conf:'No tiene confusiones peligrosas. Si la pella amarillea, se abre o tiene manchas negras o moho, está pasada: quita las partes estropeadas o tírala si el moho está extendido.',
rec:'Corta la pella con unas cuantas hojas alrededor cuando esté blanca, firme y aún apretada (15–20 cm).',
prep:'Hervida o al vapor, gratinada con bechamel, al horno con especias, rebozada o en encurtidos.',
uses:'Verdura de invierno con vitamina C y K.',
cult:'Ver la pestaña Huerto.',
cul:'Seleccionada en el Mediterráneo oriental; muy cultivada en el Baix Llobregat y el Maresme.',
prec:'Vitamina K: con Sintrom (acenocumarol) u otro anticoagulante de ese tipo, toma cantidades parecidas cada semana y consulta a tu médico. Puede dar gases.',
prob:[],ci:{antic:'p'},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{semillero:[5,6,7],trasplante:[7,8,9],cosecha:[1,2,3,10,11,12],
sol:'Sol.',suelo:'Muy rico en compost, profundo y que retenga humedad.',
riego:'Abundante y constante: un parón de riego o de crecimiento da pellas pequeñas y sueltas.',
marco:'60 cm entre plantas y 70 cm entre filas.',necesita:'Mucho abono, riego constante y tapar la pella.',
pasos:['Siembra en semillero en mayo–julio.','Trasplanta joven, con 4–5 hojas, sin dejar que se endurezca en el semillero.','Riega y abona con regularidad; aporca.','Cuando la pella tenga 5–8 cm, dobla o ata las hojas por encima para que siga blanca.','Revísala cada pocos días y córtala firme.'],
asociar:'apio, lechuga, cebolla, remolacha, aromáticas.',noasociar:'otras crucíferas seguidas en el mismo sitio, fresa.',
rotacion:'No repitas crucíferas en el mismo sitio en 3–4 años.',
plagas:['Oruga de la col: malla o Bacillus thuringiensis.','Pulgón ceroso gris.','Falta de boro: tallo hueco y pella parda; añade compost.','Pella amarilla o abierta por sol, calor o por cosechar tarde.'],
cosechar:'Pella blanca, firme y cerrada; se pasa en pocos días.',
conservar:'En la nevera, con sus hojas, 1 semana. En ramilletes escaldados, se congela.',
variedades:'Bola de nieve, Romanesco, coliflores moradas y naranjas.',
toxico:'No es tóxica. Vitamina K: con Sintrom o similares, cantidades constantes y consulta médica.'}}
);
window.PACKS.push({n:43,fecha:'2026-12-17 18:40',titulo:'Huerto 7: col, brócoli y coliflor',ids:['col','broquil','coliflor'],nota:'Las tres coles de invierno. No tienen confusiones peligrosas; atención a la vitamina K si se toma Sintrom.'});

/* ===== HUERTO 2 · Pack 44: rave, remolatxa, api ===== */
window.NEWPL.push(
{id:'rave',ca:'Rave',es:'Rábano',sci:'Raphanus sativus',fam:'Crucíferas',col:'#f6e0e4',risk:1,tags:['huerto','coc'],parts:'Raíz engrosada (y hojas tiernas)',harv:[1,3,4,5,6,10,11,12],flor:[3,4,5,6],
hab:'Cultivado en huertos casi todo el año menos en pleno verano; el rábano silvestre (Raphanus raphanistrum) es una mala hierba común.',
keys:['Roseta de hojas ásperas, con pelillos, divididas en lóbulos con uno grande en la punta','Raíz engrosada roja, blanca, rosa o negra, que asoma por encima de la tierra','Sabor picante','Si se espiga, flores blancas o lila pálido de 4 pétalos en cruz con venas oscuras, y vainas gruesas'],
conf:'No tiene confusiones peligrosas. Cógelo a tiempo: si se pasa, queda hueco, esponjoso y muy picante.',
rec:'Arráncalo cuando la raíz tenga 2–3 cm (los redondos), a las 3–5 semanas de sembrar.',
prep:'Crudo en ensaladas o con mantequilla y sal; encurtido; las hojas tiernas, en sopa o salteadas.',
uses:'Hortaliza rápida, buena para empezar a sembrar con niños.',
cult:'Ver la pestaña Huerto.',
cul:'Ya se cultivaba en el antiguo Egipto; las vainas tiernas también se comen en Asia.',
prec:'Su sabor picante puede molestar a estómagos delicados.',
prob:[],ci:{},
tr:{porte:['roseta','hierba'],flor:['blanca','lila'],umb:['no'],hoja:['lobulada'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[2,3,4,5,9,10,11],cosecha:[1,3,4,5,6,10,11,12],
sol:'Sol o media sombra.',suelo:'Suelto, sin piedras y sin estiércol fresco.',
riego:'Regular: con sequía se vuelve fibroso y muy picante.',
marco:'Aclara a 3–5 cm entre plantas; filas a 15–20 cm.',necesita:'Riego regular y cosechar pronto.',
pasos:['Siembra directa a 1 cm, en líneas, cada 2–3 semanas para tener siempre.','Aclara al salir dejando 3–5 cm entre plantas.','Riega a menudo y poco.','Arráncalos a las 3–5 semanas.','Evita sembrar en julio y agosto: se espigan.'],
asociar:'lechuga, zanahoria (marca la línea y sale antes), espinaca, guisante.',noasociar:'otras crucíferas seguidas en el mismo sitio.',
rotacion:'Ciclo muy corto: rellena huecos entre otros cultivos; no repitas crucíferas en 3 años.',
plagas:['Altica (pulguilla): agujeritos en las hojas; riega y cubre con malla.','Mosca de la col: galerías en la raíz.','Raíz hueca o rajada: cosecha tardía o riego irregular.','Subida a flor con calor y días largos.'],
cosechar:'Pronto: los redondos con 2–3 cm; los largos de invierno, más grandes.',
conservar:'Sin hojas, en la nevera, 1–2 semanas.',
variedades:'Redondo rojo, Medio largo punta blanca, Rábano negro de invierno.',
toxico:'No es tóxico.'}},
{id:'remolatxa',ca:'Remolatxa',es:'Remolacha',sci:'Beta vulgaris var. conditiva',fam:'Amarantáceas',col:'#f0d8e0',risk:1,tags:['huerto','coc'],parts:'Raíz engrosada y hojas',harv:[5,6,7,8,9,10,11,12],flor:[5,6,7],
hab:'Cultivada en huertos de primavera a otoño; pariente cercana de la acelga.',
keys:['Hojas como de acelga pero más pequeñas, verde oscuro con nervios y rabillos ROJOS','Raíz redonda o alargada, rojo oscuro, que asoma por encima de la tierra','Al cortarla, anillos más claros y jugo rojo que mancha','Cada «semilla» es un grumo que da varias plantitas'],
conf:'PELIGRO: la hierba carmín (Phytolacca americana), invasora en riberas, solares y márgenes de Cataluña, tiene tallos ROJOS y sus brotes tiernos pueden parecer hojas de remolacha o de acelga roja. TODA la planta es tóxica (raíz, hojas, tallos y bayas, sobre todo verdes). Se distingue porque sus hojas salen a lo largo de un TALLO alto y ramificado, no de una roseta; son enteras, lisas y en punta, sin penca carnosa; su raíz es BLANCA por dentro, nunca roja, y da racimos de bayas negro-moradas. Come solo las remolachas de tu línea de siembra.',
rec:'Arráncala cuando tenga el tamaño de una pelota de tenis (5–8 cm), sin dejar que se haga leñosa.',
prep:'Hervida o asada entera con piel (para que no pierda color), en ensaladas, cremas, hummus o encurtida. Las hojas, como acelgas.',
uses:'Hortaliza dulce con ácido fólico, potasio y fibra.',
cult:'Ver la pestaña Huerto.',
cul:'Sus hermanas son la acelga y la remolacha azucarera, de la que se saca el azúcar en Europa.',
prec:'Puede teñir de rojo la orina y las heces: no es sangre y no es grave. Las hojas tienen oxalatos, como las acelgas: con piedras de riñón de oxalato, con moderación. Las hojas tienen nitratos, como las acelgas: a menores de 1 año no se las des (si van en un puré, menos de la quinta parte); de 1 a 3 años, no más de una ración al día, y a ningún niño con una infección de estómago. Tienen mucha vitamina K: con Sintrom o similares, cantidades parecidas cada semana y consulta a tu médico.',
prob:[],ci:{ren:'p',antic:'p'},
tr:{porte:['roseta','hierba'],flor:['verde'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[2,3,4,5,6,7,8,9],cosecha:[5,6,7,8,9,10,11,12],
sol:'Sol o media sombra.',suelo:'Suelto, profundo y con compost viejo; sin estiércol fresco.',
riego:'Regular; con sequía se vuelve dura y fibrosa.',
marco:'Aclara a 8–10 cm entre plantas; filas a 30 cm.',necesita:'Aclarar bien: cada grumo da varias plantas.',
pasos:['Remoja las semillas una noche.','Siembra directa a 2 cm, de febrero a septiembre en el litoral.','Aclara cuando tengan 3–4 hojas dejando una planta cada 8–10 cm (las que quitas, en ensalada).','Riega con regularidad y escarda.','Cosecha a los 2–3 meses.'],
asociar:'lechuga, cebolla, col, judía de mata.',noasociar:'espinaca y acelga seguidas (mismas plagas).',
rotacion:'No la repitas con acelga ni espinaca en el mismo sitio en 3 años.',
plagas:['Cercospora: manchas redondas pardas con borde rojo en las hojas.','Pulgón negro.','Pájaros y caracoles en las plantas jóvenes.','Corazón negro por falta de boro.'],
cosechar:'Con 5–8 cm de diámetro; tirando de las hojas tras aflojar la tierra.',
conservar:'Corta las hojas dejando 3 cm de rabillo; en la nevera, semanas. En invierno, en arena en lugar fresco.',
variedades:'Detroit (redonda), Cilíndrica, Chioggia (con anillos rosas y blancos).',
toxico:'No es tóxica. No la confundas con la HIERBA CARMÍN (Phytolacca): tallos rojos, hojas a lo largo del tallo, raíz blanca y racimos de bayas negras; TODA la planta es tóxica. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112.'}},
{id:'api',ca:'Api',es:'Apio',sci:'Apium graveolens var. dulce',fam:'Umbelíferas',col:'#e8f0d8',risk:2,tags:['huerto','coc'],parts:'Pencas (rabillos de las hojas) y hojas',harv:[1,7,8,9,10,11,12],flor:[6,7,8],
hab:'Cultivado en huertos; el apio silvestre crece en lugares húmedos y salinos de la costa.',
keys:['Hojas compuestas de folíolos anchos y dentados, verde brillante','Rabillos (pencas) gruesos, carnosos, con costillas y SIN manchas','Fuerte olor a apio al frotarla (el olor solo no basta: el nabo del diablo, mortal, huele parecido)','El segundo año, umbelas pequeñas de flores blanco verdosas'],
conf:'PELIGRO MORTAL: la CICUTA (Conium maculatum) y el nabo del diablo (Oenanthe crocata, de acequias y lugares húmedos, sobre todo en el oeste peninsular) son umbelíferas de hojas parecidas. El OLOR NO SIRVE para descartarlas: el nabo del diablo huele agradable, a perejil o a apio. La cicuta tiene las hojas MUY divididas, como de perejil fino, los rabillos delgados y huecos, a menudo con MANCHAS PÚRPURA, y huele a ratón. El nabo del diablo tiene un racimo de raíces como nabos pequeños y su jugo se vuelve amarillo. El apio del huerto tiene pencas GRUESAS y carnosas, con costillas, y folíolos anchos. Come solo el apio que plantaste tú, en su línea; nunca recojas «apio» silvestre ni ninguna umbelífera del campo o de una acequia.',
rec:'Corta las pencas de fuera a medida que crezcan, o la planta entera por la base.',
prep:'Crudo en ensaladas y con salsas; en sofritos, caldos, cremas y guisos. Las hojas, para dar aroma.',
uses:'Hortaliza aromática con potasio y fibra.',
cult:'Ver la pestaña Huerto.',
cul:'En la Antigüedad se usaba en coronas de los vencedores de los Juegos Ístmicos.',
prec:'ALERGIA: el apio es uno de los 14 alérgenos que deben declararse en las etiquetas; puede dar reacciones graves. Al manipularlo al sol, sobre todo si está enfermo o mohoso, puede quemar la piel (fotosensibilidad): usa guantes y lávate.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['blanca'],umb:['si'],hoja:['compuesta'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{semillero:[2,3,4],trasplante:[5,6],cosecha:[1,7,8,9,10,11,12],
sol:'Sol o media sombra en verano.',suelo:'Muy rico en compost y siempre húmedo.',
riego:'Abundante y constante: es planta de lugares húmedos; con sequía las pencas se vuelven fibrosas y huecas.',
marco:'30 cm entre plantas y 40 cm entre filas.',necesita:'Mucha agua y abono; semillero paciente (tarda en nacer).',
pasos:['Siembra en semillero en febrero–abril; la semilla es diminuta: apenas la cubras y mantenla húmeda.','Tarda 2–3 semanas en nacer; repica a macetitas.','Trasplanta en mayo–junio con 5–6 hojas, sin enterrar el cogollo.','Riega mucho y abona.','Si quieres pencas blancas, envuélvelas con cartón 2–3 semanas antes de cosechar.'],
asociar:'puerro, col, tomate, judía.',noasociar:'zanahoria, perejil, chirivía (mismas plagas).',
rotacion:'No lo repitas con otras umbelíferas en el mismo sitio en 3 años.',
plagas:['Mosca del apio: galerías y manchas pardas en las hojas.','Septoriosis: manchas pardas con puntitos negros.','Babosas y caracoles.','Pencas huecas por falta de riego.'],
cosechar:'Pencas de fuera a medida que crecen, o toda la planta cuando esté hecha.',
conservar:'En la nevera, envuelto, 2 semanas; las pencas mustias se recuperan en agua fría.',
variedades:'Verde de Pascal, Dorado, Tall Utah. El apio nabo es otra variedad (var. rapaceum) que se cultiva por la raíz.',
toxico:'No confundir con la CICUTA ni con el NABO DEL DIABLO, mortales; el nabo del diablo huele a perejil o apio, así que el olor no basta. Ante una ingestión: 112; también 91 562 04 20. Alérgeno frecuente; puede quemar la piel al sol.'}}
);
window.PACKS.push({n:44,fecha:'2026-12-17 18:55',titulo:'Huerto 8: rábano, remolacha y apio',ids:['rave','remolatxa','api'],nota:'Tres cultivos de raíz y de penca. Ojo: la cicuta se parece al apio, y la hierba carmín, de tallos rojos, a la remolacha.'});

/* ===== HUERTO 2 · Pack 45: sindria, cigro, gira-sol ===== */
window.NEWPL.push(
{id:'sindria',ca:'Síndria',es:'Sandía',sci:'Citrullus lanatus',fam:'Cucurbitáceas',col:'#f6dcdc',risk:1,tags:['huerto','coc'],parts:'Fruto (pulpa)',harv:[7,8,9],flor:[6,7,8],
hab:'Cultivada en huertos y campos de verano, en tierras cálidas y soleadas.',
keys:['Planta rastrera con zarcillos y tallos largos y peludos','Hojas verde grisáceo, MUY recortadas en lóbulos profundos','Flores amarillas pequeñas (2–3 cm)','Frutos grandes y redondos u ovalados, verdes lisos o con rayas, de pulpa roja o amarilla'],
conf:'PELIGRO: la coloquíntida (Citrullus colocynthis), silvestre en arenales del sureste, es pariente de la sandía y tiene hojas casi iguales, pero da frutos pequeños (como una naranja), rayados o amarillos, muy AMARGOS y tóxicos. Si una sandía sabe amarga, no la comas.',
rec:'Está madura cuando el zarcillo junto al rabillo se seca, la mancha donde toca el suelo se vuelve amarilla y al golpearla suena hueca.',
prep:'Fresca, en gazpacho de sandía, granizados o ensalada con feta y menta. La corteza blanca se encurte.',
uses:'Fruta de verano muy rica en agua.',
cult:'Ver la pestaña Huerto.',
cul:'Originaria de África; los árabes la difundieron por la península. Sus pipas tostadas se comen en muchos países.',
prec:'Mucho azúcar en grandes cantidades: con diabetes, con moderación. Una sandía AMARGA puede ser tóxica: tírala.',
prob:[],ci:{diab:'p'},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['lobulada','dividida'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{semillero:[3,4],trasplante:[4,5],siembra:[5],cosecha:[7,8,9],
sol:'Pleno sol y mucho calor.',suelo:'Suelto, arenoso y rico en compost viejo.',
riego:'Abundante al crecer; menos cuando los frutos engordan y casi nada al madurar (si no, pierden sabor y se rajan).',
marco:'1–1,5 m entre plantas y 2 m entre filas.',necesita:'Calor, espacio y un riego que se va reduciendo.',
pasos:['Siembra en semillero con calor en marzo–abril, o directa en mayo, a 2–3 cm.','Trasplanta cuando no haya riesgo de frío, con 3–4 hojas.','Acolcha el suelo con paja para que los frutos no toquen la tierra húmeda.','Deja 2–3 frutos por planta.','Reduce el riego al madurar.'],
asociar:'maíz, lechuga al principio.',noasociar:'otras cucurbitáceas en el mismo sitio (comparten enfermedades), patata.',
rotacion:'No repitas cucurbitáceas en el mismo sitio en 3–4 años (fusariosis).',
plagas:['Oídio: polvillo blanco en las hojas.','Pulgón y araña roja con calor seco.','Fusariosis: la planta se marchita de golpe; rotación o plantas injertadas.','Frutos rajados por riegos fuertes al madurar.'],
cosechar:'Zarcillo seco, mancha amarilla abajo y sonido hueco.',
conservar:'Entera, en lugar fresco, 2–3 semanas; cortada, tapada en la nevera, 3–4 días.',
variedades:'Sugar Baby (pequeña, oscura), Crimson Sweet (rayada), sandías sin pepitas.',
toxico:'No confundir con la COLOQUÍNTIDA, de frutos pequeños muy amargos: tóxica. Si una sandía es amarga, no la comas. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112.'}},
{id:'cigro',ca:'Cigró',es:'Garbanzo',sci:'Cicer arietinum',fam:'Leguminosas',col:'#f2ead6',risk:1,tags:['huerto','coc'],parts:'Semillas (secas o verdes)',harv:[5,6,7],flor:[4,5,6],
hab:'Cultivado en campos de secano y en huertos; aguanta bien la sequía.',
keys:['Planta baja (30–60 cm), ramosa, cubierta de pelillos glandulares pegajosos','Hojas compuestas de 11–17 folíolos pequeños y dentados','Flores sueltas, pequeñas, blancas o lila','Vainas hinchadas y peludas con 1–2 semillas con «pico»'],
conf:'PELIGRO: el espantalobos (Colutea arborescens), arbusto común en Cataluña, tiene vainas hinchadas como globos de papel que gustan a los niños: sus semillas son tóxicas. Es un arbusto de flores amarillas, y sus vainas son grandes y transparentes, con muchas semillas.',
rec:'Para secos, arranca las plantas cuando estén secas y amarillas y las vainas suenen; para verdes, coge las vainas llenas aún verdes.',
prep:'Secos, en remojo 12 h y bien cocidos: cocido, escudella, garbanzos con espinacas, hummus, faláfel. Verdes, tostados o salteados.',
uses:'Legumbre rica en proteína, fibra e hierro.',
cult:'Ver la pestaña Huerto.',
cul:'Uno de los primeros cultivos de la humanidad; en Cataluña, los «cigrons» con bacalao o en la escudella.',
prec:'Los secos se comen siempre remojados y bien cocidos. Pueden dar gases. Alergia a legumbres en algunas personas. Los pelillos de la planta tienen un ácido que irrita la piel: usa manga larga al cosechar.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['blanca','lila'],umb:['no'],hoja:['compuesta'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[2,3],cosecha:[5,6,7],
sol:'Pleno sol.',suelo:'Cualquiera bien drenado, incluso pobre o calizo; no le gusta el encharcamiento.',
riego:'Muy poco: solo si hay sequía fuerte en la floración.',
marco:'10–15 cm entre plantas y 40–50 cm entre filas.',necesita:'Sol y poco riego; no necesita abono (fija nitrógeno).',
pasos:['Siembra directa en febrero–marzo, a 4–5 cm de profundidad.','Escarda al principio: crece despacio.','Apenas riegues; el exceso de agua trae enfermedades.','Cuando las plantas se sequen y las vainas suenen, arráncalas.','Sécalas al sol y desgrana.'],
asociar:'maíz, girasol, lechuga.',noasociar:'ajo, cebolla.',
rotacion:'Mejora el suelo: detrás, coles o calabazas. No repitas legumbres en 3 años.',
plagas:['Rabia del garbanzo (Ascochyta): manchas con anillos en hojas y vainas con tiempo húmedo.','Oruga de las vainas (Helicoverpa).','Gorgojo en el grano guardado: congélalo 3 días antes de guardarlo.','Pájaros en la siembra.'],
cosechar:'Planta seca y vainas que suenan; o vainas verdes llenas para comer tiernos.',
conservar:'Secos, tras congelarlos 3 días, en tarro hermético, un año o más. Verdes, congelados.',
variedades:'Garbanzo blanco lechoso, Pedrosillano (pequeño), Castellano.',
toxico:'No es tóxico. No lo confundas con el ESPANTALOBOS (Colutea), de vainas como globos: semillas tóxicas. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112. No comas semillas de siembra compradas en sobre: pueden ir tratadas con fungicidas (suelen estar teñidas de rosa, rojo o azul).'}},
{id:'gira-sol',ca:'Gira-sol',es:'Girasol',sci:'Helianthus annuus',fam:'Compuestas',col:'#f8ecc0',risk:1,tags:['huerto','coc'],parts:'Semillas (pipas)',harv:[8,9,10],flor:[6,7,8,9],
hab:'Cultivado en grandes campos de secano y en huertos y jardines.',
keys:['Planta alta (1–3 m) de tallo grueso, áspero y con pelos','Hojas grandes, en forma de corazón, ásperas como lija, con dientes','Cabezuela enorme con pétalos AMARILLOS alrededor y un disco central pardo','Disco lleno de pipas ordenadas en espirales'],
conf:'No tiene confusiones peligrosas. Lo que hay que evitar son las pipas con moho o rancias: pueden tener toxinas de hongos.',
rec:'Corta la cabeza cuando el dorso se vuelva amarillo-pardo y los pétalos se caigan; cúbrela con una malla o bolsa de papel antes, para que no se la coman los pájaros.',
prep:'Pipas crudas o tostadas, con o sin sal; en pan, ensaladas o granola. Los pétalos jóvenes adornan ensaladas.',
uses:'Las pipas dan aceite y son ricas en vitamina E.',
cult:'Ver la pestaña Huerto.',
cul:'Llegó de América; sus cabezas jóvenes siguen al sol (heliotropismo) y las maduras miran al este.',
prec:'No des pipas ni frutos secos enteros a menores de 5 años: riesgo de atragantamiento. Alergia en algunas personas. Las saladas llevan mucha sal.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[3,4,5,6],cosecha:[8,9,10],
sol:'Pleno sol.',suelo:'Cualquiera profundo; agradece compost.',
riego:'Moderado; más al florecer y cuajar las pipas.',
marco:'40–50 cm entre plantas y 70 cm entre filas.',necesita:'Sol, espacio y un tutor si hace viento.',
pasos:['Siembra directa de marzo a junio, 2–3 semillas por golpe a 3 cm.','Deja la mejor planta de cada golpe.','Pon un tutor a las variedades altas.','Riega al florecer.','Protege las cabezas de los pájaros y córtalas maduras.'],
asociar:'maíz, calabaza, judía, pepino (le da sombra).',noasociar:'patata (le quita agua), judía de enrame muy cerca.',
rotacion:'Agota el suelo: detrás, una legumbre.',
plagas:['Pájaros en la siembra y en las cabezas maduras.','Mildiu y roya con humedad.','Babosas en las plantas jóvenes.','Jopo del girasol (Orobanche cumana) en campos.'],
cosechar:'Cabeza con el dorso pardo-amarillo y pipas duras; acaba de secarla colgada.',
conservar:'Pipas bien secas, en tarro hermético, en lugar fresco; tira las que tengan moho o huelan a rancio.',
variedades:'Girasol de pipa negra (aceite), de pipa rayada (para comer), girasoles ornamentales.',
toxico:'No es tóxico. Tira las pipas con moho o rancias.'}}
);
window.PACKS.push({n:45,fecha:'2026-12-17 19:00',titulo:'Huerto 9: sandía, garbanzo y girasol',ids:['sindria','cigro','gira-sol'],nota:'Tres cultivos de verano y de secano. Ojo con la coloquíntida (sandía amarga) y con las vainas de espantalobos.'});

/* ===== HUERTO 2 · Pack 46: nap, canonges, ruca ===== */
window.NEWPL.push(
{id:'nap',ca:'Nap',es:'Nabo',sci:'Brassica rapa subsp. rapa',fam:'Crucíferas',col:'#f0e8f0',risk:1,tags:['huerto','coc'],parts:'Raíz engrosada y hojas (nabizas, grelos)',harv:[1,4,5,6,10,11,12],flor:[2,3,4],
hab:'Cultivado en huertos de otoño, invierno y primavera; en Galicia, también por sus hojas y brotes (nabizas y grelos).',
keys:['Roseta de hojas verde claro, ásperas, con pelillos, lobuladas con un lóbulo grande en la punta','Raíz engrosada blanca, a menudo morada en la parte que asoma','Sabor suave y algo picante','Si se espiga, flores AMARILLAS de 4 pétalos en cruz'],
conf:'PELIGRO MORTAL: el «nabo del diablo» (Oenanthe crocata), umbelífera de acequias y lugares húmedos (sobre todo en el oeste peninsular), tiene raíces gruesas como nabos pequeños, en racimo. Sus hojas son muy divididas, como de perejil, y su jugo amarillea. Huele agradable, a perejil o apio: el olor no avisa. Nunca comas raíces de plantas silvestres.',
rec:'Arráncalo cuando la raíz tenga 5–8 cm (los de bola), antes de que se vuelva fibroso.',
prep:'En escudella y caldos, guisado con pato (pato con nabos), en crema o asado. Las hojas, como verdura (nabizas).',
uses:'Hortaliza de invierno ligera y con fibra.',
cult:'Ver la pestaña Huerto.',
cul:'Antes de la patata, el nabo era la raíz básica de los guisos de invierno en Europa; el «ànec amb naps» es un plato catalán tradicional.',
prec:'Puede dar gases. Las hojas (nabizas y grelos) tienen mucha vitamina K: si tomas Sintrom (acenocumarol) u otro anticoagulante de ese tipo, toma cantidades parecidas cada semana y consulta a tu médico.',
prob:[],ci:{antic:'p'},
tr:{porte:['roseta','hierba'],flor:['amarilla'],umb:['no'],hoja:['lobulada'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[2,3,8,9,10],cosecha:[1,4,5,6,10,11,12],
sol:'Sol o media sombra.',suelo:'Suelto, fresco y sin estiércol fresco.',
riego:'Regular: con sequía queda fibroso y picante.',
marco:'Aclara a 10–15 cm entre plantas; filas a 30 cm.',necesita:'Frescor: es de otoño e invierno.',
pasos:['Siembra directa a 1–2 cm en agosto–octubre (o febrero–marzo).','Aclara cuando tengan 3–4 hojas; las que quitas se comen.','Riega con regularidad y escarda.','Cosecha los nabos jóvenes; las hojas, cuando quieras.','En primavera, los brotes con flor cerrada (grelos) también se comen.'],
asociar:'guisante, lechuga, cebolla.',noasociar:'otras crucíferas seguidas en el mismo sitio.',
rotacion:'No repitas crucíferas en el mismo sitio en 3–4 años.',
plagas:['Altica: agujeritos en hojas jóvenes.','Mosca de la col: galerías en la raíz.','Pulgón ceroso gris.','Hernia de la col en suelos ácidos.'],
cosechar:'Raíces de 5–8 cm, antes de que endurezcan.',
conservar:'Sin hojas, en la nevera o en arena en lugar fresco, varias semanas.',
variedades:'Nabo de Milán (bola blanca y morada), Nabo largo blanco, nabos de grelo.',
toxico:'No confundir con el NABO DEL DIABLO (Oenanthe crocata), mortal. Ante una ingestión: 112; también 91 562 04 20.'}},
{id:'canonges',ca:'Canonges',es:'Canónigos',sci:'Valerianella locusta',fam:'Caprifoliáceas (Valerianáceas)',col:'#e4eed8',risk:1,tags:['huerto','coc'],parts:'Rosetas de hojas',harv:[1,2,3,11,12],flor:[3,4,5],
hab:'Cultivados en huertos de otoño e invierno; también crecen silvestres en campos y márgenes.',
keys:['Roseta pequeña y baja de hojas OPUESTAS, en forma de cuchara, lisas y tiernas, verde brillante','Hojas enteras, a veces con algún diente en la base','Sabor suave, como a nuez','Al espigar, tallos que se ramifican en dos con ramilletes de florecillas azul pálido'],
conf:'PELIGRO: en los bancales sale a menudo una mala hierba tóxica, el MURAJE (Lysimachia arvensis, antes Anagallis). También tiene hojas opuestas y sin rabillo, así que eso no sirve para distinguirlo. Fíjate en esto: el muraje NO forma roseta, sino tallitos CUADRADOS tumbados con pares de hojas en punta a lo largo, con PUNTITOS NEGROS por debajo, y en primavera da flores rojas o azules de 5 pétalos. El canónigo es una roseta plana de hojas redondeadas en cuchara, sin puntitos. Si al cortar sale LECHE blanca, tampoco es canónigo (son lechetreznas, irritantes). Arranca solo rosetas de las líneas que sembraste.',
rec:'Corta la roseta entera a ras de suelo cuando tenga 8–12 hojas.',
prep:'Crudos, en ensaladas, con frutos secos, granada o queso de cabra; lávalos bien: guardan tierra.',
uses:'Verdura de hoja de invierno con vitamina C, ácido fólico y provitamina A.',
cult:'Ver la pestaña Huerto.',
cul:'En francés se llaman «mâche»; antes se recogían en los campos de cereal al final del invierno.',
prec:'Lávalos con cuidado: las rosetas bajas guardan tierra.',
prob:[],ci:{},
tr:{porte:['roseta'],flor:['lila','blanca'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[8,9,10,11],cosecha:[1,2,3,11,12],
sol:'Sol o media sombra.',suelo:'Cualquiera; prefiere tierra asentada, no recién cavada.',
riego:'Regular hasta que nazcan; después, el de las lluvias de otoño suele bastar.',
marco:'10 cm entre plantas y 15–20 cm entre filas.',necesita:'Frescor: no nace bien con calor.',
pasos:['Siembra en líneas de agosto a noviembre, a 1 cm.','Mantén la tierra húmeda hasta que nazcan (tardan 1–2 semanas).','Aclara a 10 cm.','Escarda y arranca las malas hierbas que no conozcas.','Corta las rosetas enteras en invierno.'],
asociar:'puerro, cebolla, fresa, col.',noasociar:'nada en especial.',
rotacion:'Buena para ocupar los bancales que quedan libres en otoño.',
plagas:['Babosas y caracoles.','Mildiu con mucha humedad.','Pájaros en la siembra.','Subida a flor en primavera.'],
cosechar:'Rosetas enteras con 8–12 hojas, de noviembre a marzo.',
conservar:'En la nevera, en bolsa, 3–4 días.',
variedades:'Verde de Cambrai, Holandesa de hoja grande, Vit.',
toxico:'No es tóxico. No lo confundas con el MURAJE, mala hierba tóxica de flores rojas o azules. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112.'}},
{id:'ruca',ca:'Ruca',es:'Rúcula',sci:'Eruca vesicaria subsp. sativa',fam:'Crucíferas',col:'#eef0dc',risk:1,tags:['huerto','coc'],parts:'Hojas (y flores)',harv:[1,3,4,5,6,9,10,11,12],flor:[3,4,5,6],
hab:'Cultivada en huertos y macetas; la rúcula silvestre (Diplotaxis) es una hierba común de márgenes.',
keys:['Hojas verde oscuro, lisas, recortadas en lóbulos, con un lóbulo grande en la punta','Fuerte olor y sabor PICANTE, como a pimienta y a nuez, al frotarla','Flores de 4 pétalos en cruz, crema con venas MORADAS','Vainas cortas, gruesas, con un pico plano'],
conf:'PELIGRO: entre la rúcula nace a menudo el SENECIO común (Senecio vulgaris), mala hierba de hojas recortadas parecidas, tóxica para el hígado; se ha encontrado en ensaladas envasadas. Lo que los separa: la rúcula huele y sabe PICANTE al frotarla y su hoja acaba en un lóbulo GRANDE; el senecio no huele a rúcula, sus hojas son algo carnosas, con lóbulos parecidos entre sí y DENTADOS, que abrazan el tallo, y enseguida da cabezuelas AMARILLAS en forma de pincel, sin pétalos. Arranca solo lo que huela a rúcula.',
rec:'Corta las hojas de fuera o la planta a 2–3 cm del suelo: rebrota.',
prep:'Cruda en ensaladas, sobre pizzas recién horneadas, en pesto o con carpaccio. Las flores, en ensalada.',
uses:'Verdura de hoja picante con vitamina K y C.',
cult:'Ver la pestaña Huerto.',
cul:'Ya la comían los romanos; en Italia es básica en ensaladas.',
prec:'Mucha vitamina K: con Sintrom (acenocumarol) u otro anticoagulante de ese tipo, toma cantidades parecidas cada semana y consulta a tu médico.',
prob:[],ci:{antic:'p'},
tr:{porte:['roseta','hierba'],flor:['blanca'],umb:['no'],hoja:['lobulada'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[2,3,4,5,8,9,10,11],cosecha:[1,3,4,5,6,9,10,11,12],
sol:'Sol o media sombra (en verano, sombra).',suelo:'Cualquiera; también en maceta.',
riego:'Regular: con sequía y calor se espiga y pica muchísimo.',
marco:'Aclara a 10 cm entre plantas; filas a 20 cm.',necesita:'Sembrar escalonado y evitar el calor fuerte.',
pasos:['Siembra directa a voleo o en líneas, a 0,5–1 cm, cada 3–4 semanas.','Nace en pocos días; aclara a 10 cm.','Riega con regularidad.','Corta las hojas a las 4–6 semanas.','Quita las malas hierbas que no huelan a rúcula.'],
asociar:'lechuga, tomate, judía, zanahoria.',noasociar:'otras crucíferas seguidas en el mismo sitio.',
rotacion:'Ciclo corto: rellena huecos; no repitas crucíferas en 3 años.',
plagas:['Altica: agujeritos en las hojas; riega y cubre con malla.','Pulgón.','Subida a flor con calor.','Caracoles.'],
cosechar:'Hojas jóvenes, de 10–15 cm; pican menos que las viejas.',
conservar:'En la nevera, en bolsa, 2–3 días.',
variedades:'Rúcula cultivada de hoja ancha, Rúcula selvática (Diplotaxis, de hoja fina y más picante).',
toxico:'No es tóxica. No la confundas con el SENECIO común, tóxico para el hígado. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112.'}}
);
window.PACKS.push({n:46,fecha:'2026-12-17 19:05',titulo:'Huerto 10: nabo, canónigos y rúcula',ids:['nap','canonges','ruca'],nota:'Hojas y raíces de invierno. Ojo con las malas hierbas tóxicas que nacen entre ellas: senecio, muraje y, en acequias, el nabo del diablo.'});

/* ===== HUERTO 2 · Pack 47: escarola, xirivia, moniato ===== */
window.NEWPL.push(
{id:'escarola',ca:'Escarola',es:'Escarola',sci:'Cichorium endivia',fam:'Compuestas',col:'#eef2d8',risk:1,tags:['huerto','coc'],parts:'Roseta de hojas (el corazón blanqueado)',harv:[1,2,10,11,12],flor:[5,6,7],
hab:'Cultivada en huertos de otoño e invierno; pariente de la achicoria silvestre.',
keys:['Roseta grande y aplastada de hojas muy recortadas y rizadas (escarola rizada) o anchas y onduladas (escarola lisa)','Corazón amarillo pálido, más tierno y menos amargo','Sabor algo AMARGO','Si se espiga, tallo con flores AZUL claro como las de la achicoria'],
conf:'No tiene confusiones peligrosas en el huerto. El fallo habitual es que se pudra el corazón al blanquearla con humedad: átala o tápala solo con las hojas secas y córtala a las 2–3 semanas.',
rec:'Corta la roseta entera por la base cuando el corazón esté blanco y apretado.',
prep:'En ensalada con granada, naranja o con salsa de xató (de almendra, avellana, ñora y ajo, parecida al romesco), típica del Penedès y el Garraf; también salteada o en sopa.',
uses:'Verdura de invierno con fibra, ácido fólico y vitamina K.',
cult:'Ver la pestaña Huerto.',
cul:'El xató, ensalada de escarola con bacalao, anchoas y salsa de xató, tiene fiestas propias en Vilanova, Sitges y el Vendrell.',
prec:'Vitamina K: con Sintrom (acenocumarol) u otro anticoagulante de ese tipo, toma cantidades parecidas cada semana y consulta a tu médico.',
prob:[],ci:{antic:'p'},
tr:{porte:['roseta'],flor:['lila'],umb:['no'],hoja:['lobulada'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{semillero:[6,7,8],trasplante:[7,8,9],cosecha:[1,2,10,11,12],
sol:'Sol o media sombra.',suelo:'Rico en compost, fresco y bien drenado.',
riego:'Regular, sin mojar el corazón.',
marco:'30–35 cm entre plantas y 40 cm entre filas.',necesita:'Blanquear el corazón 2–3 semanas antes de cosechar.',
pasos:['Siembra en semillero en junio–agosto.','Trasplanta con 4–5 hojas, sin enterrar el cogollo.','Riega a pie de planta.','Cuando esté hecha y las hojas estén SECAS, átalas por arriba o tapa el centro con un plato.','A las 2–3 semanas, córtala.'],
asociar:'puerro, col, zanahoria, cebolla.',noasociar:'nada en especial.',
rotacion:'No la repitas con lechuga o achicoria en el mismo sitio en 2–3 años.',
plagas:['Babosas y caracoles, sobre todo al blanquear.','Pulgón de la raíz.','Podredumbre del corazón con humedad.','Subida a flor con calor.'],
cosechar:'Roseta hecha con el corazón blanco y apretado.',
conservar:'En la nevera, envuelta, 1 semana.',
variedades:'Wallonne (rizada), De Ruffec (rizada fina), Gigante Hortelana (hoja ancha).',
toxico:'No es tóxica. Tira las escarolas con el corazón podrido.'}},
{id:'xirivia',ca:'Xirivia',es:'Chirivía',sci:'Pastinaca sativa',fam:'Umbelíferas',col:'#f4f0dc',risk:2,tags:['huerto','coc'],parts:'Raíz engrosada',harv:[1,2,3,10,11,12],flor:[6,7,8],
hab:'Cultivada en huertos de otoño e invierno; la chirivía silvestre crece en márgenes y prados, pero no se recoge: se confunde con umbelíferas mortales.',
keys:['Hojas compuestas de folíolos ANCHOS, ovalados y dentados (no finos como los de la zanahoria), algo peludos','Raíz como una zanahoria gruesa de color crema','Una sola raíz crema por planta; al cortarla huele dulce, pero el olor NO sirve para descartar umbelíferas tóxicas','El segundo año, tallo con surcos y umbelas de flores AMARILLAS'],
conf:'PELIGRO MORTAL: la CICUTA (Conium maculatum) puede nacer en el huerto: hojas MUY divididas, como de perejil fino, toda LISA, a menudo con MANCHAS PÚRPURA en la base de los rabillos, y huele a ratón. El NABO DEL DIABLO (Oenanthe crocata), de acequias y lugares húmedos, tiene un racimo de raíces gruesas y blancas como chirivías pequeñas y su jugo amarillea; huele agradable, a apio o perejil: el OLOR NO SIRVE para descartarlo. La chirivía de tu línea tiene folíolos ANCHOS, ovalados y algo peludos, y una sola raíz crema. Además, su savia es FOTOTÓXICA: si te mancha la piel y te da el sol, puede salir una quemadura con ampollas. Nunca recojas chirivías ni ninguna umbelífera del campo o de una acequia.',
rec:'Arráncala desde octubre, aflojando antes la tierra y con guantes. El frío la endulza, pero en el litoral no hace falta esperar a que hiele.',
prep:'Asada al horno con miel, en puré con patata, en cremas o en escudella y caldos.',
uses:'Raíz de invierno dulce, con fibra y potasio.',
cult:'Ver la pestaña Huerto.',
cul:'Era la raíz dulce de Europa antes de que llegaran el azúcar de caña y la patata.',
prec:'FOTOTOXICIDAD: la savia de hojas y tallos contiene furanocumarinas; si te toca la piel y luego te da el sol, pueden salir quemaduras y manchas que duran meses. Trabaja con guantes y manga larga, mejor en días nublados o a última hora, y lávate después.',
prob:[],ci:{},
tr:{porte:['hierba','roseta'],flor:['amarilla'],umb:['si'],hoja:['compuesta'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[2,3,4,9],cosecha:[1,2,3,10,11,12],
sol:'Sol o media sombra.',suelo:'Profundo, suelto, sin piedras ni estiércol fresco (si no, se bifurca).',
riego:'Regular hasta que nazca; después, moderado.',
marco:'10–15 cm entre plantas y 30–40 cm entre filas.',necesita:'Semilla FRESCA (del año) y paciencia: tarda 2–4 semanas en nacer.',
pasos:['Siembra directa a 1–2 cm con semilla del año.','Mantén la tierra húmeda hasta que nazca; marca la línea con unos rábanos.','Aclara a 10–15 cm.','Escarda a mano y arranca toda umbelífera que no sea de tu línea.','Cosecha en otoño e invierno, con guantes.'],
asociar:'cebolla, puerro, rábano, lechuga.',noasociar:'zanahoria, apio, perejil (mismas plagas).',
rotacion:'No la repitas con otras umbelíferas en el mismo sitio en 3 años.',
plagas:['Mosca de la zanahoria: galerías en la raíz.','Cancro de la chirivía: manchas pardas en el cuello.','Oídio en otoño.','Raíces bifurcadas en suelos pedregosos o con estiércol fresco.'],
cosechar:'De octubre a marzo; aguanta en la tierra.',
conservar:'En la nevera o en arena en lugar fresco, varias semanas.',
variedades:'Hollow Crown (Corona hueca), Guernsey, Tender and True.',
toxico:'No confundir con la CICUTA ni con el NABO DEL DIABLO (Oenanthe crocata), mortales. Su savia es FOTOTÓXICA (quemaduras con el sol): guantes. Ante una ingestión dudosa: 112; también 91 562 04 20.'}},
{id:'moniato',ca:'Moniato',es:'Boniato',sci:'Ipomoea batatas',fam:'Convolvuláceas',col:'#f6e4d0',risk:1,tags:['huerto','coc'],parts:'Raíces engrosadas (y hojas tiernas cocinadas)',harv:[9,10,11],flor:[8,9],
hab:'Cultivado en huertos cálidos; en Cataluña, típico de Todos los Santos.',
keys:['Tallos RASTREROS largos que echan raíces','Hojas en forma de corazón o lobuladas, verdes o moradas','Raíces engrosadas alargadas, de piel rojiza, crema o morada y pulpa naranja, blanca o morada','Rara vez florece en nuestro clima; si lo hace, flores en embudo lila pálido'],
conf:'Las campanillas de jardín (Ipomoea indica, la campanilla morada I. purpurea y otras) son de su mismo género: trepan por vallas y florecen sin parar. Sus SEMILLAS pueden ser tóxicas (algunas tienen sustancias parecidas al LSD): que los niños no las coman. No forman boniatos. Come solo las raíces que has plantado.',
rec:'Desentierra con cuidado, con horca, antes de que llegue el frío; no los golpees.',
prep:'Asados al horno (los típicos de la castañada), en puré, fritos, en bizcochos o panellets. Nunca crudos en cantidad.',
uses:'Raíz dulce con provitamina A (los de pulpa naranja), fibra y potasio.',
cult:'Ver la pestaña Huerto.',
cul:'En la castañada de Tots Sants se comen castañas, boniatos asados y panellets.',
prec:'Con diabetes, en raciones moderadas: es dulce y sube el azúcar. Cómelo cocinado.',
prob:[],ci:{diab:'p'},
tr:{porte:['hierba'],flor:['lila'],umb:['no'],hoja:['entera','lobulada'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{trasplante:[5,6],cosecha:[9,10,11],
sol:'Pleno sol y calor.',suelo:'Suelto, arenoso, sin encharcar; poco abono nitrogenado.',
riego:'Regular al arraigar; luego moderado; poco al final.',
marco:'30–40 cm entre plantas y 80–100 cm entre caballones.',necesita:'Calor (más de 15 °C), plantar esquejes y caballones.',
pasos:['En marzo, pon un boniato medio enterrado en arena húmeda y al calor: brotará.','Corta los brotes de 20 cm (esquejes) y ponlos en agua hasta que echen raíces.','En mayo–junio, plántalos en caballones, enterrando 2–3 nudos.','Riega al principio; levanta los tallos de vez en cuando para que no enraícen por todas partes.','Cosecha a los 4–5 meses, antes del frío.'],
asociar:'judía de mata, maíz.',noasociar:'patata en el mismo sitio.',
rotacion:'No lo repitas en el mismo sitio en 3 años.',
plagas:['Gusanos de alambre y gallina ciega en las raíces.','Ratones y topillos.','Pudrición si el suelo se encharca.','Frío: se para por debajo de 10 °C.'],
cosechar:'Antes de que el frío dañe las hojas; sécalos al sol unas horas.',
conservar:'Cúralos 1–2 semanas en lugar cálido; después, en lugar fresco (no en la nevera) y oscuro, meses. Tira los que tengan moho o manchas negras.',
variedades:'Boniato rojo de Málaga, Boniato blanco, Beauregard (pulpa naranja).',
toxico:'La raíz no es tóxica. Tira los boniatos con manchas negras, mohosos o AMARGOS. No lo confundas con las CAMPANILLAS de jardín (Ipomoea indica, I. purpurea): semillas tóxicas. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112.'}}
);
window.PACKS.push({n:47,fecha:'2026-12-17 19:10',titulo:'Huerto 11: escarola, chirivía y boniato',ids:['escarola','xirivia','moniato'],nota:'Tres cultivos de otoño e invierno. Ojo: la chirivía tiene savia que quema la piel con el sol y se confunde con la cicuta.'});

/* ===== HUERTO 2 · Pack 48: esparrec, cibulet, llentia ===== */
window.NEWPL.push(
{id:'esparrec',ca:'Espàrrec',es:'Espárrago',sci:'Asparagus officinalis',fam:'Asparagáceas',col:'#e8f0dc',risk:2,tags:['huerto','coc'],parts:'Turiones (brotes tiernos)',harv:[3,4,5],flor:[5,6,7],
hab:'Cultivado en huertos con suelo arenoso; vive 10–15 años en el mismo sitio. El triguero silvestre (Asparagus acutifolius) es un arbusto espinoso de bosques y márgenes.',
keys:['En primavera salen BROTES gruesos y rectos (turiones) de punta cerrada en escamas','Después, una mata alta y plumosa de «hojitas» como agujas finas y blandas','Florecillas en campanita blanco verdosas','Las plantas hembra dan BAYAS ROJAS (tóxicas)'],
conf:'PELIGRO: los brotes de la NUEZA (Bryonia dioica) se pueden confundir con espárragos silvestres y son muy tóxicos. Se distinguen porque llevan ZARCILLOS enrollados, son peludos y asoman hojas anchas en la punta. Las bayas rojas del espárrago también son tóxicas.',
rec:'Corta los turiones con un cuchillo a ras de suelo cuando midan 15–20 cm y la punta siga cerrada; a partir del 3.er año y solo 6–8 semanas.',
prep:'A la plancha, al vapor, en tortilla, revueltos o con romesco. Los blancos (cultivados bajo tierra), hervidos.',
uses:'Verdura de primavera con ácido fólico y fibra.',
cult:'Ver la pestaña Huerto.',
cul:'En Cataluña es muy popular salir a buscar espárragos trigueros en primavera.',
prec:'Las BAYAS ROJAS son tóxicas: que no las cojan los niños. Cortar los turiones puede irritar la piel a algunas personas. Es normal que la orina huela raro después de comerlos.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['verde','blanca'],umb:['no'],hoja:['lineal'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{trasplante:[2,3],cosecha:[3,4,5],
sol:'Sol.',suelo:'Arenoso, profundo y muy bien drenado, con mucho compost viejo.',
riego:'Moderado; más en verano para que la mata se fortalezca.',
marco:'30–40 cm entre plantas y 1,2–1,5 m entre filas.',necesita:'Paciencia: no se cosecha hasta el 3.er año; no se puede mover.',
pasos:['Compra «garras» (raíces de 1 año) y plántalas en febrero–marzo en una zanja de 20–25 cm, con las yemas hacia arriba.','Cúbrelas con 5 cm de tierra y ve rellenando la zanja a medida que crecen.','Los dos primeros años NO cortes brotes: deja crecer la mata.','En otoño, cuando la mata amarillee, córtala a ras de suelo y abona con compost.','Desde el 3.er año, cosecha 6–8 semanas en primavera y luego deja crecer.'],
asociar:'tomate, perejil, albahaca.',noasociar:'ajo, cebolla, patata cerca.',
rotacion:'Cultivo de 10–15 años: elige bien el sitio; no lo plantes donde hubo espárragos.',
plagas:['Mosca y criocero del espárrago (escarabajo rojo y negro) en la mata.','Roya: polvillo anaranjado en verano.','Babosas en los brotes.','Malas hierbas: escarda a mano (raíces superficiales).'],
cosechar:'Turiones de 15–20 cm con la punta cerrada, cada 2–3 días en temporada.',
conservar:'De pie en un vaso con agua en la nevera, 3–4 días.',
variedades:'Mary Washington, Argenteuil, Grande (híbrido).',
toxico:'BAYAS ROJAS tóxicas. No confundir con los brotes de NUEZA (Bryonia), con zarcillos: muy tóxicos. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112.'}},
{id:'cibulet',ca:'Cibulet',es:'Cebollino',sci:'Allium schoenoprasum',fam:'Amarilidáceas',col:'#f0e4ee',risk:1,tags:['huerto','coc'],parts:'Hojas (y flores)',harv:[3,4,5,6,7,8,9,10],flor:[5,6,7],
hab:'Cultivado en huertos y macetas; silvestre en prados húmedos de montaña (Pirineos).',
keys:['Mata de hojas finas, REDONDAS y HUECAS, como pajitas','Huele a cebolla suave al cortarla','Bolitas de flores ROSA LILA en lo alto de tallos huecos','Pequeños bulbitos alargados juntos en la base'],
conf:'PELIGRO: el CÓLQUICO (Colchicum), MORTAL, crece en prados de montaña y también se vende como bulbo de jardín: en primavera tiene hojas ANCHAS, planas y brillantes, y en otoño flores rosa como azafranes, sin hojas. Las hojas de NARCISO son planas, y las de la lágrima de la Virgen (Ornithogalum), estrechas y acanaladas con una raya blanca: todas son tóxicas y ninguna huele a cebolla. El cebollino tiene hojas REDONDAS y HUECAS, como pajitas, y huele a cebolla. Haz la prueba del olor con las manos limpias y una hoja sola: si ya hueles a cebolla, la prueba engaña. No plantes bulbos de flor en el bancal del cebollino.',
rec:'Corta las hojas con tijeras a 3–4 cm del suelo: rebrota varias veces al año.',
prep:'Crudo y picado al final: en tortillas, ensaladas, cremas, patatas, quesos frescos y sopas. Las flores, en ensalada.',
uses:'Hierba aromática suave con vitamina C y K.',
cult:'Ver la pestaña Huerto.',
cul:'Es una de las «finas hierbas» de la cocina francesa.',
prec:'Tóxico para perros y gatos, como toda la familia de la cebolla.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['lila','rosa'],umb:['si'],hoja:['lineal'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada','humedo']},
huerto:{semillero:[2,3,4,9],trasplante:[4,5,10],cosecha:[3,4,5,6,7,8,9,10],
sol:'Sol o media sombra.',suelo:'Rico, fresco y bien drenado; también en maceta.',
riego:'Regular: no le gusta secarse.',
marco:'Matas cada 20–25 cm.',necesita:'Cortarlo a menudo y dividir la mata cada 3 años.',
pasos:['Siembra en semillero o en maceta en febrero–abril (o septiembre), pellizcos de semillas juntas.','Trasplanta los grupitos cuando tengan 10 cm.','O, más fácil, divide una mata en otoño o primavera.','Corta las hojas a menudo; quita las flores si quieres más hojas.','Cada 3 años, divide la mata para rejuvenecerla.'],
asociar:'zanahoria, tomate, fresa, rosales.',noasociar:'judía, guisante, haba.',
rotacion:'Perenne: vive años en el mismo sitio.',
plagas:['Trips y pulgón en verano.','Roya: pústulas anaranjadas.','Mosca de la cebolla.','En invierno pierde las hojas en zonas frías: rebrota.'],
cosechar:'Hojas a 3–4 cm del suelo, de primavera a otoño.',
conservar:'Fresco, 2–3 días en la nevera; picado y congelado en cubitos, meses.',
variedades:'Grolau, Staro (hoja gruesa), Forescate (flor rosa); el cebollino chino (Allium tuberosum) tiene hojas planas y sabor a ajo.',
toxico:'No confundir con el CÓLQUICO (mortal), el NARCISO ni la lágrima de la Virgen (Ornithogalum): hojas planas o acanaladas, sin olor a cebolla. Ante una ingestión: 112; también 91 562 04 20. Tóxico para perros y gatos.'}},
{id:'llentia',ca:'Llentia',es:'Lenteja',sci:'Lens culinaris',fam:'Leguminosas',col:'#ece2cc',risk:1,tags:['huerto','coc'],parts:'Semillas secas',harv:[6,7],flor:[4,5],
hab:'Cultivada en campos de secano; en huertos, como curiosidad y para mejorar el suelo.',
keys:['Planta pequeña (20–40 cm), fina y ramosa','Hojas compuestas de 8–14 folíolos pequeños y estrechos, acabadas en un zarcillo corto','Florecillas blancas o lila pálido, de 1–3 juntas','Vainas cortas y PLANAS con 1–2 semillas en forma de lente'],
conf:'La almorta o guija (Lathyrus sativus) se parece en el campo: tiene el tallo con ALAS y hojas de solo 2 folíolos largos. Sus semillas, tomadas a menudo y durante mucho tiempo, causan latirismo (parálisis de las piernas). Siembra solo lentejas compradas para sembrar o comer.',
rec:'Arranca las plantas cuando estén secas y amarillas y las vainas suenen; sécalas a la sombra y desgrana.',
prep:'Siempre cocidas: guisadas con verduras, en ensalada, en cremas o con arroz (lentejas viudas, mujaddara). Las pardinas y rojas no necesitan remojo.',
uses:'Legumbre muy rica en proteína, fibra e hierro.',
cult:'Ver la pestaña Huerto.',
cul:'Se cultiva desde hace más de 9.000 años en Oriente Próximo; en la Biblia, Esaú vendió su primogenitura por un plato de lentejas.',
prec:'Siempre cocidas. Pueden dar gases. Alergia a legumbres en algunas personas.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['blanca','lila'],umb:['no'],hoja:['compuesta'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[2,3],cosecha:[6,7],
sol:'Pleno sol.',suelo:'Cualquiera bien drenado, incluso pobre; no le gusta la humedad.',
riego:'Casi ninguno: es de secano.',
marco:'Líneas a 25–30 cm, semillas cada 3–5 cm.',necesita:'Sol y suelo seco; no necesita abono (fija nitrógeno).',
pasos:['Siembra directa en febrero–marzo a 3 cm (en el sur, también en otoño).','Escarda al principio: crece despacio y se ahoga entre hierbas.','No riegues salvo sequía extrema.','Cuando las plantas se sequen, arráncalas.','Sécalas, desgrana y limpia las semillas.'],
asociar:'cereales (se apoya en ellos), patata.',noasociar:'ajo, cebolla.',
rotacion:'Mejora el suelo: detrás, coles o calabazas. No repitas legumbres en 3 años.',
plagas:['Gorgojo de la lenteja en el grano: congélalo 3 días antes de guardarlo.','Jopo (Orobanche).','Pulgón.','Pájaros en la siembra.'],
cosechar:'Planta seca y vainas que suenan.',
conservar:'Tras congelarlas 3 días, en tarro hermético, más de un año.',
variedades:'Pardina, Rubia castellana, Verdina, Lenteja de Puy.',
toxico:'No es tóxica cocida. No la confundas con la ALMORTA (Lathyrus sativus), de tallo alado: su consumo habitual causa latirismo.'}}
);
window.PACKS.push({n:48,fecha:'2026-12-17 19:15',titulo:'Huerto 12: espárrago, cebollino y lenteja',ids:['esparrec','cibulet','llentia'],nota:'Una planta de muchos años, una aromática y una legumbre de secano. Ojo con las bayas rojas del espárrago, los brotes de nueza y el cólquico de montaña.'});

/* ===== HUERTO 2 · Pack 49: col-arrissada, ruibarbre, nyamera ===== */
window.NEWPL.push(
{id:'col-arrissada',ca:'Col arrissada',es:'Kale (col rizada)',sci:'Brassica oleracea var. sabellica',fam:'Crucíferas',col:'#dfe8d8',risk:1,tags:['huerto','coc'],parts:'Hojas',harv:[1,2,3,10,11,12],flor:[3,4,5],
hab:'Cultivada en huertos de otoño e invierno; aguanta muy bien el frío.',
keys:['Planta erguida de 50–90 cm con un tallo central','Hojas largas, muy RIZADAS en el borde, verde azulado o moradas','NO forma cabeza: se cosechan las hojas de abajo arriba','Si se espiga, flores AMARILLAS de 4 pétalos en cruz'],
conf:'No tiene confusiones peligrosas. Ojo con el kale ornamental de jardinería (rosetas rizadas blancas, rosas o moradas): se trata con productos que no están pensados para comer.',
rec:'Coge las hojas de abajo cuando midan 20–30 cm, dejando siempre el cogollo para que siga creciendo.',
prep:'Salteado con ajo, en sopas y guisos, en chips al horno o crudo y masajeado con aceite en ensaladas. Quita el nervio duro.',
uses:'Verdura de hoja con vitamina K, C y calcio.',
cult:'Ver la pestaña Huerto.',
cul:'Fue la col más común de Europa en la Edad Media; hoy ha vuelto a ponerse de moda.',
prec:'Mucha vitamina K: con Sintrom (acenocumarol) u otro anticoagulante de ese tipo, toma cantidades parecidas cada semana y consulta a tu médico.',
prob:[],ci:{antic:'p'},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['lobulada'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{semillero:[5,6,7],trasplante:[7,8,9],cosecha:[1,2,3,10,11,12],
sol:'Sol o media sombra.',suelo:'Rico en compost y fresco; no ácido.',
riego:'Regular.',
marco:'45–50 cm entre plantas y 60 cm entre filas.',necesita:'Abono y cosechar las hojas poco a poco.',
pasos:['Siembra en semillero en mayo–julio.','Trasplanta con 4–6 hojas, enterrando el tallo hasta las primeras hojas.','Aporca y pon un tutor si hace viento.','Revisa el envés cada semana: huevos y orugas.','Desde octubre, ve cogiendo las hojas de abajo.'],
asociar:'apio, cebolla, remolacha, aromáticas.',noasociar:'otras crucíferas seguidas, fresa.',
rotacion:'No repitas crucíferas en el mismo sitio en 3–4 años.',
plagas:['Oruga de la col: malla o Bacillus thuringiensis.','Pulgón ceroso gris en el rizado: lávalo bien.','Mosca blanca.','Altica en verano.'],
cosechar:'Hojas de abajo, de 20–30 cm; el frío las hace más dulces.',
conservar:'En la nevera, en bolsa, 4–5 días. Escaldado, se congela.',
variedades:'Kale rizado verde (Verde de Escocia), Kale morado (Redbor), Cavolo nero (Lacinato, hoja lisa abollada).',
toxico:'No es tóxico. Vitamina K: con Sintrom o similares, cantidades constantes y consulta médica.'}},
{id:'ruibarbre',ca:'Ruibarbre',es:'Ruibarbo',sci:'Rheum × hybridum (R. rhabarbarum)',fam:'Poligonáceas',col:'#f4d8dc',risk:2,tags:['huerto','coc'],parts:'Solo las PENCAS (rabillos), cocinadas',harv:[4,5,6],flor:[5,6],
hab:'Cultivado en huertos de clima fresco; necesita frío en invierno y en el litoral catalán crece con dificultad.',
keys:['Mata grande y perenne de hojas ENORMES, arrugadas, en forma de corazón','Pencas gruesas, rojas, rosadas o verdes, como apio grande','Sabor muy ÁCIDO','Tallo floral alto y hueco con panículas de florecillas crema'],
conf:'Lo peligroso es la propia planta: las HOJAS (la lámina verde) son TÓXICAS por su ácido oxálico y no se comen nunca, ni cocinadas. Corta siempre la hoja entera y tírala al compost. No confundas sus pencas con las de la acelga roja: la acelga tiene hojas brillantes y onduladas y se come entera.',
rec:'Tira de las pencas girándolas desde la base (no las cortes) cuando midan 30 cm; a partir del 2.º año y solo hasta junio; deja siempre la mitad.',
prep:'Siempre COCINADO y con azúcar o fruta dulce: compota, mermelada con fresas, crumble, tartas.',
uses:'Las pencas, cocinadas, como fruta ácida en postres.',
cult:'Ver la pestaña Huerto.',
cul:'Muy popular en Inglaterra y el norte de Europa; su raíz se usaba como laxante.',
prec:'HOJAS TÓXICAS: nunca las comas ni se las des a animales. Las pencas tienen también oxalatos: con piedras de riñón o enfermedad renal, mejor evitarlo. No lo cocines en ollas de aluminio. Laxante en cantidad.',
prob:[],ci:{ren:'x',emb:'p',lact:'p'},
tr:{porte:['hierba'],flor:['blanca'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{trasplante:[2,3,10,11],cosecha:[4,5,6],
sol:'Sol o media sombra; en el litoral, mejor sombra en verano.',suelo:'Muy rico en compost, profundo y húmedo, bien drenado.',
riego:'Abundante en primavera y verano.',
marco:'90–100 cm entre plantas.',necesita:'Frío en invierno, mucho abono y paciencia (2.º año).',
pasos:['Planta trozos de corona con 1–2 yemas en otoño o a finales de invierno, con las yemas a ras de suelo.','Riega y acolcha con compost.','El primer año no coseches.','Quita los tallos florales en cuanto salgan.','Desde el 2.º año, coge pencas en primavera hasta junio; luego déjalo descansar.'],
asociar:'col, cebolla, ajo.',noasociar:'nada en especial.',
rotacion:'Perenne: ocupa el mismo sitio 8–10 años; divídelo cada 5.',
plagas:['Babosas y caracoles en primavera.','Pudrición de la corona en suelos encharcados.','Calor y sequía en el litoral: hojas mustias.','Subida a flor (córtala).'],
cosechar:'Pencas de 30 cm, tirando y girando; corta y tira la hoja.',
conservar:'Pencas sin hojas en la nevera 1 semana; troceadas, se congelan.',
variedades:'Victoria, Timperley Early, Champagne.',
toxico:'HOJAS TÓXICAS (ácido oxálico): vómitos, daño renal. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112. Tóxico para perros, gatos y otros animales.'}},
{id:'nyamera',ca:'Nyàmera',es:'Tupinambo',sci:'Helianthus tuberosus',fam:'Compuestas',col:'#f8ecc8',risk:1,tags:['huerto','coc'],parts:'Tubérculos',harv:[1,2,3,11,12],flor:[9,10],
hab:'Cultivado en huertos; asilvestrado en riberas y márgenes húmedos, donde puede ser invasor.',
keys:['Planta muy ALTA (2–3 m), de tallos ásperos y peludos','Hojas ovaladas, dentadas y ásperas como lija','En otoño, flores amarillas como girasoles PEQUEÑOS (6–8 cm), con el centro también AMARILLO','Bajo tierra, tubérculos nudosos con forma de jengibre, de piel crema o rojiza'],
conf:'No tiene confusiones peligrosas. Lo que hay que evitar es que invada el huerto: cualquier trocito de tubérculo que quede rebrota. Plántalo en un rincón aparte o en un contenedor grande.',
rec:'Arranca los tubérculos a medida que los necesites, de noviembre a marzo, tras secarse las hojas.',
prep:'Crudo, rallado en ensalada (crujiente); en crema, asado o salteado. Cocinado da menos gases.',
uses:'Tubérculo rico en inulina (una fibra), con sabor a alcachofa.',
cult:'Ver la pestaña Huerto.',
cul:'Llegó de Norteamérica en el siglo XVII; también se llama pataca o aguaturma.',
prec:'Su inulina da muchos GASES a algunas personas: empieza con poca cantidad.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada','humedo']},
huerto:{trasplante:[2,3],cosecha:[1,2,3,11,12],
sol:'Sol.',suelo:'Cualquiera; mejor suelto para cosechar.',
riego:'Moderado; aguanta la sequía.',
marco:'40–50 cm entre plantas y 1 m entre filas.',necesita:'Un sitio apartado: es invasor.',
pasos:['Planta tubérculos enteros (o trozos con yemas) a 10 cm de profundidad en febrero–marzo.','Aporca cuando tenga 30 cm.','Pon un tutor o cuerdas si hace viento: es muy alto.','En otoño, cuando las hojas se sequen, corta los tallos.','Cosecha en invierno y saca TODOS los trocitos que no quieras que rebroten.'],
asociar:'calabaza (en su borde), judía.',noasociar:'cultivos pequeños cerca: les da sombra.',
rotacion:'Ocupa su rincón años; es difícil de eliminar.',
plagas:['Babosas en los brotes.','Ratones y topillos en los tubérculos.','Esclerotinia con humedad.','Invasión: arranca los rebrotes que salgan fuera.'],
cosechar:'De noviembre a marzo; aguantan en la tierra mejor que fuera.',
conservar:'Sin lavar, en la nevera en bolsa 1–2 semanas; o en arena húmeda.',
variedades:'Fuseau (alargado, liso), Rouge du Limousin (piel roja), Patate (redondeado).',
toxico:'No es tóxico. Muchos gases a algunas personas.'}}
);
window.PACKS.push({n:49,fecha:'2026-12-17 19:20',titulo:'Huerto 13: kale, ruibarbo y tupinambo',ids:['col-arrissada','ruibarbre','nyamera'],nota:'Tres cultivos menos habituales. Ojo: del ruibarbo solo se comen las pencas cocinadas; las hojas son tóxicas.'});

/* ===== HUERTO 2 · Pack 50: cacauet, okra, physalis ===== */
window.NEWPL.push(
{id:'cacauet',ca:'Cacauet',es:'Cacahuete',sci:'Arachis hypogaea',fam:'Leguminosas',col:'#f2e4c8',risk:2,tags:['huerto','coc'],parts:'Semillas (dentro de las vainas enterradas)',harv:[9,10],flor:[6,7,8],
hab:'Cultivado en huertos de suelo arenoso y cálido; en la península, sobre todo en Valencia y Andalucía.',
keys:['Planta baja y extendida (30–50 cm)','Hojas compuestas de 4 folíolos ovalados (2 pares), que se cierran de noche','Flores AMARILLAS pequeñas, como de guisante','Tras florecer, un tallito (clavo) se dobla y ENTIERRA el fruto: las vainas maduran bajo tierra'],
conf:'No tiene confusiones peligrosas. Lo que hay que evitar son los cacahuetes con MOHO, arrugados o rancios: pueden tener aflatoxinas, toxinas de hongos que dañan el hígado. Y recuerda la ALERGIA: es una de las alergias alimentarias más graves.',
rec:'Arranca la planta entera cuando amarillee (septiembre–octubre) y déjala secar boca arriba 2–3 semanas antes de quitar las vainas.',
prep:'Tostados, en crema (mantequilla de cacahuete), en salsas como la satay o en guisos africanos. Crudos, mejor no.',
uses:'Semilla rica en grasas buenas, proteína y vitamina E.',
cult:'Ver la pestaña Huerto.',
cul:'Llegó de Sudamérica; en valenciano y catalán también se le llama «cacau».',
prec:'ALERGIA GRAVE posible: si alguien es alérgico, ni tocarlo. No des cacahuetes ni frutos secos enteros a menores de 5 años: riesgo de atragantamiento. Tira los mohosos o rancios (aflatoxinas).',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['compuesta'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[4,5],cosecha:[9,10],
sol:'Pleno sol y calor.',suelo:'Arenoso, suelto y sin piedras (los clavos tienen que poder enterrarse); sin abono nitrogenado.',
riego:'Regular en la floración; poco al final.',
marco:'20–30 cm entre plantas y 50–60 cm entre filas.',necesita:'Calor (más de 18 °C en el suelo) y tierra suelta.',
pasos:['Siembra directa en abril–mayo, cacahuetes crudos sin tostar y con su piel, a 4–5 cm.','Escarda con cuidado al principio.','Cuando florezca, aporca un poco para que los clavos entren fácil en la tierra.','No remuevas la tierra durante la formación de vainas.','Cosecha cuando las hojas amarilleen; seca bien las vainas.'],
asociar:'maíz, patata temprana.',noasociar:'ajo, cebolla.',
rotacion:'Mejora el suelo: detrás, coles o calabazas. No repitas legumbres en 3 años.',
plagas:['Ratones y pájaros en la siembra y en las vainas.','Hongos en el suelo si se encharca.','Aflatoxinas si las vainas se secan mal: sécalas rápido y bien.','Frío: no crece por debajo de 15 °C.'],
cosechar:'Planta amarilla; vainas con la red marcada y semillas con piel coloreada.',
conservar:'Vainas bien secas en lugar fresco y seco; tira las mohosas.',
variedades:'Valenciano (3–4 semillas, piel roja), Virginia (grande), Español (pequeño).',
toxico:'ALERGIA alimentaria grave: ante hinchazón de labios o cara, dificultad para respirar o mareo, si la persona tiene autoinyector de adrenalina, úsalo, y llama al 112. Cacahuetes mohosos, arrugados o amargos: aflatoxinas, que no siempre se ven y que tostar no elimina del todo; tíralos. Atragantamiento en menores de 5 años.'}},
{id:'okra',ca:'Okra',es:'Okra (quimbombó)',sci:'Abelmoschus esculentus',fam:'Malváceas',col:'#ece8c8',risk:1,tags:['huerto','coc'],parts:'Vainas tiernas',harv:[7,8,9,10],flor:[6,7,8,9],
hab:'Cultivada en huertos de verano muy cálidos; en Cataluña, en el litoral y con buen sol.',
keys:['Planta erguida de 1–2 m con tallo grueso','Hojas grandes en forma de MANO, con 3–5 lóbulos','Flores grandes como de hibisco, amarillo crema con el centro ROJO OSCURO','Vainas alargadas con 5 aristas, verdes o rojizas, con pelillos que pican'],
conf:'No tiene confusiones peligrosas. Lo que hay que evitar son las vainas pasadas: a partir de 10–12 cm se vuelven leñosas e incomibles. Usa guantes: los pelillos de las vainas y las hojas irritan la piel.',
rec:'Corta las vainas de 7–10 cm, con 3–5 días, cada 1–2 días; con guantes y tijeras.',
prep:'Guisada con tomate y especias, en gumbo, frita o al horno. Su babita espesa los guisos; para menos baba, cocínala entera o a fuego fuerte.',
uses:'Verdura de verano con fibra soluble, ácido fólico y vitamina C.',
cult:'Ver la pestaña Huerto.',
cul:'Originaria de África; es básica en las cocinas de Oriente Medio, la India y el sur de Estados Unidos.',
prec:'Usa guantes al cosechar: los pelillos irritan la piel. Tiene oxalatos en cantidad moderada.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['amarilla'],umb:['no'],hoja:['lobulada'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{semillero:[3,4],trasplante:[5],siembra:[5],cosecha:[7,8,9,10],
sol:'Pleno sol y mucho calor.',suelo:'Suelto, rico en compost y bien drenado.',
riego:'Regular; no le gusta encharcarse.',
marco:'40–50 cm entre plantas y 70–80 cm entre filas.',necesita:'Mucho calor y cosechar muy a menudo.',
pasos:['Remoja las semillas 12–24 h.','Siembra en semillero con calor en marzo–abril o directa en mayo, a 2 cm.','Trasplanta cuando la tierra esté caliente.','Riega con regularidad y abona con compost.','Cosecha las vainas jóvenes cada 1–2 días: si las dejas crecer, la planta deja de producir.'],
asociar:'pimiento, berenjena, judía, lechuga a su sombra.',noasociar:'nada en especial.',
rotacion:'No la repitas en el mismo sitio en 3 años.',
plagas:['Pulgón en los brotes.','Nematodos en suelos arenosos.','Frío: se para por debajo de 15 °C.','Vainas leñosas si se cosechan tarde.'],
cosechar:'Vainas de 7–10 cm, tiernas al doblarlas.',
conservar:'En la nevera 2–3 días, sin lavar; escaldada, se congela.',
variedades:'Clemson Spineless (sin espinas), Red Burgundy (roja), Emerald.',
toxico:'No es tóxica. Los pelillos irritan la piel: guantes.'}},
{id:'physalis',ca:'Physalis',es:'Uchuva (physalis)',sci:'Physalis peruviana',fam:'Solanáceas',col:'#f6e2c0',risk:2,tags:['huerto','coc'],parts:'Solo la baya MADURA (sin el capuchón)',harv:[8,9,10,11],flor:[6,7,8,9],
hab:'Cultivada en huertos y macetas; muy productiva en el litoral.',
keys:['Mata ramosa de 1–1,5 m, toda con pelillos suaves','Hojas en forma de corazón, aterciopeladas','Flores en campanita AMARILLA con 5 manchas oscuras en el centro','Cada baya va dentro de un capuchón (cáliz) como un farolillo de papel, que se seca y se vuelve beige al madurar'],
conf:'PELIGRO: las bayas VERDES, las flores, las hojas y los tallos son TÓXICOS (solanina), como en otras solanáceas. Come solo bayas NARANJAS dentro de un capuchón seco y beige. El alquequenje ornamental (Physalis alkekengi), de farolillos rojo anaranjado, es de jardín: no lo comas.',
rec:'Recoge los farolillos cuando estén secos y beige y la baya de dentro sea naranja; suelen caer solos al suelo.',
prep:'Cruda, como fruta; en ensaladas, mermeladas, salsas para carne o para decorar postres (con el capuchón abierto).',
uses:'Fruta ácida y dulce con vitamina C y provitamina A.',
cult:'Ver la pestaña Huerto.',
cul:'Originaria de los Andes (uchuva en Colombia, aguaymanto en Perú).',
prec:'Solo bayas bien MADURAS: las verdes son tóxicas. Que los niños no coman bayas verdes ni hojas. Tóxica para animales.',
prob:[],ci:{},
tr:{porte:['hierba','arbusto'],flor:['amarilla'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{semillero:[2,3],trasplante:[4,5],cosecha:[8,9,10,11],
sol:'Sol.',suelo:'Cualquiera bien drenado; con poco abono da más fruta.',
riego:'Moderado.',
marco:'60–80 cm entre plantas y 1 m entre filas.',necesita:'Calor y un tutor o cuerdas: se extiende mucho.',
pasos:['Siembra en semillero con calor en febrero–marzo.','Trasplanta cuando no haya riesgo de frío.','Pon tutores o cuerdas a los lados.','No abones en exceso: da mucha hoja y poca fruta.','Recoge los farolillos secos; en zonas sin heladas puede vivir varios años.'],
asociar:'albahaca, caléndula.',noasociar:'tomate, patata, berenjena y pimiento seguidos (mismas plagas).',
rotacion:'No la repitas con otras solanáceas en el mismo sitio en 3–4 años.',
plagas:['Pulgón y mosca blanca.','Araña roja con calor seco.','Escarabajo de la patata.','Heladas: muere por debajo de 0 °C.'],
cosechar:'Farolillos secos y beige, baya naranja.',
conservar:'Dentro de su capuchón, en lugar fresco y seco, varias semanas.',
variedades:'Ecotipo Colombia (fruto más pequeño y dulce), ecotipos Kenia y Sudáfrica (fruto más grande); el tomatillo (Physalis philadelphica) es otra especie que se cocina en salsas.',
toxico:'Bayas VERDES, hojas y tallos TÓXICOS (solanina). Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112. Tóxica para animales.'}}
);
window.PACKS.push({n:50,fecha:'2026-12-17 19:25',titulo:'Huerto 14: cacahuete, okra y physalis',ids:['cacauet','okra','physalis'],nota:'Tres cultivos de calor menos comunes. Ojo: alergia al cacahuete, y en la physalis solo se comen las bayas naranjas maduras.'});

/* ===== HUERTO 2 · Pack 51: blat, ordi, arros ===== */
window.NEWPL.push(
{id:'blat',ca:'Blat',es:'Trigo',sci:'Triticum aestivum',fam:'Gramíneas',col:'#f4e8c4',risk:2,tags:['huerto','coc'],parts:'Granos',harv:[6,7],flor:[4,5],
hab:'Cultivado en grandes campos de secano; en el huerto, en pequeñas parcelas o como abono verde.',
keys:['Hierba de 60–120 cm con tallos huecos con nudos (cañas)','Hojas largas y estrechas, con dos «orejitas» pequeñas en la base','Espiga compacta con espiguillas a los dos lados, con o sin barbas cortas','Granos ovalados con un surco a lo largo'],
conf:'PELIGRO: el CORNEZUELO (Claviceps purpurea) es un hongo que sustituye algunos granos por «espolones» NEGRO-VIOLÁCEOS, más largos que el grano; es muy tóxico (ergotismo). Tira las espigas que los tengan y criba el grano. Ojo también con la CIZAÑA (Lolium temulentum), mala hierba de los trigales con semillas tóxicas: su espiga es más FINA y tiene las espiguillas DE CANTO contra el eje, con una sola gluma larga, y los granos maduros son oscuros. El trigo tiene las espiguillas de cara al eje, con dos glumas. Arranca la cizaña antes de que grane.',
rec:'Siega cuando las espigas estén doradas y el grano duro (no se marca con la uña); seca y trilla.',
prep:'Harina para pan, pasta y bizcochos; grano entero cocido en ensaladas; trigo tierno tostado; bulgur y cuscús (de trigo duro).',
uses:'Cereal básico: hidratos de carbono, fibra (integral) y proteína (gluten).',
cult:'Ver la pestaña Huerto.',
cul:'El pan de pagès y la coca son la base de la cocina catalana; el cornezuelo causó epidemias de «fuego de San Antonio» en la Edad Media.',
prec:'Contiene GLUTEN: no apto para celíacos. Alergia al trigo en algunas personas. Tira las espigas con cornezuelo (espolones negros).',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['verde'],umb:['no'],hoja:['lineal'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[10,11,12],cosecha:[6,7],
sol:'Pleno sol.',suelo:'Profundo, arcilloso o franco; no le gusta el encharcamiento.',
riego:'Normalmente ninguno: las lluvias de otoño a primavera bastan.',
marco:'Líneas a 15–20 cm, o a voleo (unos 20 g por m²).',necesita:'Sol, frío en invierno y espacio: un m² da poco pan.',
pasos:['Siembra en otoño (octubre–diciembre), a 3 cm, en líneas o a voleo y rastrillando.','Pasa el rastrillo o escarda en invierno.','En primavera espiga y florece.','Revisa las espigas: quita las que tengan espolones negros.','Siega en junio–julio, seca los haces y trilla.'],
asociar:'leguminosas (veza, guisante) como forraje.',noasociar:'nada en especial.',
rotacion:'Alterna con leguminosas: el trigo después de habas o guisantes da más.',
plagas:['Cornezuelo en años húmedos: espolones negros en la espiga.','Roya y septoria: manchas en las hojas.','Pájaros en la siembra y en el grano maduro.','Gorgojo en el grano guardado: congélalo 3 días.'],
cosechar:'Espiga dorada y grano duro.',
conservar:'Grano limpio y seco, en recipiente hermético; tira el que tenga cornezuelo o moho.',
variedades:'Xeixa (trigo tradicional catalán), Aragón 03, Florence-Aurore; también se cultivan el trigo duro (Triticum durum) y la espelta (Triticum spelta), que son otras especies.',
toxico:'CORNEZUELO (espolones negros en la espiga): muy tóxico. Ante una ingestión: 91 562 04 20; si hay mucha afectación, 112. Gluten: no apto para celíacos. Cizaña (Lolium temulentum): semillas tóxicas; arráncala del trigal.'}},
{id:'ordi',ca:'Ordi',es:'Cebada',sci:'Hordeum vulgare',fam:'Gramíneas',col:'#f2ead0',risk:1,tags:['huerto','coc'],parts:'Granos',harv:[5,6],flor:[3,4],
hab:'Cultivada en campos de secano de todo el interior; es el cereal más sembrado en Cataluña.',
keys:['Hierba de 50–100 cm con cañas huecas con nudos','Hojas anchas para un cereal, con dos «orejitas» GRANDES que abrazan el tallo','Espiga con BARBAS muy largas (más que la espiga)','Granos con la cáscara pegada'],
conf:'No tiene confusiones peligrosas para las personas. La cebadilla ratonera (Hordeum murinum), hierba silvestre de solares y caminos, se parece en pequeño: sus espigas secas se clavan en orejas, nariz y patas de perros y gatos y pueden causar infecciones. También puede tener cornezuelo: tira las espigas con espolones negros.',
rec:'Siega cuando la espiga esté dorada y se doble, y el grano esté duro.',
prep:'Cebada perlada en sopas, guisos y risottos; malta para cerveza; tostada, como sucedáneo de café.',
uses:'Cereal con mucha fibra soluble (betaglucanos).',
cult:'Ver la pestaña Huerto.',
cul:'Es el cereal más antiguo junto con el trigo; con ella se hace la malta de la cerveza.',
prec:'Contiene GLUTEN: no apta para celíacos.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['verde'],umb:['no'],hoja:['lineal'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{siembra:[10,11,12,1],cosecha:[5,6],
sol:'Pleno sol.',suelo:'Cualquiera bien drenado, incluso calizo o algo salino.',
riego:'Normalmente ninguno.',
marco:'Líneas a 15–20 cm, o a voleo.',necesita:'Sol; aguanta mejor que el trigo los suelos pobres y la sequía.',
pasos:['Siembra en otoño o a inicios de invierno, a 3 cm.','Escarda en invierno.','Espiga en primavera.','Quita las espigas con espolones negros.','Siega en mayo–junio, seca y trilla.'],
asociar:'leguminosas como forraje.',noasociar:'nada en especial.',
rotacion:'Alterna con leguminosas o barbecho.',
plagas:['Roya y oídio en las hojas.','Cornezuelo en años húmedos.','Pájaros.','Encamado (se tumba) con viento o exceso de abono.'],
cosechar:'Espiga dorada y doblada, grano duro.',
conservar:'Grano seco en recipiente hermético.',
variedades:'Cebada de 2 carreras (cervecera), de 6 carreras (forraje), cebada desnuda (para comer).',
toxico:'No es tóxica. Gluten: no apta para celíacos. Las espigas secas de cebadilla silvestre dañan a perros y gatos.'}},
{id:'arros',ca:'Arròs',es:'Arroz',sci:'Oryza sativa',fam:'Gramíneas',col:'#f2f0e0',risk:1,tags:['huerto','coc'],parts:'Granos',harv:[9,10],flor:[7,8],
hab:'Cultivado en campos inundados: en Cataluña, en el Delta de l\'Ebre y en el Empordà (Pals). En casa, en cubos o barreños con agua.',
keys:['Hierba de 80–120 cm que crece con los pies EN AGUA','Hojas largas y ásperas, con una lígula larga y dos «orejitas» peludas en la base','Panícula colgante de espiguillas con un solo grano cada una','Grano con cáscara dorada (arroz «paddy»)'],
conf:'No tiene confusiones peligrosas. En los arrozales crece el serreig o pata de gallo (Echinochloa crus-galli), mala hierba muy parecida: se distingue porque NO tiene lígula ni orejitas en la base de la hoja y su panícula es más densa y a veces violácea.',
rec:'Siega cuando las panículas estén doradas y colgando y el grano esté duro; seca, trilla y descascarilla.',
prep:'Paella, arròs negre, arròs a banda, arroz caldoso, risotto, arroz con leche. Para el arroz hervido, lávalo y cuécelo con agua abundante y tira el agua: reduce el arsénico. En paella o risotto no se puede, así que varía los cereales.',
uses:'Cereal sin gluten, base de media humanidad.',
cult:'Ver la pestaña Huerto.',
cul:'El arroz del Delta de l\'Ebre tiene Denominación de Origen Protegida; la variedad bomba es la más apreciada para paella.',
prec:'El arroz acumula ARSÉNICO del agua y del suelo: lávalo y, si lo hierves, hazlo con agua abundante y tírala. La AESAN recomienda no dar bebidas de arroz ni tortitas de arroz a diario a menores de 6 años, y variar los cereales de los niños. El arroz cocido no debe pasar más de 2 horas a temperatura ambiente: a la nevera enseguida. Recalentarlo no destruye la toxina de Bacillus cereus.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['verde'],umb:['no'],hoja:['lineal'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada','humedo']},
huerto:{semillero:[4],trasplante:[5,6],siembra:[5],cosecha:[9,10],
sol:'Pleno sol y calor.',suelo:'Arcilloso, que retenga el agua; en casa, cubos con 15 cm de tierra.',
riego:'Inundado: 5–10 cm de agua desde que tiene 10 cm hasta 2–3 semanas antes de cosechar.',
marco:'Matas cada 15–20 cm.',necesita:'Agua permanente y calor (más de 20 °C).',
pasos:['Remoja el grano con cáscara 1–2 días y siémbralo en semillero húmedo en abril.','En mayo–junio, trasplanta las plántulas a un cubo o barreño con tierra arcillosa empapada.','Cuando tengan 10 cm, inunda con 5–10 cm de agua y mantenla.','Deja secar el cubo 2–3 semanas antes de cosechar.','Siega las panículas doradas, sécalas y trilla.'],
asociar:'nada: se cultiva solo.',noasociar:'nada en especial.',
rotacion:'En los arrozales se repite cada año; en casa, cambia la tierra cada año.',
plagas:['Pájaros (gorriones) en el grano.','Pulgón y piral.','Pudrición si el agua se estanca y se calienta mucho.','Mosquitos (también el mosquito tigre) en el agua: cubre el cubo con malla mosquitera fina y revisa si hay larvas cada semana.'],
cosechar:'Panícula dorada y colgante, grano duro.',
conservar:'Grano seco en recipiente hermético. Cocido, a la nevera enseguida y no más de 1 día.',
variedades:'Bomba, Bahía y Sénia (del Delta), Carnaroli (risotto).',
toxico:'No es tóxico. Arsénico: lávalo, cuécelo con mucha agua, nada de bebida de arroz a menores de 6 años. Arroz cocido fuera de la nevera: Bacillus cereus.'}}
);
window.PACKS.push({n:51,fecha:'2026-12-17 19:30',titulo:'Huerto 15: trigo, cebada y arroz',ids:['blat','ordi','arros'],nota:'Tres cereales básicos: en Cataluña, la cebada y el trigo dominan el secano y el arroz, el Delta de l\'Ebre. Ojo con el cornezuelo en las espigas y con el arsénico del arroz.'});

window.NEWPL.push(
{id:'ponsetia',ca:'Ponsètia',es:'Flor de Pascua',sci:'Euphorbia pulcherrima',fam:'Euforbiáceas',col:'#c8202a',risk:1,tags:['toxica'],parts:'Ninguna: es ornamental',harv:[],flor:[12,1,2],
hab:'Arbusto de México que aquí se vende en maceta por Navidad. Donde no hiela nunca (Canarias, costa de Málaga, algún jardín muy resguardado del litoral) vive al aire libre y se hace un arbusto de 2–3 m.',
keys:['Lo rojo (o rosa, blanco, crema) NO son pétalos: son brácteas, hojas de color alrededor de las flores','Flores verdaderas diminutas, verdes y amarillas, en el centro de las brácteas','Hojas grandes, ovaladas, de borde entero o con algún lóbulo, con los nervios marcados','Al romper una hoja o un tallo sale un LÁTEX BLANCO'],
conf:'No se confunde con nada comestible. Otras euforbias tienen el mismo látex blanco, a menudo MÁS irritante: la corona de Cristo (Euphorbia milii), planta de interior con espinas y brácteas rojas pequeñas, y las lechetreznas silvestres de huertos y cunetas (Euphorbia helioscopia y otras), cuyo látex en los ojos puede causar una conjuntivitis fuerte. Trátalas todas igual: guantes y nada de látex en la piel ni en los ojos.',
rec:'No se recoge ni se come. Para podarla o cortar esquejes, ponte guantes, no te toques los ojos y lávate las manos al terminar.',
prep:'No tiene ningún uso alimentario ni medicinal casero.',
uses:'Planta ornamental de Navidad.',
cult:'Luz abundante pero sin sol directo fuerte, entre 15 y 22 °C y lejos de corrientes de aire, radiadores y puertas a la calle: con los cambios bruscos pierde las hojas. Riega cuando la superficie de la tierra esté seca y tira el agua que quede en el plato; el encharcamiento la pudre. Para que vuelva a ponerse roja el año siguiente: en primavera pódala a unos 15 cm (con guantes); en verano puede estar fuera, a la sombra; y desde finales de septiembre necesita unas 14 horas diarias de oscuridad total (en un armario o tapada con una caja) durante unas 8 semanas.',
cul:'Se llama flor de Pascua porque se vende para la Pascua de Navidad. El nombre ponsetia viene de Joel R. Poinsett, diplomático de Estados Unidos en México, que la llevó a su país en 1828; en México se llama cuetlaxóchitl. Tiene fama de muy venenosa, pero los grandes estudios de los centros de toxicología, con miles de casos, no describen muertes: es solo irritante.',
prec:'Es solo irritante, pero mantenla fuera del alcance de niños pequeños, perros y gatos. El látex irrita la piel y sobre todo los ojos: guantes al podarla. Las personas alérgicas al látex (el de los guantes de goma) pueden reaccionar también a esta planta.',
prob:[],ci:{},
tr:{porte:['arbusto'],flor:['roja','rosa','blanca'],umb:['no'],hoja:['entera','lobulada'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
peligro:{partes:'El LÁTEX blanco de hojas y tallos. Comer hojas o brácteas irrita, pero en poca cantidad no causa intoxicaciones graves.',
sustancia:'Látex con sustancias irritantes (diterpenos, en poca cantidad).',
sintomas:'Si la comen: escozor en la boca, babeo, náuseas, algún vómito o diarrea leve. En la piel: enrojecimiento y picor. En los ojos: escozor, lagrimeo y ojo rojo (conjuntivitis).',
tiempo:'En minutos o pocas horas; casi siempre se pasa solo en unas horas.',
piel:'Piel: lava con agua y jabón. Ojos: quita las lentillas y lava con agua tibia abundante durante 15 minutos, sin frotar; si sigue el dolor, el ojo rojo o la visión borrosa, ve a urgencias.',
auxilios:['Saca los restos de la boca y que se enjuague con agua y escupa.','No provoques el vómito.','Llama al Servicio de Información Toxicológica (91 562 04 20) si ha comido una cantidad apreciable, si es un niño pequeño o si tiene molestias.','Llama al 112 si se le hinchan los labios, la lengua o la cara, o le cuesta respirar (alergia; más probable en alérgicos al látex).'],
mascotas:'Perros y gatos: babeo, vómitos y a veces diarrea, casi siempre leves. Si ha comido mucha o los síntomas no se pasan en unas horas, llama al veterinario.',
casa:'En alto o en una habitación donde no entren niños pequeños ni mascotas, y recoge las hojas que caigan. Guantes para podarla y para limpiar el látex; lávate las manos.'}},
{id:'difenbaquia',ca:'Difenbàquia',es:'Difenbaquia',sci:'Dieffenbachia seguine (D. picta, D. amoena)',fam:'Aráceas',col:'#b8cc80',risk:2,tags:['toxica'],parts:'Ninguna: es ornamental',harv:[],flor:[],
hab:'Planta de las selvas de América tropical. Aquí solo vive en interior: salones, oficinas, centros comerciales. No aguanta el frío (por debajo de unos 15 °C sufre).',
keys:['Tallo grueso, verde y carnoso, como una caña, con anillos donde estaban las hojas viejas','Hojas GRANDES (20–45 cm), ovaladas y puntiagudas, con manchas o vetas blancas, crema o amarillentas','Pecíolo largo, con una vaina que abraza el tallo','En casa casi nunca florece: una espata verdosa, como una cala verde, con una espiga dentro'],
conf:'Se parece a la aglaonema (Aglaonema), otra arácea de interior más pequeña, con hojas más estrechas y los mismos cristales irritantes: trátala igual. También al espatifilo o cuna de Moisés (Spathiphyllum), de hojas verde oscuro sin manchas y espatas blancas, también irritante.',
rec:'No se recoge ni se come. Para podarla, cortar esquejes o limpiar las hojas, ponte guantes y, si cortas el tallo, gafas: la savia que salta a los ojos hace mucho daño. Lávate las manos y las herramientas al terminar.',
prep:'No tiene ningún uso alimentario ni medicinal casero.',
uses:'Planta ornamental de interior.',
cult:'Luz abundante sin sol directo, de 18 a 27 °C (nunca menos de 15 °C) y lejos de corrientes. Riega cuando los primeros 2–3 cm de tierra estén secos; en invierno, menos. Le gusta el ambiente húmedo: pon la maceta sobre un plato con piedras y agua. Cuando se hace alta y pierde las hojas de abajo, se puede cortar el tallo en trozos con un nudo y enraizarlos (siempre con guantes y gafas).',
cul:'En inglés se llama dumb cane, «caña muda», porque masticarla hincha la boca y la lengua y deja sin poder hablar. El nombre Dieffenbachia recuerda a Joseph Dieffenbach, jardinero jefe de los jardines imperiales de Viena en el siglo XIX.',
prec:'Masticar una hoja o un trozo de tallo da enseguida un dolor muy fuerte e hinchazón de labios, lengua y garganta, que puede dificultar tragar y, rara vez, respirar. La savia en los ojos causa lesiones dolorosas. Fuera del alcance de niños pequeños y mascotas; guantes y gafas para podarla.',
prob:[],ci:{},
tr:{porte:['hierba','arbusto'],flor:['ninguna','verde'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
peligro:{partes:'TODA la planta, sobre todo el tallo, y su savia.',
sustancia:'Cristales de oxalato cálcico en forma de aguja (rafidios), que salen disparados al masticarla, y enzimas irritantes.',
sintomas:'En la boca: dolor y quemazón intensos e inmediatos, babeo, hinchazón de labios, lengua y garganta, dificultad para tragar y para hablar; a veces vómitos. Rara vez, la hinchazón dificulta respirar. En los ojos: dolor fuerte, lagrimeo, molestia con la luz y lesiones en la córnea.',
tiempo:'Enseguida, en segundos o minutos (el dolor hace que los niños la escupan pronto). El dolor suele bajar en unas horas; la hinchazón puede durar varios días y, si fue mucha, hasta un par de semanas.',
piel:'Piel: lava con agua y jabón; puede picar y enrojecer. Ojos: quita las lentillas, lava con agua tibia abundante durante 15 minutos sin frotar y ve a urgencias aunque mejore: puede lesionar la córnea.',
auxilios:['Saca los restos de la boca con los dedos o una gasa y límpiala con un paño mojado en agua fría; que se enjuague y escupa.','No provoques el vómito. Si traga bien, unos sorbos de agua fría pueden aliviar.','Llama al Servicio de Información Toxicológica (91 562 04 20) aunque parezca poca cosa.','Llama al 112 si le cuesta respirar o tragar, babea sin parar, le cambia la voz o se le hinchan mucho la lengua o la garganta.'],
mascotas:'Perros y gatos: babeo intenso, se tocan la boca con la pata, sacuden la cabeza, vomitan o no quieren comer; a veces les cuesta tragar o respirar. Llama al veterinario.',
casa:'Mejor no tenerla si hay niños pequeños o un gato que mordisquee plantas. Si la tienes, en alto y lejos del suelo, y recoge las hojas que caigan. Guantes y gafas para podarla; lava herramientas y manos.'}},
{id:'potus',ca:'Potus',es:'Potus (poto)',sci:'Epipremnum aureum',fam:'Aráceas',col:'#9cc04a',risk:1,tags:['toxica'],parts:'Ninguna: es ornamental',harv:[],flor:[],
hab:'Trepadora de las selvas de la Polinesia francesa. Aquí es una de las plantas de interior más comunes: colgante, en estanterías o trepando por un tutor de musgo. No aguanta las heladas.',
keys:['Tallo largo, colgante o trepador, con una raíz aérea marrón en cada nudo','Hojas en forma de corazón, gruesas y brillantes, verdes con manchas o vetas amarillas o blancas','El pecíolo tiene un surco por encima','En casa no florece'],
conf:'Se confunde con el filodendro trepador (Philodendron hederaceum), también colgante y de hojas en corazón, con los mismos cristales irritantes: trátalo igual. El filodendro tiene las hojas más finas y blandas, con el corazón más marcado, y cada hoja nueva sale envuelta en una vaina que se seca y cae.',
rec:'No se recoge ni se come. Para podarlo o cortar esquejes, guantes; lávate las manos al terminar.',
prep:'No tiene ningún uso alimentario ni medicinal casero.',
uses:'Planta ornamental de interior.',
cult:'Aguanta casi todo: luz indirecta (con poca luz pierde las manchas amarillas), de 15 a 30 °C y riego cuando la tierra esté seca hasta medio dedo; le sienta peor el exceso de agua que la sequía. Se multiplica muy fácil: corta un trozo de tallo con 2–3 nudos (con guantes) y ponlo en un vaso de agua; en 2–4 semanas echa raíces.',
cul:'Se le llama planta del dinero y, en inglés, devil\'s ivy («hiedra del diablo») porque es casi imposible de matar. En la selva y en jardines tropicales trepa por los árboles y saca hojas de casi un metro, con cortes; en maceta se queda en la forma joven, de hojas pequeñas.',
prec:'Masticarlo irrita la boca: escozor, babeo e hinchazón. Los gatos lo mordisquean a menudo. Fuera del alcance de niños pequeños y mascotas.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['ninguna'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
peligro:{partes:'Toda la planta (hojas y tallos) y su savia.',
sustancia:'Cristales de oxalato cálcico en forma de aguja (rafidios), como la difenbaquia, aunque en general con efectos más leves.',
sintomas:'Escozor y dolor en la boca, babeo, hinchazón de labios y lengua, a veces vómitos. En los ojos: escozor y ojo rojo.',
tiempo:'Enseguida, en minutos. Suele mejorar en unas horas.',
piel:'Piel: lava con agua y jabón. Ojos: quita las lentillas y lava con agua tibia abundante durante 15 minutos, sin frotar; si sigue el dolor o el ojo rojo, ve a urgencias.',
auxilios:['Saca los restos de la boca; que se enjuague con agua fría y escupa.','No provoques el vómito. Si traga bien, unos sorbos de agua fría pueden aliviar.','Llama al Servicio de Información Toxicológica (91 562 04 20) si ha masticado hojas, sobre todo si es un niño, o si tiene molestias.','Llama al 112 si le cuesta respirar o tragar o se le hinchan mucho la lengua o la garganta.'],
mascotas:'Gatos y perros: babeo, se tocan la boca, vómitos, no quieren comer. Llama al veterinario si no se pasa pronto o si le cuesta tragar o respirar.',
casa:'Colgado en alto y sin tallos que lleguen al suelo; recoge las hojas que caigan. Con gatos, mejor en una habitación donde no entren.'}}
);
window.PACKS.push({n:52,fecha:'2026-12-18 04:00',titulo:'Tóxicas de casa 1: flor de Pascua, difenbaquia y potus',ids:['ponsetia','difenbaquia','potus'],nota:'Primer pack de plantas tóxicas: no se usan, se aprende a reconocerlas y a tenerlas sin sustos. Nueva pestaña «Peligro» (síntomas, primeros auxilios, perros y gatos) y filtro «Tóxica» en la lista.'});

window.NEWPL.push(
{id:'baladre',ca:'Baladre',es:'Adelfa',sci:'Nerium oleander',fam:'Apocináceas',col:'#e88ab0',risk:3,tags:['toxica'],parts:'Ninguna: toda la planta es muy tóxica',harv:[],flor:[5,6,7,8,9,10],
hab:'Silvestre en ramblas y torrentes secos del sur y el este de la península y de Eivissa; en Cataluña es espontánea solo en las ramblas del sur, y en el resto se ve plantada: jardines, parques, patios, paseos marítimos y medianas de carreteras y autopistas, porque aguanta la sequía, el viento y la contaminación.',
keys:['Arbusto de 2–5 m, siempre verde, con muchos tallos desde la base','Hojas largas y estrechas (10–20 cm), duras como cuero, de 3 en 3 o de 2 en 2, con el nervio central claro muy marcado y muchos nervios finos paralelos','Flores grandes de 5 pétalos girados como una hélice, rosas, blancas, rojas o salmón (a veces dobles), en ramilletes al final de las ramas','Frutos: vainas largas (8–16 cm) que se abren y sueltan semillas con pelos','Las hojas estrujadas no huelen a nada'],
conf:'PELIGRO: la confusión más peligrosa es con el LAUREL de cocina (Laurus nobilis); a la adelfa también la llaman «laurel rosa». El laurel tiene las hojas ALTERNAS (de una en una), más cortas y anchas, con el borde algo ondulado, y huele a laurel al partirlas; la adelfa las tiene de 3 en 3 (o de 2 en 2), largas y estrechas, y no huelen. Sus hojas también recuerdan a las de los sauces (Salix) y a las del eucalipto: si no estás seguro de qué planta es, no la uses nunca en la cocina, ni sus ramas como pinchos de barbacoa.',
rec:'No se recoge ni se usa: es muy tóxica. Para podarla, guantes y manga larga, y lávate las manos. NO quemes los restos (el humo es tóxico), no los eches al compost del huerto ni se los des a animales: llévalos a la recogida de restos vegetales o al punto limpio.',
prep:'No tiene ningún uso alimentario ni medicinal casero. No uses sus ramas como pinchos ni para remover comida, ni sus flores para adornar platos.',
uses:'Planta ornamental de jardín.',
cult:'Pleno sol, cualquier suelo; aguanta la sequía, el viento y el salitre. Se poda al final del invierno, con guantes. Si hay niños pequeños o animales que mordisquean (perros jóvenes, caballos, cabras), mejor no plantarla o dejarla fuera de su alcance. El agua del jarrón donde ha habido flores de adelfa también es tóxica.',
cul:'Es la planta típica de las ramblas mediterráneas, y los autores griegos y romanos ya avisaban de que era veneno para el ganado. Su veneno actúa sobre el corazón, como el de la dedalera. Hay intoxicaciones por hacer infusiones con sus hojas creyendo que eran de laurel o de otra planta medicinal.',
prec:'MUY TÓXICA, puede matar: hojas, flores, tallos, semillas y savia, también secas, además del humo al quemarla y el agua del jarrón. Afecta al corazón. Si alguien ha comido o mordido cualquier parte, llama al 112. No la confundas con el laurel de cocina. Guantes para podarla y no quemes los restos.',
prob:[],ci:{},
tr:{porte:['arbusto'],flor:['rosa','blanca','roja'],umb:['no'],hoja:['lineal','entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada','seco','humedo']},
peligro:{partes:'TODA la planta, verde o seca: hojas, flores, tallos, semillas y savia. También el humo de quemarla y el agua del jarrón donde ha habido flores.',
sustancia:'Glucósidos cardiacos (oleandrina y otros), parecidos a los de la dedalera: alteran el ritmo del corazón.',
sintomas:'Primero náuseas, vómitos, dolor de barriga y diarrea. Después mareo, debilidad, confusión, pulso lento o irregular, bajada de tensión y arritmias que pueden ser mortales. A veces se ve borroso o con un tono amarillento.',
tiempo:'Los vómitos suelen empezar en las primeras horas; las alteraciones del corazón pueden llegar más tarde (hasta el día siguiente) y durar varios días. Aunque al principio esté bien, necesita vigilancia en el hospital.',
piel:'La savia puede irritar la piel: lava con agua y jabón. En los ojos, quita las lentillas y lava con agua tibia abundante durante 15 minutos; si sigue la molestia, ve a urgencias.',
auxilios:['Llama al 112 enseguida, aunque no tenga síntomas: es una intoxicación de hospital.','Saca los restos de la boca; que se enjuague y escupa. No provoques el vómito.','Llévate un trozo de la planta o una foto, y apunta la hora.','Mientras llega la ayuda, si tienes dudas, el Servicio de Información Toxicológica (91 562 04 20) te orienta. En el hospital hay tratamientos específicos.'],
mascotas:'Muy tóxica también para perros, gatos, caballos, cabras y ovejas: vómitos, diarrea, decaimiento y arritmias que pueden ser mortales. Si un animal la ha mordido, llama YA al veterinario de urgencias. No les des nunca restos de poda.',
casa:'Si la tienes, que los niños sepan que no se toca. Guantes al podarla; nada de quemar las ramas ni de usarlas como pinchos de barbacoa, y no pongas sus flores en jarrones donde puedan beber niños o animales.'}},
{id:'teix',ca:'Teix',es:'Tejo',sci:'Taxus baccata',fam:'Taxáceas',col:'#d8302a',risk:3,tags:['toxica'],parts:'Ninguna: hojas, semillas y corteza son muy tóxicas',harv:[],flor:[2,3,4],
hab:'Árbol de montaña, escaso, de bosques húmedos y sombríos, barrancos y umbrías: Pirineo y Prepirineo, Montseny, Ports y otras sierras. Muy plantado en jardines, parques, cementerios y como seto recortado.',
keys:['Árbol o arbusto siempre verde, de crecimiento muy lento, con la corteza rojiza que se desprende en placas finas','Hojas planas como agujas blandas (1–3 cm), verde oscuro brillante por encima y verde claro amarillento por debajo, SIN bandas blancas, en dos filas a los lados de la rama','No huele a resina al estrujarlo y no da piñas','Pies macho y hembra. Las hembras dan en otoño «bolitas» ROJAS, blandas, abiertas por arriba, con una semilla oscura dentro'],
conf:'Se confunde con los abetos (Abies alba) y otras coníferas de jardín: el abeto tiene las agujas con DOS BANDAS BLANCAS por debajo, huele a resina y da piñas; el tejo no tiene bandas blancas, no huele a resina y no da piñas, sino frutos rojos. Si haces infusión de agujas de pino o de abeto, asegúrate de que no es tejo. Por las hojas estrechas también puede recordar al romero, que huele mucho y tiene las hojas blanquecinas y enrolladas por debajo. Los frutos rojos atraen a los niños: la pulpa roja casi no es tóxica, pero la SEMILLA de dentro sí, y mucho.',
rec:'No se recoge ni se usa. Para podar un seto de tejo, guantes; recoge todos los restos y no los dejes al alcance de animales (caballos, vacas, cabras, perros). Es escaso en el monte: no lo cortes.',
prep:'No tiene ningún uso alimentario ni medicinal casero. La industria farmacéutica obtiene del tejo medicamentos contra el cáncer (paclitaxel, docetaxel), pero la planta es un veneno.',
uses:'Árbol ornamental y de setos; madera muy apreciada para arcos y tallas.',
cult:'Aguanta la sombra, el frío y la poda intensa, y crece muy despacio. Si lo plantas, lejos de zonas de juego y de pastos o cercados de animales, y recoge siempre los restos de poda.',
cul:'Árbol sagrado para celtas e íberos y plantado junto a iglesias y cementerios; puede vivir más de mil años. Con su madera se hacían los arcos largos ingleses. Los autores romanos cuentan que los cántabros usaban su veneno para no caer prisioneros.',
prec:'MUY TÓXICO, puede matar en pocas horas: hojas (también secas), semillas y corteza. Si alguien ha comido hojas o masticado semillas, llama al 112. Muy peligroso para caballos y ganado.',
prob:[],ci:{},
tr:{porte:['arbol','arbusto'],flor:['ninguna'],umb:['no'],hoja:['lineal'],olor:['no'],cuad:['no'],def:['no'],hab:['bosque','cultivada']},
peligro:{partes:'Hojas (verdes y secas), semillas, corteza y madera. La pulpa roja del fruto casi no es tóxica, pero la semilla de dentro sí: masticada o rota libera el veneno.',
sustancia:'Taxinas: alcaloides que bloquean el corazón.',
sintomas:'Náuseas, vómitos, dolor de barriga, mareo, pupilas dilatadas y debilidad; después pulso muy lento o irregular, bajada de tensión, desmayo, convulsiones y parada cardiaca. A veces la primera señal es el desmayo.',
tiempo:'Rápido: suele empezar entre media hora y 3–4 horas después. Puede matar en pocas horas. No hay un antídoto específico: el tratamiento es de hospital.',
piel:'Tocarlo no es peligroso; lávate las manos después de podarlo.',
auxilios:['Llama al 112 enseguida, aunque no tenga síntomas: puede empeorar muy deprisa.','Saca los restos de la boca; que se enjuague y escupa. No provoques el vómito.','Si se desmaya o no respira con normalidad, sigue las instrucciones del 112 (reanimación).','Lleva una rama o una foto. Si tienes dudas mientras llega la ayuda, el Servicio de Información Toxicológica (91 562 04 20) te orienta.'],
mascotas:'Mortal para caballos, vacas, ovejas y cabras, y también para perros y gatos, incluso con pocas hojas; a veces se los encuentra muertos sin síntomas previos. Si un animal lo ha comido, llama YA al veterinario. No tires restos de poda a pastos ni cercados.',
casa:'Si tienes un seto de tejo, enseña a los niños que sus bolitas rojas no se comen y recoge las que caigan. Recoge siempre la poda: las ramas secas siguen siendo tóxicas.'}},
{id:'rici',ca:'Ricí',es:'Ricino',sci:'Ricinus communis',fam:'Euforbiáceas',col:'#b04a4a',risk:3,tags:['toxica'],parts:'Ninguna: las semillas son mortales',harv:[],flor:[5,6,7,8,9,10],
hab:'De origen africano, asilvestrado en solares, ramblas, rieras, márgenes de ríos y descampados cerca de la costa; también plantado en jardines por sus hojas grandes, a veces rojizas. Donde no hiela se hace un arbusto de 2–4 m.',
keys:['Hojas MUY grandes (hasta 50 cm), en forma de mano con 5–11 lóbulos dentados, con el rabillo pegado por dentro de la hoja, no en el borde','Tallos gruesos y huecos, verdes o rojizos, a menudo con un polvillo blanquecino','Racimos con flores femeninas rojas arriba y masculinas amarillentas abajo','Frutos: cápsulas con PINCHOS blandos, con 3 semillas','Semillas como judías pequeñas, brillantes, jaspeadas de marrón, gris y blanco, con un bultito claro en un extremo'],
conf:'Las semillas parecen judías pintas o garrapatas (eso quiere decir ricinus): si ves «judías» en un arbusto con frutos de pinchos, son de ricino. Las hojas recuerdan a las de la higuera (Ficus carica), que son ásperas, de 3–5 lóbulos redondeados, con el rabillo en el borde y látex blanco; el ricino no tiene látex. Los frutos con pinchos recuerdan a los del estramonio (Datura stramonium), también muy tóxico, de flores blancas en trompeta.',
rec:'No se recoge ni se usa. Si lo arrancas o lo podas, guantes; recoge todas las cápsulas y semillas y tíralas a la basura, fuera del alcance de niños y animales. No guardes ni regales sus semillas, ni hagas collares o pulseras con ellas.',
prep:'No tiene ningún uso alimentario ni medicinal casero. El aceite de ricino de farmacia se obtiene en la industria y no lleva la toxina; intentar sacarlo en casa es peligrosísimo.',
uses:'Planta ornamental y oleaginosa industrial (aceite de ricino, lubricantes).',
cult:'No se recomienda plantarlo si hay niños o animales. Crece muy deprisa, al sol y con calor, y en el litoral se asilvestra con facilidad. Si lo tienes, corta los racimos de flores antes de que formen semillas.',
cul:'Se cultiva desde el antiguo Egipto por su aceite, usado como purgante y para las lámparas. La ricina, la toxina de sus semillas, es una de las sustancias naturales más venenosas que se conocen.',
prec:'MUY TÓXICO, puede matar: unas pocas semillas masticadas pueden ser mortales, sobre todo en niños. Los síntomas tardan horas en aparecer. Si alguien ha masticado o tragado semillas, llama al 112 aunque esté bien. La planta y el polvo de las semillas también pueden dar alergia.',
prob:[],ci:{},
tr:{porte:['arbusto','hierba'],flor:['roja','verde'],umb:['no'],hoja:['lobulada'],olor:['no'],cuad:['no'],def:['no'],hab:['ruderal','humedo','cultivada']},
peligro:{partes:'Sobre todo las SEMILLAS: masticadas o partidas son mortales. Tragadas enteras, con la cubierta intacta, suelen soltar menos veneno, pero hay que actuar igual. Las hojas son mucho menos tóxicas.',
sustancia:'Ricina, una proteína que destruye las células, en las semillas. Las hojas tienen ricinina, menos tóxica.',
sintomas:'Náuseas, vómitos y dolor de barriga fuertes, diarrea a veces con sangre, mucha sed y deshidratación; después debilidad, bajada de tensión y daño del hígado, los riñones y la sangre. Puede ser mortal a los pocos días.',
tiempo:'Engañoso: los síntomas suelen tardar varias horas en aparecer (de 2 a 24). Que esté bien al principio NO quiere decir que no haya peligro.',
piel:'Tocar la planta no es peligroso. Algunas personas tienen alergia a la planta o al polvo de las semillas (picor, estornudos, asma): lava la piel y aléjate.',
auxilios:['Llama al 112 enseguida si ha masticado o tragado alguna semilla, aunque esté bien.','Saca los restos de la boca; que se enjuague y escupa. No provoques el vómito.','Guarda las semillas o cápsulas que queden, o haz una foto, y apunta la hora y cuántas pueden haber sido.','Si tienes dudas, el Servicio de Información Toxicológica (91 562 04 20) te orienta, pero no esperes a que aparezcan síntomas.'],
mascotas:'Mortal también para perros, gatos, caballos y aves. Los perros a veces se comen las semillas o abonos orgánicos hechos con torta de ricino: vómitos, diarrea con sangre, decaimiento. Llama YA al veterinario.',
casa:'Mejor no tenerlo donde haya niños o animales. Si aparece en tu jardín o huerto, arráncalo con guantes antes de que dé semillas. Ojo con pulseras y collares de semillas exóticas: algunos llevan semillas de ricino o de regaliz americano (Abrus), también mortales.'}}
);
window.PACKS.push({n:53,fecha:'2026-12-18 04:10',titulo:'Tóxicas de casa 2: adelfa, tejo y ricino',ids:['baladre','teix','rici'],nota:'Tres plantas que pueden matar y que se ven en jardines, setos y solares: la adelfa (que se confunde con el laurel), el tejo (de bolitas rojas) y el ricino (de semillas como judías). Ante cualquier ingestión, 112.'});

window.NEWPL.push(
{id:'estramoni',ca:'Estramoni',es:'Estramonio (hierba del diablo)',sci:'Datura stramonium',fam:'Solanáceas',col:'#f4f2ec',risk:3,tags:['toxica'],parts:'Ninguna: toda la planta es muy tóxica',harv:[],flor:[6,7,8,9,10],
hab:'Mala hierba de verano de huertos, campos de regadío (maíz, hortalizas), solares, escombreras, márgenes de caminos y orillas de ríos, en suelos removidos y ricos. Frecuente en toda Cataluña por debajo de la montaña.',
keys:['Hierba anual robusta de 30–120 cm, con el tallo grueso que se ramifica en horquilla','Hojas grandes (10–20 cm), ovaladas, con dientes o lóbulos irregulares y puntiagudos; huelen MAL al estrujarlas','Flores grandes (6–10 cm) en TROMPETA, blancas o violáceas, solitarias en las horquillas, que se abren al atardecer','Fruto: cápsula erguida del tamaño de una nuez, cubierta de PINCHOS, que se abre en 4 partes llenas de semillas negras en forma de riñón'],
conf:'PELIGRO: de joven crece entre las hortalizas y sus hojas se pueden recoger por error con las de espinaca, acelga o bledo (Amaranthus); las del estramonio huelen mal y tienen dientes grandes e irregulares. Sus semillas pueden colarse en cosechas de grano y legumbres: limpia bien lo que cultives. Se parece a la trompeta de ángel o floripondio (Brugmansia), arbusto de jardín con trompetas COLGANTES, igual de tóxico. La cápsula de pinchos recuerda a la del ricino y a la del castaño de Indias, también tóxicas.',
rec:'No se recoge ni se usa. Arráncalo del huerto con guantes antes de que dé cápsulas, y tíralo a la basura de restos, no al compost; lávate las manos y no te toques los ojos.',
prep:'No tiene ningún uso casero. Antiguamente se fumaba para el asma y hoy hay intoxicaciones graves de quien lo toma «para experimentar»: la dosis tóxica es imprevisible.',
uses:'Ninguno: mala hierba tóxica.',
cult:'No se cultiva. En el huerto, escarda las plántulas pronto: una sola planta suelta cientos de semillas que viven muchos años en el suelo.',
cul:'Se le llama hierba del diablo, burladora o higuera loca. Contiene las mismas sustancias que la belladona y se usó como planta de brujería y de medicina antigua. Tocar los ojos con las manos manchadas de su jugo dilata la pupila.',
prec:'MUY TÓXICO, puede matar: toda la planta, sobre todo las semillas. Provoca delirio, alucinaciones, fiebre y taquicardia que pueden durar días. Si alguien lo ha comido, fumado o bebido en infusión, llama al 112. Arráncalo del huerto con guantes.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['blanca','lila'],umb:['no'],hoja:['entera','lobulada'],olor:['si'],cuad:['no'],def:['no'],hab:['ruderal','cultivada']},
peligro:{partes:'Toda la planta, sobre todo las SEMILLAS y las flores. También tomada en infusión o fumada. Su jugo en los ojos dilata la pupila.',
sustancia:'Alcaloides tropánicos (atropina, escopolamina, hiosciamina), los mismos de la belladona.',
sintomas:'Boca muy seca y sed, piel roja, seca y caliente, fiebre, pupilas muy dilatadas y visión borrosa, corazón muy rápido, no poder orinar; agitación, confusión, delirio y alucinaciones; en casos graves, convulsiones y coma.',
tiempo:'Empieza entre media hora y pocas horas después. Puede durar uno o varios días. Necesita hospital.',
piel:'Lava con agua y jabón. Si el jugo ha llegado a los ojos, lávalos 15 minutos con agua tibia; la pupila dilatada y la visión borrosa pueden durar horas o días: consulta.',
auxilios:['Llama al 112 enseguida, aunque todavía esté bien.','Saca los restos de la boca; que se enjuague y escupa. No provoques el vómito.','Si está agitado o confuso, no lo dejes solo: ambiente tranquilo y fresco, aparta objetos peligrosos y no lo dejes conducir.','Guarda un trozo de la planta o una foto. Si tienes dudas, el Servicio de Información Toxicológica (91 562 04 20) te orienta.'],
mascotas:'Muy tóxico para perros, gatos, caballos y ganado: pupilas dilatadas, agitación, corazón rápido, estreñimiento o cólico. Llama YA al veterinario. Ojo con el forraje o el grano contaminado con sus semillas.',
casa:'Si sale en el huerto o en el jardín, arráncalo con guantes antes de que dé cápsulas. No dejes que los niños jueguen con sus frutos de pinchos ni con sus flores.'}},
{id:'sarriassa',ca:'Sarriassa',es:'Aro (hierba de culebra)',sci:'Arum italicum',fam:'Aráceas',col:'#e05a2a',risk:2,tags:['toxica'],parts:'Ninguna: toda la planta es tóxica',harv:[],flor:[4,5],
hab:'Muy común en sitios frescos y algo sombríos: setos, márgenes de huertos y acequias, bosques de ribera, olivares y huertos abandonados, por toda Cataluña. En la montaña húmeda vive su pariente Arum maculatum, igual de tóxico.',
keys:['Hojas en forma de PUNTA DE FLECHA, grandes y brillantes, con los nervios en red; a menudo con las venas blanquecinas. Salen en otoño y se mantienen todo el invierno','En primavera, una espata grande, blanco-verdosa o amarillenta, como una cala, que envuelve una espiga amarilla','En verano las hojas se secan y solo queda un tallo desnudo con una espiga de BAYAS ROJO-ANARANJADAS muy vistosas','Bajo tierra, un tubérculo'],
conf:'En primavera sus hojas aparecen junto a las del ajo de oso (Allium ursinum), las de las acederas (Rumex) y otras verduras silvestres: el ajo de oso huele a AJO y tiene los nervios paralelos; las acederas saben ácidas y tienen la base de la hoja diferente. El aro tiene forma de flecha, nervios en red y NO huele a ajo. Sus bayas rojas, en verano, atraen a los niños. En casa, se parece a la cala (Zantedeschia), también irritante.',
rec:'No se recoge ni se usa. Si lo arrancas, guantes: el jugo irrita la piel.',
prep:'No tiene ningún uso casero. El tubérculo se comió antiguamente en épocas de hambre después de secarlo y cocerlo mucho, pero crudo o mal preparado quema la boca y es tóxico.',
uses:'Ninguno: planta silvestre tóxica (a veces ornamental por sus hojas jaspeadas).',
cult:'A veces se planta en jardines de sombra por sus hojas de invierno. Si hay niños, corta las espigas de bayas antes de que se pongan rojas.',
cul:'En catalán también se llama rapa o rapa de frare; en castellano, aro, yaro o hierba de culebra. La espiga se calienta al florecer para atraer a pequeñas moscas que quedan atrapadas un tiempo en la espata y salen cargadas de polen.',
prec:'Toda la planta es tóxica e irritante, sobre todo las bayas rojas y el tubérculo: queman la boca y la garganta. No la confundas con el ajo de oso ni con las acederas. Que los niños no se coman las bayas.',
prob:[],ci:{},
tr:{porte:['hierba'],flor:['verde','blanca'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['humedo','bosque','ruderal']},
peligro:{partes:'Toda la planta: hojas, bayas rojas (lo que más se comen los niños) y tubérculo.',
sustancia:'Cristales de oxalato cálcico en forma de aguja (rafidios) y otras sustancias irritantes.',
sintomas:'Dolor y quemazón inmediatos en la boca y la garganta, babeo, hinchazón de labios y lengua, dificultad para tragar; a veces vómitos y diarrea. Rara vez la hinchazón dificulta respirar.',
tiempo:'Enseguida, en minutos: la quemazón hace que se escupa pronto. Suele mejorar en unas horas; la hinchazón puede durar más.',
piel:'Piel: lava con agua y jabón; puede picar y enrojecer. Ojos: quita las lentillas, lava con agua tibia abundante 15 minutos y ve a urgencias si sigue el dolor.',
auxilios:['Saca los restos de la boca; que se enjuague con agua fría y escupa.','No provoques el vómito. Si traga bien, unos sorbos de agua fría pueden aliviar.','Llama al Servicio de Información Toxicológica (91 562 04 20), sobre todo si es un niño o se ha comido varias bayas.','Llama al 112 si le cuesta respirar o tragar, babea sin parar o se le hincha mucho la lengua o la garganta.'],
mascotas:'Perros y gatos: babeo, se tocan la boca, vómitos, no quieren comer; a veces les cuesta tragar. Llama al veterinario.',
casa:'Si sale en tu huerto o jardín y hay niños, arráncalo con guantes o corta las espigas antes de que tengan bayas rojas.'}},
{id:'lantana',ca:'Lantana',es:'Lantana (bandera española)',sci:'Lantana camara',fam:'Verbenáceas',col:'#f0a030',risk:2,tags:['toxica'],parts:'Ninguna: las bayas verdes son tóxicas',harv:[],flor:[5,6,7,8,9,10,11],
hab:'Arbusto de América tropical muy plantado en jardines, rotondas y terrazas del litoral, porque florece meses y aguanta el calor y la sequía. En zonas cálidas se escapa de los jardines; en Canarias es una especie invasora.',
keys:['Arbusto de 0,5–2 m, con los tallos de sección cuadrada, a menudo con pequeños aguijones','Hojas opuestas, ovaladas, con el borde festoneado y ÁSPERAS como papel de lija; huelen fuerte al frotarlas','Flores diminutas en ramilletes redondos y planos, de varios colores a la vez (amarillo en el centro, naranja, rojo o rosa por fuera), que cambian de color al envejecer','Fruto: racimito de bayas redondas pequeñas, VERDES y después negro-violáceas y brillantes'],
conf:'Sus bayas negras en racimito pueden recordar a las del saúco (Sambucus nigra), que crecen en grandes ramilletes planos; no comas ninguna baya de jardín si no estás seguro. Es de la misma familia que la hierba luisa (Aloysia citrodora), que tiene hojas lanceoladas, lisas y con olor a limón; las de la lantana son ásperas, anchas y de olor fuerte. La lantana montevidensis, rastrera y de flores lilas, es parecida.',
rec:'No se recoge ni se usa. Para podarla, guantes: las hojas ásperas irritan algunas pieles.',
prep:'No tiene ningún uso alimentario ni medicinal casero.',
uses:'Planta ornamental de jardín.',
cult:'Pleno sol, poco riego y suelo bien drenado; teme las heladas fuertes. Poda fuerte al final del invierno (con guantes). Si hay niños pequeños o animales, corta los racimos de bayas verdes después de la floración.',
cul:'En España se la llama bandera española por sus flores amarillas y rojas. Es una de las peores plantas invasoras del mundo en zonas tropicales, y es tóxica para el ganado, que se intoxica del hígado.',
prec:'Las BAYAS VERDES son lo más tóxico (las maduras negras, menos, pero tampoco se comen); las hojas también. Que los niños no se coman las bayas. Las hojas ásperas pueden irritar la piel.',
prob:[],ci:{},
tr:{porte:['arbusto'],flor:['amarilla','naranja','roja','rosa'],umb:['no'],hoja:['entera'],olor:['si'],cuad:['si'],def:['espinas','no'],hab:['cultivada','seco']},
peligro:{partes:'Sobre todo las BAYAS VERDES; también las hojas. Las bayas maduras (negras) tienen menos tóxico, pero no se comen.',
sustancia:'Lantadenos (triterpenos) que dañan el hígado, sobre todo en el ganado.',
sintomas:'Vómitos, dolor de barriga y diarrea; en casos más serios, debilidad, adormecimiento, pupilas dilatadas, respiración lenta o dificultad para respirar y, rara vez, daño del hígado. En el ganado, daño del hígado y quemaduras con el sol. Las hojas pueden dar dermatitis.',
tiempo:'En pocas horas. Con un par de bayas suele quedarse en molestias de estómago, pero en niños pequeños hay que llamar.',
piel:'Las hojas ásperas pueden irritar o dar picor: lava con agua y jabón.',
auxilios:['Saca los restos de la boca y que se enjuague y escupa.','No provoques el vómito.','Llama al Servicio de Información Toxicológica (91 562 04 20), sobre todo si es un niño pequeño o ha comido bayas verdes.','Llama al 112 si está muy adormilado, le cuesta respirar o no responde.'],
mascotas:'Perros y gatos que comen bayas: vómitos, diarrea, decaimiento. Caballos, vacas, ovejas y cabras: daño del hígado y quemaduras con el sol. Llama al veterinario.',
casa:'Si hay niños pequeños, corta los racimos de bayas verdes después de la floración o elige otra planta. Guantes para podarla.'}}
);
window.PACKS.push({n:54,fecha:'2026-12-18 04:20',titulo:'Tóxicas de casa 3: estramonio, aro y lantana',ids:['estramoni','sarriassa','lantana'],nota:'El estramonio, que se cuela en los huertos; el aro, de bayas rojas en los setos; y la lantana, de jardín, con bayas verdes tóxicas. Con este pack terminan las tóxicas de esta tanda.'});

window.NEWPL.push(
{id:'pomera',ca:'Pomera',es:'Manzano',sci:'Malus domestica',fam:'Rosáceas',col:'#f6dce4',risk:1,tags:['huerto','frutal','coc'],parts:'Frutos (manzanas)',harv:[6,7,8,9,10],flor:[4,5],
hab:'Cultivado en huertos y fincas de toda Cataluña; las grandes plantaciones están en Girona (Empordà) y en Lleida. Necesita frío en invierno. El manzano silvestre (Malus sylvestris) vive en bosques húmedos y setos de la montaña.',
keys:['Árbol de 3–8 m (en cultivo, más bajo por la poda), de copa redondeada','Hojas ovaladas, con el borde aserrado, algo peludas por debajo','Flores de 5 pétalos blancos con el dorso ROSADO, en ramilletes, con las anteras AMARILLAS; abril–mayo','Fruto: manzana, hundida en los dos extremos, con las semillas en 5 celdas de pergamino'],
conf:'Se parece al peral: el peral tiene las anteras ROJO-VIOLÁCEAS, los pétalos blancos puros, las hojas brillantes con el rabillo largo, y la pera se estrecha hacia el rabillo y tiene granitos en la carne. El manzano silvestre (Malus sylvestris) da manzanitas ácidas que solo se comen cocidas. Ojo con las SEMILLAS: tienen amigdalina, que libera cianuro si se mastican o se muelen en cantidad; unas pocas tragadas enteras no son peligrosas.',
rec:'Cosecha cuando la manzana se suelta al girarla un poco hacia arriba y las semillas ya están marrones. Las de invierno se recogen algo antes y acaban de madurar guardadas.',
prep:'Cruda, asada al horno, en compota, tarta, confitura, sidra y vinagre; con carne de cerdo o de pato y en coques.',
uses:'Fruta con fibra (pectina) y vitamina C; la manzana rallada o asada es un remedio casero clásico para la diarrea leve.',
cult:'Ver la pestaña Huerto.',
cul:'La poma de Girona tiene Indicación Geográfica Protegida. Las manzanas se conservaban todo el invierno en las golfas (desvanes) de las masías, extendidas sobre paja.',
prec:'Las semillas tienen amigdalina: no mastiques ni muelas puñados de semillas. Algunas personas alérgicas al polen de abedul o a otras frutas de la familia de las rosáceas notan picor en la boca al comer manzana cruda.',
prob:[],ci:{},
tr:{porte:['arbol'],flor:['blanca','rosa'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{trasplante:[11,12,1,2],cosecha:[6,7,8,9,10],
sol:'Pleno sol.',suelo:'Profundo, fresco y bien drenado; aguanta algo de cal según el portainjerto.',
riego:'Regular en verano, sobre todo los primeros años y mientras engorda el fruto: 1–2 riegos profundos por semana.',
marco:'Según el portainjerto: enano (M9), 1–1,5 m entre árboles; semivigoroso (MM106), 3–4 m; franco (de semilla), 6–8 m.',
necesita:'Frío en invierno (según la variedad, de unas 600 a 1.200 horas por debajo de 7 °C) y otra variedad cerca que florezca a la vez.',
pasos:['Planta a raíz desnuda en reposo (noviembre–febrero), con el injerto (el bulto del tronco) por encima de la tierra.','Pon un tutor y riega bien aunque llueva.','Los primeros inviernos, poda de formación en vaso o en eje.','En junio, aclara los frutos: deja 1–2 por ramillete.','Cosecha cuando se suelten girándolos un poco.'],
asociar:'consuelda, capuchina, ajos o cebollino al pie; abono verde o hierba segada entre filas.',
noasociar:'nogal cerca (sus raíces frenan a otras plantas).',
rotacion:'No lo plantes donde acabas de arrancar otro manzano o peral: el suelo «cansado» le hace crecer mal. Cambia de sitio o renueva bien la tierra del hoyo.',
plagas:['Carpocapsa (el gusano de la manzana): trampas de feromona, cartón ondulado atado al tronco y embolsar los frutos.','Pulgones (verde y lanudo): favorece las mariquitas; jabón potásico.','Moteado (manchas negras en hojas y frutos) y oídio: variedades resistentes, poda que airee y recoger las hojas caídas.','Fuego bacteriano (ramas que se secan como quemadas): poda 30 cm por debajo, desinfecta la tijera y avisa al Servei de Sanitat Vegetal de la Generalitat (por la oficina comarcal de Agricultura). Casi toda Cataluña es zona protegida: compra los frutales con pasaporte fitosanitario y no traigas plantas ni púas de fuera.','Chinche marmorada (Halyomorpha halys), un chinche marrón que pica los frutos y los deja deformes, con zonas duras y corchosas: redes antiinsectos y recoger las chinches a mano.'],
cosechar:'Cuando se suelta al girarla y las semillas están oscuras.',
conservar:'En un sitio fresco (0–4 °C) y algo húmedo, sin golpes y sin que se toquen: las de invierno aguantan meses. Sueltan etileno, que hace madurar lo de alrededor: guárdalas aparte.',
variedades:'Golden, Gala, Fuji, Granny Smith, Pink Lady, Reineta (gris y blanca); antiguas y locales: poma de Sant Joan (muy temprana, finales de junio) y otras de masía que se conservan en bancos de semillas y fincas.',
toxico:'Semillas con amigdalina (libera cianuro al masticarlas o molerlas): no te comas puñados de semillas masticadas; unas pocas tragadas enteras no son peligrosas. Ante una ingestión grande: 91 562 04 20. Perros y gatos: no dejes que muerdan huesos, pepitas ni ramas cortadas (cianuro y obstrucción intestinal); ante dudas, al veterinario.',
poda:'En invierno (diciembre–febrero), en reposo: quita ramas secas, cruzadas y chupones (ramas que suben rectas), y aclara el centro para que entre la luz. Da fruto en ramitas cortas (lamburdas) de madera de 2 años o más: no las cortes. En verano, despunta los chupones.',
injerto:'Se injerta sobre un portainjerto que marca el tamaño del árbol: M9 (enano), M26, MM106 (semivigoroso) o franco (vigoroso). Injerto de púa a finales de invierno o de yema (escudete) en verano.',
polinizacion:'Casi todas las variedades necesitan OTRA variedad cerca que florezca a la vez. Las abejas hacen el resto: no fumigues con el árbol en flor.',
anosfruto:'2–4 años sobre portainjerto enano; 6–10 sobre franco.'}},
{id:'perera',ca:'Perera',es:'Peral',sci:'Pyrus communis',fam:'Rosáceas',col:'#f8f6ee',risk:1,tags:['huerto','frutal','coc'],parts:'Frutos (peras)',harv:[7,8,9,10],flor:[3,4],
hab:'Cultivado en huertos y fincas; las grandes plantaciones de Cataluña están en Lleida (Segrià, Pla d\'Urgell, Noguera). Hay perales silvestres en setos y bosques claros.',
keys:['Árbol de 5–12 m, más alto y estrecho que el manzano, de copa piramidal','Hojas ovaladas, BRILLANTES, con el borde finamente aserrado y el rabillo largo','Flores blancas puras de 5 pétalos, con las anteras ROJO-VIOLÁCEAS, en marzo–abril (antes que el manzano)','Fruto: pera, que se estrecha hacia el rabillo, con granitos duros en la carne'],
conf:'Se distingue del manzano por las anteras rojo-violáceas, las hojas brillantes con el rabillo largo y la forma de la pera. Los perales silvestres dan peras pequeñas, duras y ásperas, que solo se comen muy maduras o cocidas. Las semillas tienen amigdalina, como las de la manzana.',
rec:'Las peras de verano se cosechan cuando la piel pasa de verde a verde amarillento y se sueltan al levantarlas: maduran mejor fuera del árbol (si maduran en él, se ponen harinosas por dentro). Las de invierno se cosechan duras y maduran guardadas.',
prep:'Cruda, al vino, en compota y confitura, con queso y con carne: el ànec amb peres (pato con peras) es un plato tradicional del Empordà.',
uses:'Fruta con mucha agua y fibra, muy bien tolerada.',
cult:'Ver la pestaña Huerto.',
cul:'La pera de Lleida tiene Denominación de Origen Protegida. La pera llimonera y la blanquilla son variedades tradicionales de toda la península.',
prec:'Semillas con amigdalina: no las mastiques en cantidad. Algunas personas alérgicas al polen de abedul notan picor en la boca con la pera cruda.',
prob:[],ci:{},
tr:{porte:['arbol'],flor:['blanca'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{trasplante:[11,12,1,2],cosecha:[7,8,9,10],
sol:'Pleno sol.',suelo:'Profundo y fresco. Injertado sobre membrillero no tolera la cal (las hojas amarillean): en suelos calizos usa portainjerto de peral franco.',
riego:'Regular en verano, sobre todo los primeros años y mientras engorda el fruto.',
marco:'Sobre membrillero, 2–3 m entre árboles; sobre franco, 5–7 m.',
necesita:'Frío en invierno y otra variedad cerca que florezca a la vez. Florece pronto: las heladas de primavera pueden quemar la flor.',
pasos:['Planta a raíz desnuda en reposo (noviembre–febrero), con el injerto por encima de la tierra.','Tutor y riego abundante al plantar.','Poda de formación en vaso o en eje los primeros inviernos.','Aclara los frutos en junio si hay demasiados.','Cosecha las de verano algo verdes y déjalas madurar unos días en casa.'],
asociar:'plantas aromáticas, consuelda y abono verde al pie.',
noasociar:'sabinas y enebros (Juniperus) cerca: alojan la roya del peral (manchas naranjas en las hojas).',
rotacion:'No lo plantes donde acabas de arrancar otro peral o manzano (suelo «cansado»).',
plagas:['Psila del peral (melaza negra y pegajosa en hojas y frutos): favorece los enemigos naturales; jabón potásico o caolín.','Carpocapsa: como en el manzano.','Moteado (manchas negras) y roya (manchas naranjas si hay sabinas o enebros cerca).','Fuego bacteriano: ramas y flores que se secan como quemadas; es muy grave en el peral: poda bien por debajo, desinfecta la tijera y avisa al Servei de Sanitat Vegetal de la Generalitat (por la oficina comarcal de Agricultura). Casi toda Cataluña es zona protegida: compra los frutales con pasaporte fitosanitario y no traigas plantas ni púas de fuera.','Chinche marmorada (Halyomorpha halys), un chinche marrón que pica los frutos y los deja deformes, con zonas duras y corchosas: redes antiinsectos y recoger las chinches a mano.'],
cosechar:'Las de verano, algo verdes, cuando se sueltan al levantarlas; las de invierno, duras.',
conservar:'En frío; sácalas unos días antes para que maduren a temperatura ambiente.',
variedades:'Limonera (llimonera), Blanquilla, Conference, Williams, Ercolini, Roma, Passa Crassana y Decana del Comicio (de invierno).',
toxico:'Semillas con amigdalina (libera cianuro al masticarlas o molerlas): no te comas puñados de semillas masticadas. Ante una ingestión grande: 91 562 04 20. Perros y gatos: no dejes que muerdan huesos, pepitas ni ramas cortadas (cianuro y obstrucción intestinal); ante dudas, al veterinario.',
poda:'En invierno: forma en vaso o en eje. Da fruto en ramitas cortas (lamburdas) de madera de 2 años o más: no las cortes. Aclara el centro y quita en verano los chupones.',
injerto:'Sobre membrillero (árbol más pequeño que entra antes en producción; variedades como Williams necesitan un injerto intermedio compatible), sobre peral franco (vigoroso, tolera la cal) o sobre portainjertos de peral seleccionados.',
polinizacion:'La mayoría necesita otra variedad que florezca a la vez; algunas, como Conference, dan algo de fruto solas, pero más con compañía.',
anosfruto:'3–5 años sobre membrillero; 6–10 sobre franco.'}},
{id:'codonyer',ca:'Codonyer',es:'Membrillero',sci:'Cydonia oblonga',fam:'Rosáceas',col:'#f6dce8',risk:1,tags:['huerto','frutal','coc'],parts:'Frutos (membrillos)',harv:[10,11],flor:[4,5],
hab:'Cultivado en huertos, masías y márgenes de acequias en toda la península; a veces asilvestrado en setos y riberas. Aguanta el calor y necesita poco frío.',
keys:['Arbusto o árbol pequeño de 3–6 m, de ramas tortuosas','Hojas ovaladas de borde ENTERO, con el envés cubierto de pelusa blanquecina','Flores grandes (4–5 cm), SOLITARIAS, blancas o rosa pálido, de 5 pétalos, al final de ramitas nuevas; abril–mayo','Fruto: membrillo, grande y amarillo, con forma de pera o de manzana, cubierto de pelusa gris que se va al frotar; duro y muy perfumado'],
conf:'Se parece al membrillero japonés (Chaenomeles), arbusto de jardín con espinas y flores rojas o rosas muy tempranas, de frutos pequeños, duros y perfumados que se comen cocidos. Por las flores solitarias y las hojas de borde entero no se confunde con el manzano ni con el peral. Las semillas tienen amigdalina: no las mastiques ni las muelas.',
rec:'Cosecha en octubre–noviembre, antes de las heladas, cuando la piel pasa de verde a amarillo dorado y el fruto huele fuerte. Frota la pelusa con un trapo.',
prep:'No se come crudo: es duro y áspero. Carne de membrillo (codonyat), compota, membrillo al horno o con carnes; con pieles y corazones se hace gelatina, por su mucha pectina.',
uses:'Muy rico en pectina y taninos; la carne de membrillo se tomaba tradicionalmente para cortar la diarrea.',
cult:'Ver la pestaña Huerto.',
cul:'El codonyat se come con queso. En la antigua Grecia era símbolo del amor y del matrimonio. También se usa como portainjerto del peral.',
prec:'Crudo y en cantidad puede irritar el estómago por sus taninos. Las semillas tienen amigdalina: no las mastiques ni las muelas.',
prob:[],ci:{},
tr:{porte:['arbol','arbusto'],flor:['blanca','rosa'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada','humedo']},
huerto:{trasplante:[11,12,1,2],cosecha:[10,11],
sol:'Pleno sol; aguanta el calor.',suelo:'Fresco y profundo; en suelos muy calizos amarillea.',
riego:'Regular en verano, sobre todo los primeros años.',
marco:'4–5 m entre árboles; también como arbusto en un margen.',
necesita:'Poco frío en invierno (menos que el manzano). Un solo árbol da fruto.',
pasos:['Planta en reposo (noviembre–febrero), a raíz desnuda o en contenedor.','Forma un vaso bajo con 3–4 ramas.','Quita los rebrotes que salgan del pie.','Aclara los frutos si hay demasiados.','Cosecha en octubre–noviembre, antes de las heladas.'],
asociar:'plantas aromáticas y abono verde al pie.',
noasociar:'sabinas y enebros cerca (roya).',
rotacion:'No lo plantes donde acabas de arrancar otro frutal de su familia (manzano, peral).',
plagas:['Carpocapsa y mosca de la fruta.','Entomosporiosis (manchas rojizas y luego negras en las hojas, que caen en verano): recoge las hojas caídas y poda para airear.','Monilia (frutos que se pudren en el árbol): quita los frutos momificados.','Fuego bacteriano (ramas, flores y frutitos que se secan como quemados, con la punta del brote doblada en gancho): es una enfermedad regulada. Poda bien por debajo, desinfecta la tijera, quema o entierra los restos y avisa al Servei de Sanitat Vegetal de la Generalitat (por la oficina comarcal de Agricultura). Casi toda Cataluña es zona protegida: compra los frutales con pasaporte fitosanitario.'],
cosechar:'Piel amarilla dorada y olor fuerte, antes de las heladas.',
conservar:'En un sitio fresco y aireado, apartado de otras frutas (les pasa el olor); aguanta 1–2 meses. El codonyat dura meses.',
variedades:'Vranja, Champion, Portugal (fruto en forma de pera) y membrilleros locales de las masías.',
toxico:'Semillas con amigdalina (libera cianuro al masticarlas o molerlas): no las mastiques ni las muelas. Ante una ingestión grande: 91 562 04 20. Perros y gatos: no dejes que muerdan huesos, pepitas ni ramas cortadas (cianuro y obstrucción intestinal); ante dudas, al veterinario.',
poda:'Poca: en invierno quita ramas secas y cruzadas y los rebrotes del pie, y aclara el centro. Florece y da fruto al final de los brotes nuevos: no despuntes las ramitas en invierno.',
injerto:'Se multiplica por estaca, por acodo o injertado sobre membrillero (por ejemplo, el portainjerto BA29).',
polinizacion:'Autofértil: un solo árbol da fruto.',
anosfruto:'3–5 años.'}}
);
window.PACKS.push({n:55,fecha:'2026-12-18 04:35',titulo:'Frutales 1: manzano, peral y membrillero',ids:['pomera','perera','codonyer'],nota:'Primer pack de frutales: nueva sección «Árbol frutal» en la pestaña Huerto (poda, injerto, polinización y años hasta dar fruto) y filtro «Frutal» en la lista. Las semillas de los tres tienen amigdalina.'});

window.NEWPL.push(
{id:'cirerer',ca:'Cirerer',es:'Cerezo',sci:'Prunus avium',fam:'Rosáceas',col:'#ffffff',risk:1,tags:['huerto','frutal','coc'],parts:'Frutos (cerezas)',harv:[5,6,7],flor:[3,4],
hab:'Cultivado en huertos y fincas de clima fresco; en Cataluña son famosas las cerezas de Sant Climent de Llobregat y del Baix Llobregat. Silvestre (cirerer de bosc) en bosques húmedos de montaña y setos.',
keys:['Árbol de 6–20 m, con la corteza lisa, rojiza y brillante, con rayas horizontales, que se pela en tiras','Hojas grandes, ovaladas, aserradas, algo colgantes, con 2 bultitos rojizos (glándulas) en el rabillo','Flores blancas de rabillo largo, en ramilletes que salen antes o con las hojas; marzo–abril','Fruto: cereza, de rabillo largo, con un hueso redondo'],
conf:'Ojo con el LAUREL CEREZO (Prunus laurocerasus), arbusto de setos con hojas grandes, duras y brillantes que huelen a almendra amarga al estrujarlas, y cerezas negras en racimos alargados: semillas y hojas son tóxicas. El cerezo de Santa Lucía (Prunus mahaleb), de los montes calizos, da cerecitas negras y amargas que no se comen. El guindo (Prunus cerasus) da cerezas ácidas, comestibles. Los huesos de todas tienen amigdalina: no los partas ni los mastiques.',
rec:'Cosecha con el rabillo, cuando tengan su color y estén dulces, en las horas frescas; no maduran fuera del árbol.',
prep:'Crudas, en confitura, en almíbar, en clafoutis y coques; las guindas, en licor (ratafía) y aguardiente.',
uses:'Fruta con agua, fibra y antioxidantes; tradicionalmente, los rabillos secos en infusión como diuréticos.',
cult:'Ver la pestaña Huerto.',
cul:'Sant Climent de Llobregat celebra cada primavera su fiesta de la cereza. Los rabillos (cues de cirera) se guardaban secos para hacer infusiones.',
prec:'Los huesos, las hojas y las ramas marchitas tienen amigdalina: no partas ni mastiques huesos, y no des ramas cortadas al ganado. Algunas personas alérgicas al polen de abedul o al melocotón notan picor en la boca.',
prob:[],ci:{},
tr:{porte:['arbol'],flor:['blanca'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada','bosque']},
huerto:{trasplante:[11,12,1,2],cosecha:[5,6,7],
sol:'Pleno sol.',suelo:'Profundo y bien drenado: el encharcamiento lo asfixia y le hace soltar goma.',
riego:'Moderado; más durante el engorde de la cereza y después de cosechar. Sin mojar los frutos.',
marco:'Sobre franco, 6–8 m entre árboles; sobre portainjertos pequeños (Gisela, Maxma), 3–4 m.',
necesita:'Frío en invierno, sitio sin heladas tardías y, casi siempre, otra variedad compatible cerca.',
pasos:['Planta en reposo (noviembre–febrero) en un sitio que no se encharque, con el injerto por encima de la tierra.','Tutor y riego al plantar.','Forma en vaso los primeros años, podando en verano.','Protege la cosecha de los pájaros con malla.','Cosecha con el rabillo y riega después de la cosecha.'],
asociar:'abono verde o hierba segada entre filas; plantas con flor para las abejas.',
noasociar:'cultivos con mucho riego al pie (pudren el cuello).',
rotacion:'No lo plantes donde acabas de arrancar otro frutal de hueso (cerezo, ciruelo, melocotonero, albaricoquero).',
plagas:['Mosca de la cereza y Drosophila suzukii (gusanos en la cereza madura): trampas, malla fina y cosecha a tiempo.','Pájaros: redes.','Pulgón negro (hojas enrolladas en los brotes): favorece las mariquitas; jabón potásico.','Monilia (flores y cerezas podridas) y cerezas que se rajan con la lluvia: quita los frutos podridos y elige variedades resistentes al agrietado.'],
cosechar:'Con el rabillo, cuando estén dulces y de su color.',
conservar:'En la nevera, sin lavar, 3–5 días; se congelan deshuesadas.',
variedades:'Burlat (temprana), Lapins, Sweetheart, Summit, Van, picota (Ambrunés); el guindo (Prunus cerasus) da guindas ácidas para licores.',
toxico:'Huesos con amigdalina (libera cianuro al partirlos o masticarlos): no los partas ni los muelas. Hojas y ramas marchitas, tóxicas para el ganado. Ante una ingestión grande de semillas: 91 562 04 20. Perros y gatos: no dejes que muerdan huesos, pepitas ni ramas cortadas (cianuro y obstrucción intestinal); ante dudas, al veterinario.',
poda:'Mejor en verano, después de cosechar, o a final de invierno con tiempo seco: las heridas grandes de invierno sueltan goma y dejan entrar hongos. Da fruto en ramilletes (ramitos de mayo) de madera de 2 años o más: no los cortes.',
injerto:'Sobre franco (cerezo de semilla, vigoroso), sobre Prunus mahaleb (Santa Lucía, aguanta suelos calizos y secos) o sobre portainjertos pequeños como Gisela o Maxma. Injerto de yema en verano o de púa a final de invierno.',
polinizacion:'La mayoría necesita otra variedad compatible que florezca a la vez; hay variedades autofértiles (Lapins, Stella, Sweetheart).',
anosfruto:'4–7 años sobre franco; 3–4 sobre portainjertos pequeños.'}},
{id:'prunera',ca:'Prunera',es:'Ciruelo',sci:'Prunus domestica (y P. salicina)',fam:'Rosáceas',col:'#ffffff',risk:1,tags:['huerto','frutal','coc'],parts:'Frutos (ciruelas)',harv:[6,7,8,9],flor:[3,4],
hab:'Cultivado en huertos y masías de toda la península. Los ciruelos japoneses (Prunus salicina), de fruto grande y redondo, se plantan mucho en Lleida. A veces asilvestrado en setos y márgenes.',
keys:['Árbol de 4–8 m, de copa abierta','Hojas ovaladas, aserradas, algo arrugadas y a veces peludas por debajo','Flores blancas, solas o de 2 en 2, antes o con las hojas; marzo–abril','Fruto: ciruela, cubierta de un polvillo blanquecino (pruina), con un hueso aplastado'],
conf:'Se parece al endrino (Prunus spinosa), arbusto ESPINOSO de setos con ciruelitas azul-negras muy ásperas que solo se usan para licor (pacharán), y al mirobolano (Prunus cerasifera), muy plantado en calles, a menudo de hojas granates, con ciruelitas comestibles. Los huesos de todos tienen amigdalina: no los partas ni los mastiques.',
rec:'Cosecha cuando ceden un poco al apretarlas y se sueltan solas; para secar, déjalas madurar del todo en el árbol.',
prep:'Crudas, en confitura, compota, tartas, con carne (pollastre amb prunes) y secas (ciruelas pasas).',
uses:'Las ciruelas pasas y su remojo son un laxante suave tradicional.',
cult:'Ver la pestaña Huerto.',
cul:'Las ciruelas pasas acompañan los guisos de Navidad en Cataluña, como el pollastre amb prunes i pinyons. La Reina Claudia debe su nombre a la reina Claudia de Francia, esposa de Francisco I.',
prec:'Los huesos tienen amigdalina: no los partas ni los mastiques. Las ciruelas pasas en cantidad dan gases y diarrea.',
prob:[],ci:{},
tr:{porte:['arbol'],flor:['blanca'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{trasplante:[11,12,1,2],cosecha:[6,7,8,9],
sol:'Pleno sol.',suelo:'Casi cualquiera, también arcilloso; mejor sin encharcamiento.',
riego:'Regular en verano, sobre todo mientras engordan las ciruelas.',
marco:'4–6 m entre árboles.',
necesita:'Frío moderado en invierno. Muchas ciruelas europeas son autofértiles; la Reina Claudia verde y casi todas las japonesas necesitan otra variedad cerca.',
pasos:['Planta en reposo (noviembre–febrero), con el injerto por encima de la tierra.','Tutor y riego al plantar.','Forma en vaso los primeros años.','Aclara los frutos si hay demasiados: así no se rompen las ramas y las ciruelas engordan más.','Cosecha escalonada, a medida que maduran.'],
asociar:'abono verde y plantas con flor al pie.',
noasociar:'nada en especial.',
rotacion:'No lo plantes donde acabas de arrancar otro frutal de hueso.',
plagas:['Pulgón (hojas enrolladas en primavera): mariquitas, jabón potásico.','Gusano de la ciruela (Cydia funebrana): trampas de feromona y recoger los frutos caídos.','Monilia (frutos podridos que se quedan secos en el árbol): quítalos en invierno.','Sharka, un virus: manchas en anillo en hojas y frutos; no tiene cura: avisa al Servei de Sanitat Vegetal de la Generalitat.'],
cosechar:'Cuando ceden al apretarlas y se sueltan solas.',
conservar:'En la nevera, unos días; secas (en horno suave o deshidratador), meses.',
variedades:'Reina Claudia (verde y de Oullins), d\'Agen y Stanley (para secar), President; japonesas: Golden Japan, Santa Rosa, Black Amber.',
toxico:'Huesos con amigdalina (libera cianuro al partirlos o masticarlos): no los partas ni los muelas. Ante una ingestión grande de semillas: 91 562 04 20. Perros y gatos: no dejes que muerdan huesos, pepitas ni ramas cortadas (cianuro y obstrucción intestinal); ante dudas, al veterinario.',
poda:'A final de invierno o en verano, ligera. Da fruto en ramitos de mayo y en ramas de un año: aclara sin cortar todas las ramas jóvenes. Quita los chupones y lo seco.',
injerto:'Sobre mirobolano (Prunus cerasifera), pollizo (Prunus insititia), franco o Marianna. Injerto de yema en verano.',
polinizacion:'Muchas europeas son autofértiles (Stanley, d\'Agen, Reina Claudia de Oullins); la Reina Claudia verde y casi todas las japonesas necesitan otra variedad compatible que florezca a la vez.',
anosfruto:'3–5 años.'}},
{id:'albercoquer',ca:'Albercoquer',es:'Albaricoquero',sci:'Prunus armeniaca',fam:'Rosáceas',col:'#fbe4ea',risk:2,tags:['huerto','frutal','coc'],parts:'Frutos (albaricoques)',harv:[5,6,7],flor:[2,3,4],
hab:'Cultivado en zonas templadas y secas sin heladas tardías: en Cataluña, en la Ribera d\'Ebre, la Terra Alta, el Segrià y el litoral; en la península, sobre todo en Murcia, Valencia y Aragón.',
keys:['Árbol de 4–8 m, de copa redondeada y corteza rojiza oscura','Hojas casi REDONDAS con una punta corta, brillantes, con el rabillo rojizo','Flores blancas o rosadas, casi sin rabillo, muy tempranas (febrero–marzo), antes que las hojas','Fruto: albaricoque, naranja y aterciopelado, con un surco a un lado y un hueso liso que guarda una almendra AMARGA'],
conf:'En flor se parece al almendro y al ciruelo: el almendro florece antes y tiene las hojas largas y estrechas; el ciruelo, las hojas ovaladas y arrugadas; el albaricoquero, casi redondas con punta. PELIGRO: la almendra de dentro del hueso es AMARGA y tiene mucha amigdalina (cianuro). No se come cruda, aunque se venda como «vitamina B17» o remedio natural: no lo es y ha intoxicado a personas.',
rec:'Cosecha cuando el albaricoque tenga color naranja en toda la piel y ceda un poco al apretarlo.',
prep:'Crudos, en confitura, almíbar, tartas y coques; secos (orejones).',
uses:'Fruta rica en betacaroteno; los orejones son un tentempié con fibra.',
cult:'Ver la pestaña Huerto.',
cul:'El nombre científico armeniaca viene de Armenia, de donde los romanos creían que procedía; en realidad viene de Asia central y China. Algunos licores tipo amaretto se aromatizan con almendra de albaricoque, pero tratada en la industria para quitarle el cianuro: en casa no se puede hacer igual.',
prec:'NO comas las almendras del hueso crudas: tienen amigdalina, que libera cianuro. Según la Autoridad Europea de Seguridad Alimentaria (EFSA), en un adulto, más de 3 almendras pequeñas (o media grande) de una vez ya supera la dosis segura; en un niño pequeño, media almendra pequeña. No tomes productos de «vitamina B17».',
prob:[],ci:{},
tr:{porte:['arbol'],flor:['blanca','rosa'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{trasplante:[11,12,1,2],cosecha:[5,6,7],
sol:'Pleno sol y calor.',suelo:'Bien drenado, incluso calizo y pedregoso; no soporta el encharcamiento.',
riego:'Moderado; aguanta la sequía, pero da mejor fruta con riego en primavera.',
marco:'5–6 m entre árboles.',
necesita:'Poco frío en invierno, pero un sitio SIN heladas tardías: florece muy pronto y la helada quema la flor. La mayoría de variedades son autofértiles.',
pasos:['Planta en reposo, en el rincón más soleado y protegido de las heladas.','Tutor y riego al plantar.','Forma en vaso, podando en verano.','Aclara los frutos si hay demasiados.','Cosecha cuando estén naranjas y cedan un poco.'],
asociar:'abono verde, plantas aromáticas y con flor al pie.',
noasociar:'cultivos con mucho riego al pie.',
rotacion:'No lo plantes donde acabas de arrancar otro frutal de hueso.',
plagas:['Monilia: flores y frutos podridos; quita los frutos momificados.','Cribado (agujeritos en las hojas) y oídio.','Mosca de la fruta: trampas y cosecha a tiempo.','Sharka (virus, manchas en anillo): no tiene cura; avisa al Servei de Sanitat Vegetal de la Generalitat. Gomosis y muerte de ramas por encharcamiento o heridas grandes.'],
cosechar:'Naranja en toda la piel y algo blando.',
conservar:'En la nevera, pocos días; secos (orejones) o en confitura, meses.',
variedades:'Búlida, Canino, Moniquí, Galta Roja, Mitger, Paviot y Rojo del Rosellón.',
toxico:'ALMENDRA del hueso AMARGA, con mucha amigdalina (cianuro): no se come cruda. Síntomas de intoxicación: dolor de cabeza, mareo, vómitos, confusión, dificultad para respirar; pueden tardar unas horas en aparecer. Llama al 112 si hay síntomas. Si un NIÑO ha comido aunque sea UNA almendra de albaricoque, o un adulto más de 3 pequeñas, llama enseguida al 91 562 04 20, aunque esté bien. Perros y gatos: no dejes que muerdan huesos ni ramas cortadas (cianuro y obstrucción); ante dudas, al veterinario.',
poda:'En verano, después de cosechar: así suelta menos goma. Da fruto en ramitos de mayo y en ramas de un año: no la podes en exceso.',
injerto:'Sobre franco de albaricoquero, mirobolano o pollizo (ciruelos) según el suelo. Injerto de yema en verano.',
polinizacion:'Casi todas las variedades son autofértiles: un árbol solo da fruto si las abejas trabajan.',
anosfruto:'3–4 años.'}}
);
window.PACKS.push({n:56,fecha:'2026-12-18 04:45',titulo:'Frutales 2: cerezo, ciruelo y albaricoquero',ids:['cirerer','prunera','albercoquer'],nota:'Frutales de hueso: ojo con el laurel cerezo, que se confunde con el cerezo, y con las almendras amargas del hueso de albaricoque, que no se comen.'});

window.NEWPL.push(
{id:'presseguer',ca:'Presseguer',es:'Melocotonero',sci:'Prunus persica',fam:'Rosáceas',col:'#f0a0b8',risk:1,tags:['huerto','frutal','coc'],parts:'Frutos (melocotones, nectarinas, paraguayos)',harv:[6,7,8,9],flor:[2,3,4],
hab:'Cultivado en zonas templadas de regadío; en Cataluña, sobre todo en Lleida (Segrià), y en la península, en Aragón y Murcia. Necesita calor en verano y algo de frío en invierno.',
keys:['Árbol pequeño de 3–6 m, de copa abierta','Hojas LARGAS y estrechas (como lanzas, 8–15 cm), finamente aserradas, algo plegadas por el nervio','Flores ROSAS, casi sin rabillo, antes que las hojas; febrero–abril','Fruto: melocotón (aterciopelado), nectarina (piel lisa) o paraguayo (aplastado), con un hueso arrugado y con agujeritos'],
conf:'Las hojas largas y estrechas recuerdan a las de la ADELFA, que es mortal: las del melocotonero son finas, aserradas, alternas (de una en una) y caen en invierno; las de la adelfa son duras como cuero, sin dientes, de 3 en 3 y siempre verdes. El almendro se le parece mucho: florece antes, con flores blancas o rosa pálido, y su fruto es seco. Las semillas del hueso tienen amigdalina: no las partas ni las mastiques.',
rec:'Cosecha cuando el color de fondo pasa de verde a amarillo o crema y el fruto cede un poco al apretarlo cerca del rabillo.',
prep:'Crudos, en almíbar, en confitura, en macedonia, asados, con vino (préssec amb vi) y en coques.',
uses:'Fruta con mucha agua, fibra y vitamina C.',
cult:'Ver la pestaña Huerto.',
cul:'Viene de China, aunque los romanos lo creían persa: de ahí persica. El melocotón de Calanda (Aragón) tiene Denominación de Origen Protegida y se embolsa uno a uno en el árbol.',
prec:'Las semillas del hueso tienen amigdalina: no las partas ni las mastiques. Alergia frecuente al melocotón (sobre todo a la piel, por la proteína LTP): en personas alérgicas puede dar picor de boca, urticaria e incluso reacciones graves. Las reacciones graves son más probables si después de comerlo se hace ejercicio o se toman antiinflamatorios (como ibuprofeno) o alcohol. Pelarlo reduce el riesgo, pero no lo quita. La pelusa irrita algunas pieles.',
prob:[],ci:{},
tr:{porte:['arbol'],flor:['rosa'],umb:['no'],hoja:['lineal','entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{trasplante:[11,12,1,2],cosecha:[6,7,8,9],
sol:'Pleno sol y calor.',suelo:'Suelto y bien drenado; en suelos calizos, injertado sobre GF-677.',
riego:'Regular en verano, sobre todo el último mes antes de la cosecha, cuando el fruto engorda.',
marco:'4–5 m entre árboles.',
necesita:'Algo de frío en invierno (según la variedad), calor en verano y un sitio sin heladas tardías. Casi todas las variedades son autofértiles.',
pasos:['Planta en reposo (noviembre–febrero), con el injerto por encima de la tierra.','Tutor y riego al plantar.','Forma en vaso abierto desde el primer invierno.','Aclara los frutos en primavera: uno cada 15–20 cm, o serán pequeños.','Cosecha escalonada, cuando cambien de color de fondo.'],
asociar:'ajos al pie; abono verde y plantas con flor entre filas.',
noasociar:'cultivos con mucho riego al pie.',
rotacion:'No lo plantes donde acabas de arrancar otro frutal de hueso.',
plagas:['Lepra o abolladura (hojas arrugadas, rojizas y abultadas en primavera): tratamiento con cobre al caer la hoja y al hinchar las yemas; quita las hojas afectadas.','Pulgón verde (hojas enrolladas): mariquitas, jabón potásico.','Monilia (frutos podridos) y oídio: quita los frutos podridos y momificados.','Gusanos en brotes y frutos (anarsia y grafolita) y mosca de la fruta: trampas y cosecha a tiempo.','Sharka, un virus que transmiten los pulgones: manchas y anillos claros en hojas y frutos, frutos deformes. No tiene cura: compra plantas con pasaporte fitosanitario y avisa al Servei de Sanitat Vegetal si la ves.','Chinche marmorada (Halyomorpha halys), un chinche marrón que pica los frutos y los deja deformes, con zonas duras y corchosas: redes antiinsectos y recoger las chinches a mano.'],
cosechar:'Color de fondo amarillo o crema y algo blando junto al rabillo.',
conservar:'A temperatura ambiente acaban de madurar; maduros, unos días en la nevera. En almíbar o confitura, meses.',
variedades:'Melocotón amarillo (Baby Gold, tipo Calanda tardío), Royal Glory, Spring Lady; nectarinas (Big Top); paraguayos (UFO y otros).',
toxico:'Semillas del hueso con amigdalina (libera cianuro al partirlas o masticarlas): no las partas ni las muelas. Ante una ingestión grande de semillas: 91 562 04 20. Perros y gatos: no dejes que muerdan huesos, pepitas ni ramas cortadas (cianuro y obstrucción intestinal); ante dudas, al veterinario.',
poda:'Cada año y bastante fuerte (a final de invierno o después de cosechar): da fruto en las ramas del año anterior, así que hay que renovarlas. Deja el centro abierto (vaso) para que entre el sol.',
injerto:'Sobre GF-677 (híbrido de almendro y melocotonero, aguanta la cal), sobre franco de melocotonero o sobre ciruelos tipo pollizo en suelos pesados. Injerto de yema en verano.',
polinizacion:'Casi todas las variedades son autofértiles: un árbol solo da fruto.',
anosfruto:'2–4 años.'}},
{id:'nesprer',ca:'Nesprer',es:'Níspero japonés',sci:'Eriobotrya japonica',fam:'Rosáceas',col:'#f6f0dc',risk:1,tags:['huerto','frutal','coc'],parts:'Frutos (nísperos)',harv:[4,5,6],flor:[10,11,12,1],
hab:'Árbol del litoral mediterráneo sin heladas fuertes, muy plantado en patios, huertos y jardines; en la península, famoso en Callosa d\'en Sarrià (Alicante).',
keys:['Árbol siempre verde de 4–8 m, de copa redondeada','Hojas MUY grandes (15–30 cm), duras, con los nervios marcados, verde oscuro por encima y con pelusa ROJIZA por debajo, de borde dentado','Flores blanco-cremosas, perfumadas, en racimos peludos en OTOÑO e INVIERNO','Fruto: níspero, naranja, en racimos en primavera, con 1–5 semillas grandes, marrones y brillantes'],
conf:'No lo confundas con el níspero europeo (Mespilus germanica, nespler), árbol de hoja caduca, de flores blancas solitarias en primavera, que da frutos marrones abiertos por arriba como una corona y que se comen pasados, en otoño. Las semillas grandes del níspero japonés tienen amigdalina: no las mastiques ni hagas licor casero con ellas.',
rec:'Cosecha los racimos cuando los nísperos estén naranjas, blandos y dulces, cortándolos con tijera; no maduran fuera del árbol y se golpean fácilmente.',
prep:'Crudos, pelados; en confitura, almíbar o tarta.',
uses:'Fruta con agua, fibra y vitamina A.',
cult:'Ver la pestaña Huerto.',
cul:'Llegó de China y Japón en el siglo XIX y se hizo muy popular en las casas de la costa. Los nísperos de Callosa d\'en Sarrià tienen Denominación de Origen Protegida.',
prec:'Las semillas tienen amigdalina: no las mastiques, no las muelas y no hagas licor con ellas.',
prob:[],ci:{},
tr:{porte:['arbol'],flor:['blanca'],umb:['no'],hoja:['entera'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{trasplante:[3,4,10],cosecha:[4,5,6],
sol:'Sol o media sombra; protegido del viento.',suelo:'Casi cualquiera, bien drenado.',
riego:'Regular en verano y otoño (cuando florece) y mientras engordan los frutos.',
marco:'5–6 m entre árboles.',
necesita:'Inviernos suaves: la flor y el fruto pequeño se hielan por debajo de unos –3 °C. Es autofértil.',
pasos:['Planta en primavera u otoño, en un rincón soleado y abrigado.','Riega bien el primer año.','Poda ligera después de cosechar.','Aclara los racimos de flores o de frutitos: deja unos pocos frutos por racimo para que engorden.','Cosecha racimo a racimo cuando estén naranjas y blandos.'],
asociar:'nada en especial; plantas aromáticas al pie.',
noasociar:'nada en especial.',
rotacion:'No necesita rotación: es un árbol de muchos años.',
plagas:['Mosca de la fruta: trampas y cosecha a tiempo.','Moteado (manchas negras en hojas y frutos): poda que airee.','Pájaros: redes.','Golpes de sol y manchas en el fruto: no podes demasiado las hojas que los protegen.','Fuego bacteriano (ramas y racimos de flores que se secan como quemados): es una enfermedad regulada. Poda bien por debajo, desinfecta la tijera y avisa al Servei de Sanitat Vegetal de la Generalitat (por la oficina comarcal de Agricultura).'],
cosechar:'Naranja, blando y dulce.',
conservar:'Se estropea pronto: 2–3 días en la nevera. En confitura o almíbar, meses.',
variedades:'Algerie (Argelino), Golden Nugget, Tanaka, Magdal.',
toxico:'Semillas con amigdalina (libera cianuro al masticarlas o molerlas): no las mastiques ni hagas licor casero con ellas. Ante una ingestión grande: 91 562 04 20. Perros y gatos: no dejes que muerdan huesos, pepitas ni ramas cortadas (cianuro y obstrucción intestinal); ante dudas, al veterinario.',
poda:'Después de cosechar (verano): aclara el centro y quita ramas mal colocadas. Florece al final de los brotes de ese año: no los despuntes en otoño.',
injerto:'De semilla tarda mucho y sale variable: mejor injertado sobre franco de níspero o sobre membrillero (árbol más pequeño).',
polinizacion:'Autofértil: un solo árbol da fruto.',
anosfruto:'3–4 años injertado; 6–8 de semilla.'}},
{id:'ametller',ca:'Ametller',es:'Almendro',sci:'Prunus dulcis',fam:'Rosáceas',col:'#fbeef2',risk:2,tags:['huerto','frutal','coc'],parts:'Semillas (almendras)',harv:[8,9],flor:[1,2,3],
hab:'Árbol de secano del Mediterráneo, en campos, bancales y márgenes de toda Cataluña: Garrigues, Priorat, Terra Alta, Camp de Tarragona. Los almendros «bordes», nacidos de semilla, crecen asilvestrados en márgenes y suelen dar almendras AMARGAS. Ojo también con los almendros injertados viejos o abandonados: si las ramas han rebrotado del pie, por debajo del injerto, pueden dar almendras amargas.',
keys:['Árbol de 4–8 m, de corteza oscura y agrietada','Hojas LARGAS y estrechas (como lanzas), finamente aserradas','Flores blancas o rosa pálido, casi sin rabillo, de las PRIMERAS del año (enero–marzo), antes que las hojas','Fruto: una cáscara verde y aterciopelada que se seca y se abre en verano; dentro, el hueso con agujeritos y la almendra'],
conf:'Se parece al melocotonero, que florece algo más tarde, de rosa más intenso, y da fruta carnosa. PELIGRO: hay almendros que dan almendras AMARGAS, idénticas por fuera: tienen mucha amigdalina (cianuro) y unas pocas pueden intoxicar a un niño. Si una almendra amarga, escúpela y no comas más de ese árbol.',
rec:'Cosecha en agosto–septiembre, cuando la cáscara verde se abre: varea las ramas sobre una lona, quita la cáscara verde y seca las almendras al sol unos días.',
prep:'Crudas, tostadas o fritas; en turrón, panellets, carquinyolis, picada de la cocina catalana, leche de almendras y salsa romesco.',
uses:'Fruto seco con grasas saludables, proteína, fibra, vitamina E y calcio.',
cult:'Ver la pestaña Huerto.',
cul:'La floración del almendro anuncia el final del invierno en el campo catalán. Reus fue durante siglos un gran mercado de almendras y avellanas. La almendra amarga se usaba antes en repostería en cantidades mínimas; hoy se usa aroma de almendra amarga comercial, sin cianuro. No pongas almendras amargas en tus recetas.',
prec:'Las almendras AMARGAS son tóxicas: si una amarga, escúpela y no comas más de ese árbol. No des almendras ENTERAS a menores de 6 años: se pueden atragantar; dáselas molidas o en crema. Alergia a los frutos secos: puede ser grave.',
prob:[],ci:{},
tr:{porte:['arbol'],flor:['blanca','rosa'],umb:['no'],hoja:['lineal','entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada','seco']},
huerto:{trasplante:[11,12,1,2],cosecha:[8,9],
sol:'Pleno sol.',suelo:'Seco, pedregoso, calizo: aguanta suelos pobres, pero no el encharcamiento.',
riego:'De secano; con algún riego en primavera da más almendras.',
marco:'6–7 m entre árboles en secano; 5 m con riego.',
necesita:'Poco frío en invierno, pero florece tan pronto que las heladas de febrero–marzo pueden quemar la flor: elige variedades de floración tardía en zonas frías. Muchas variedades tradicionales necesitan otra variedad cerca.',
pasos:['Planta en reposo (noviembre–febrero), con el injerto por encima de la tierra.','Forma en vaso los primeros inviernos.','Riega el primer verano para que arraigue.','Cosecha cuando se abra la cáscara verde, vareando sobre una lona.','Pela, seca al sol y guarda.'],
asociar:'cereales o leguminosas de secano entre filas; plantas con flor para las abejas.',
noasociar:'cultivos con mucho riego al pie.',
rotacion:'No lo plantes donde acabas de arrancar otro frutal de hueso.',
plagas:['Avispilla del almendro (almendras secas que se quedan pegadas al árbol en invierno): quítalas y quémalas o entiérralas.','Mancha ocre (manchas amarillas y rojizas en las hojas): recoge las hojas caídas.','Monilia (flores y brotes secos) y pulgón.','Heladas en flor: variedades de floración tardía.','Xylella fastidiosa (bacteria de cuarentena, todavía no detectada en Cataluña): hojas que se secan desde el borde en verano y ramas que mueren sin causa clara. Avisa al Servei de Sanitat Vegetal de la Generalitat (por la oficina comarcal de Agricultura). No traigas plantas, estacas ni púas de injerto de Baleares ni de Alicante.'],
cosechar:'Cáscara verde abierta, en agosto–septiembre.',
conservar:'Secas y con cáscara, en un sitio seco y fresco, hasta un año. Peladas, en tarro cerrado o en la nevera.',
variedades:'Marcona, Llargueta (Desmayo Largueta), Vivot; modernas autofértiles y de flor tardía: Guara, Lauranne, Vairo, Marinada, Constantí.',
toxico:'Almendras AMARGAS: mucha amigdalina (cianuro); unas pocas pueden intoxicar a un niño. Síntomas: dolor de cabeza, mareo, vómitos, confusión, dificultad para respirar. Llama al 112 si hay síntomas; si ha comido varias, al 91 562 04 20. Alergia a los frutos secos. Niños menores de 6 años: nunca almendras enteras (atragantamiento). Perros y gatos: no dejes que muerdan huesos, pepitas ni ramas cortadas (cianuro y obstrucción intestinal); ante dudas, al veterinario.',
poda:'Ligera, en invierno o después de cosechar: quita ramas secas, cruzadas y chupones, y aclara el centro. Da fruto en ramitos de mayo y en ramas de un año.',
injerto:'Sobre franco de almendro (para secano), sobre GF-677 (híbrido de almendro y melocotonero, para riego) o sobre ciruelo pollizo en suelos pesados. Injerto de yema en verano.',
polinizacion:'Muchas variedades tradicionales (Marcona, Llargueta) necesitan otra variedad que florezca a la vez; las modernas (Guara, Lauranne, Vairo) son autofértiles.',
anosfruto:'3–4 años.'}}
);
window.PACKS.push({n:57,fecha:'2026-12-18 04:55',titulo:'Frutales 3: melocotonero, níspero y almendro',ids:['presseguer','nesprer','ametller'],nota:'El melocotonero (que no se confunda con la adelfa), el níspero japonés de los patios de la costa y el almendro, con su aviso de las almendras amargas.'});

window.NEWPL.push(
{id:'figuera',ca:'Figuera',es:'Higuera',sci:'Ficus carica',fam:'Moráceas',col:'#7a3a5a',risk:2,tags:['huerto','frutal','coc'],parts:'Frutos (higos y brevas)',harv:[6,7,8,9,10],flor:[5,6],
hab:'Cultivada en huertos, masías y patios de toda la península, y asilvestrada en muros, ribazos, acequias y pedregales, donde sus raíces se meten por cualquier grieta. Le gusta el calor y aguanta la sequía.',
keys:['Árbol de 3–8 m, de corteza lisa y gris, con ramas gruesas','Hojas GRANDES y ÁSPERAS, con 3–5 lóbulos redondeados, el rabillo en el borde','Al romper una hoja, un rabillo o un higo verde sale LÁTEX BLANCO','No se ven flores: están escondidas DENTRO del higo, que es una «bolsa» abierta por un agujerito'],
conf:'Las hojas recuerdan a las del ricino, que es mortal: el ricino tiene el rabillo pegado por dentro de la hoja, hojas lisas con 5–11 lóbulos dentados, no tiene látex y da cápsulas con pinchos. Las higueras de interior (Ficus benjamina, Ficus elastica) también tienen látex que irrita y da alergia. PELIGRO: el látex de la higuera QUEMA la piel con el sol (fitofotodermatitis): ampollas y manchas que duran meses.',
rec:'Cosecha los higos cuando se ablandan, se cuelgan del rabillo y a veces se agrietan; con guantes o manga larga si tocas mucho látex, y lávate las manos antes de salir al sol.',
prep:'Frescos; secos (figues seques), en confitura, con queso y jamón, en coca de higos y en el pa de figa.',
uses:'Fruta dulce con mucha fibra; los higos secos son un laxante suave tradicional.',
cult:'Ver la pestaña Huerto.',
cul:'Higueras viejas junto a cada masía y cada pozo: daban sombra y fruta para secar en los cañizos. Mallorca conserva una de las mayores colecciones de variedades de higuera del mundo.',
prec:'El LÁTEX (de hojas, ramas e higos verdes) con el sol produce quemaduras y ampollas: guantes y manga larga para podar o recoger, lava la piel y no te expongas al sol. NUNCA uses hojas de higuera ni su látex para broncearte o quitar verrugas. Puede dar alergia (sobre todo a quien es alérgico al látex o al Ficus benjamina).',
prob:[],ci:{},
tr:{porte:['arbol','arbusto'],flor:['ninguna'],umb:['no'],hoja:['lobulada'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada','ruderal','seco']},
huerto:{trasplante:[11,12,1,2,3],cosecha:[6,7,8,9,10],
sol:'Pleno sol y calor.',suelo:'Cualquiera, incluso pobre, pedregoso o calizo, si drena.',
riego:'Poco: aguanta la sequía. Los primeros años y en veranos muy secos, algún riego profundo; demasiada agua cuando maduran los rompe.',
marco:'5–8 m entre árboles, y lejos de cañerías, pozos, fosas y cimientos (raíces muy invasoras).',
necesita:'Sol, calor y espacio. Las higueras comunes no necesitan polinización.',
pasos:['Planta en reposo (noviembre–marzo) un esqueje enraizado o un árbol en maceta, lejos de cañerías y muros.','Riega el primer verano.','Forma un árbol bajo con 3–4 ramas para cosechar sin escalera.','Cosecha las brevas a principio de verano y los higos a finales.','Poda con guantes y manga larga, y lávate antes de salir al sol.'],
asociar:'plantas de secano al pie (tomillo, romero).',
noasociar:'cerca de cañerías, pozos, fosas sépticas y cimientos.',
rotacion:'No necesita: es un árbol de muchos años.',
plagas:['Mosca del higo y mosca de la fruta: cosecha a tiempo y recoge los caídos.','Pájaros y avispas en los higos maduros: redes o bolsas.','Cochinillas en las ramas: frótalas o usa aceite de parafina en invierno.','Higos que se agrietan y pudren con lluvias o riegos fuertes.'],
cosechar:'Blando, colgando del rabillo y a veces agrietado.',
conservar:'Frescos, 1–2 días; secos al sol o en horno suave, meses; también en confitura o congelados.',
variedades:'Coll de Dama (blanca, negra y gris), Napolitana, Bordissot (Mallorca), Brown Turkey; las brevales, como la Albacor, dan dos cosechas (brevas e higos).',
toxico:'LÁTEX FOTOTÓXICO (psoralenos): con el sol, quemaduras y ampollas que dejan manchas meses. Lava enseguida con agua y jabón y tapa la zona del sol varios días; si hay ampollas grandes o en la cara, al médico. En los ojos, lava 15 minutos y ve a urgencias. Perros y gatos: las hojas y el látex les irritan la boca, el estómago y la piel.',
poda:'Ligera, en invierno: quita ramas secas, cruzadas y chupones; acorta para que no suba demasiado. Las brevas salen en la madera del año anterior: si podas mucho, no habrá brevas. Siempre con guantes y manga larga.',
injerto:'Casi nunca se injerta: se multiplica por estaca (un trozo de rama de 30 cm enterrado en invierno) o por acodo.',
polinizacion:'Las higueras comunes dan higos sin polinizar. Las del tipo Esmirna necesitan la avispilla que vive en la higuera silvestre (cabrahígo); si no la hay cerca, los higos se caen pequeños.',
anosfruto:'2–3 años desde estaca.'}},
{id:'magraner',ca:'Magraner',es:'Granado',sci:'Punica granatum',fam:'Litráceas',col:'#e0402a',risk:1,tags:['huerto','frutal','coc'],parts:'Frutos (granadas)',harv:[9,10,11],flor:[5,6,7],
hab:'Cultivado en huertos, patios y márgenes de toda la península mediterránea; a veces asilvestrado en setos y ribazos. Aguanta el calor, la sequía y la sal.',
keys:['Arbusto o arbolito de 2–5 m, de ramas finas, a menudo con ESPINAS','Hojas pequeñas (3–7 cm), alargadas, lisas y brillantes, opuestas o en grupitos; rojizas al brotar y amarillas en otoño','Flores ROJO-ANARANJADAS con el cáliz carnoso y duro, de 5–8 puntas, y pétalos arrugados; mayo a julio','Fruto: granada, con una corona en la punta y llena de granos rojos y jugosos'],
conf:'No se confunde con nada peligroso. Los granados de jardín de flor doble o enanos casi no dan fruto, o lo dan pequeño. Ojo: la CORTEZA y la RAÍZ tienen alcaloides tóxicos; antiguamente se usaban contra las lombrices, pero no se deben tomar en casa.',
rec:'Cosecha cuando la piel tiene su color, suena a hueco al golpearla y la corona se seca, antes de que se raje con la lluvia; córtala con tijera.',
prep:'Granos crudos en ensaladas y postres; zumo; granadina; con pollo o pato.',
uses:'Fruta rica en antioxidantes y fibra.',
cult:'Ver la pestaña Huerto.',
cul:'La granada mollar de Elche tiene Denominación de Origen Protegida. La granada aparece en el escudo de la ciudad de Granada y en el de España, aunque el nombre de la ciudad viene probablemente del árabe Garnata y no de la fruta.',
prec:'Come solo el fruto. La corteza, la raíz y la cáscara en infusión concentrada tienen alcaloides tóxicos: no hagas remedios caseros con ellas. Sus espinas pinchan: guantes para podarlo.',
prob:[],ci:{},
tr:{porte:['arbusto','arbol'],flor:['roja','naranja'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['espinas'],hab:['cultivada']},
huerto:{trasplante:[11,12,1,2,3],cosecha:[9,10,11],
sol:'Pleno sol y calor.',suelo:'Cualquiera, incluso calizo, salino o pobre, si drena.',
riego:'Aguanta la sequía, pero con riego regular en verano da más fruta. Riega siempre igual: los cambios bruscos rajan las granadas.',
marco:'4–5 m entre plantas; también como seto.',
necesita:'Calor en verano para que madure; aguanta frío moderado en reposo.',
pasos:['Planta en reposo, a pleno sol, un esqueje enraizado o un plantón.','Elige si lo quieres de 3–5 troncos (arbusto) o de un tronco (arbolito).','Quita cada año los rebrotes que salen del pie.','Riega regularmente en verano.','Cosecha antes de las lluvias fuertes de otoño.'],
asociar:'plantas aromáticas de secano al pie.',
noasociar:'nada en especial.',
rotacion:'No necesita: es un arbusto de muchos años.',
plagas:['Pulgón en los brotes: mariquitas, jabón potásico.','Cochinilla algodonosa (cotonet): jabón potásico y enemigos naturales.','Mosca de la fruta y gusanos en la granada: recoge las caídas.','Granadas que se rajan por riego irregular o lluvias.'],
cosechar:'Color intenso, sonido a hueco y corona seca.',
conservar:'Enteras, en un sitio fresco, 1–2 meses; los granos se congelan bien.',
variedades:'Mollar de Elche, Valenciana, Wonderful; de jardín: de flor doble y enanos.',
toxico:'Corteza, raíz y cáscara (en infusión concentrada) con alcaloides tóxicos: no hagas remedios caseros con ellas. Ante una ingestión: 91 562 04 20.',
poda:'En invierno: aclara el centro, quita los rebrotes del pie, las ramas secas y las que se cruzan. Da fruto en las puntas de las ramas del año: no las acortes todas.',
injerto:'Casi nunca se injerta: se multiplica por estaca (trozo de rama de un año, en invierno) o por los rebrotes del pie.',
polinizacion:'Autofértil: un solo granado da fruto.',
anosfruto:'3–4 años desde estaca.'}},
{id:'caquier',ca:'Caquier',es:'Caqui',sci:'Diospyros kaki',fam:'Ebenáceas',col:'#f2ecc8',risk:1,tags:['huerto','frutal','coc'],parts:'Frutos (caquis)',harv:[10,11,12],flor:[5,6],
hab:'Cultivado en huertos y patios de clima templado; en la península, sobre todo en la Ribera del Xúquer (Valencia). Muy decorativo en otoño, cuando se le caen las hojas y quedan los frutos naranjas colgando.',
keys:['Árbol de 4–10 m, de corteza oscura cuarteada en cuadraditos','Hojas grandes (10–20 cm), ovaladas, de borde ENTERO, brillantes; en otoño se vuelven rojas y naranjas','Flores pequeñas de color crema, en forma de campanita abierta en 4 puntas, sobre un cáliz verde grande; mayo–junio','Fruto: caqui, naranja, con un cáliz de 4 hojitas pegado arriba; queda en el árbol sin hojas en otoño'],
conf:'Se parece a su pariente Diospyros lotus, usado como portainjerto, de frutos pequeños como cerezas, que se comen muy maduros. En algunas zonas al caqui se le llama palosanto. Ojo con los caquis ASTRINGENTES: si no están blandos del todo «secan» la boca y, comidos en cantidad, pueden formar bolas en el estómago (fitobezoar).',
rec:'Cosecha antes de las heladas, con tijera y dejando el cáliz. Las variedades astringentes se dejan madurar en casa hasta que estén blandas como una gelatina, o se les quita la astringencia en el almacén (el «persimon»).',
prep:'Crudo, con cuchara cuando está muy blando; en batidos, mermeladas y postres; los no astringentes, en láminas en ensalada.',
uses:'Fruta dulce con fibra, vitamina A y C.',
cult:'Ver la pestaña Huerto.',
cul:'Llegó de China y Japón. El kaki de la Ribera del Xúquer, de la variedad Rojo Brillante, tiene Denominación de Origen Protegida; el «persimon» es ese mismo caqui con la astringencia quitada.',
prec:'Los caquis astringentes poco maduros, comidos en cantidad y con el estómago vacío, pueden formar bolas en el estómago (fitobezoar), sobre todo en personas operadas de estómago o con digestiones lentas. Cómelos bien maduros y en cantidad moderada.',
prob:[],ci:{},
tr:{porte:['arbol'],flor:['blanca','amarilla'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{trasplante:[11,12,1,2],cosecha:[10,11,12],
sol:'Pleno sol; protegido del viento (las ramas son frágiles).',suelo:'Profundo y fresco, bien drenado.',
riego:'Regular en verano; la falta de agua hace caer los frutos.',
marco:'5–6 m entre árboles.',
necesita:'Veranos calurosos e inviernos no muy fríos. La mayoría de variedades dan fruto sin polinizar.',
pasos:['Planta en reposo, con el injerto por encima de la tierra.','Tutor y riego al plantar.','Forma en vaso o con un eje central.','Aclara los frutos si hay muchos: las ramas se rompen.','Cosecha antes de las heladas y deja madurar en casa los astringentes.'],
asociar:'abono verde y plantas con flor al pie.',
noasociar:'nada en especial.',
rotacion:'No necesita: es un árbol de muchos años.',
plagas:['Mosca de la fruta: trampas y cosecha a tiempo.','Cochinilla algodonosa (cotonet): enemigos naturales y jabón potásico.','Caída de frutos pequeños en verano por falta de agua o de luz.','Ramas rotas por el peso: aclara y apuntala.'],
cosechar:'Naranja intenso, antes de las heladas, con el cáliz.',
conservar:'Los duros aguantan semanas en un sitio fresco; para que maduren antes, guárdalos con manzanas. Blandos, pulpa congelada.',
variedades:'Rojo Brillante (astringente; tratado en almacén se vende como «persimon»), Hachiya y Triumph (astringentes; Triumph tratado se vende como «Sharon»), Fuyu y Jiro (no astringentes).',
toxico:'No es tóxico. Caquis astringentes poco maduros en cantidad: riesgo de bolas en el estómago (fitobezoar). Perros: las semillas y la piel en cantidad pueden obstruirles el intestino.',
poda:'Ligera, en invierno: aclara el centro y quita ramas secas y cruzadas. Da fruto en los brotes nuevos que salen de ramas del año anterior: no acortes todas las ramas.',
injerto:'Sobre Diospyros lotus o sobre franco de caqui. Injerto de púa a final de invierno.',
polinizacion:'La mayoría da fruto sin polinizar (sin semillas); algunas variedades dan más con un árbol de flores macho cerca.',
anosfruto:'3–5 años.'}}
);
window.PACKS.push({n:58,fecha:'2026-12-18 05:05',titulo:'Frutales 4: higuera, granado y caqui',ids:['figuera','magraner','caquier'],nota:'La higuera y su látex, que quema la piel con el sol; el granado, cuya corteza y raíz no se usan; y el caqui, que se come bien maduro.'});

window.NEWPL.push(
{id:'avellaner',ca:'Avellaner',es:'Avellano',sci:'Corylus avellana',fam:'Betuláceas',col:'#e8c840',risk:1,tags:['huerto','frutal','coc'],parts:'Frutos (avellanas)',harv:[8,9],flor:[1,2,3],
hab:'Silvestre en bosques húmedos, barrancos y orillas de torrentes de la montaña (Pirineo, Montseny, Guilleries). Cultivado en el Camp de Tarragona (Baix Camp, Alt Camp, Priorat), donde se produce la avellana de Reus.',
keys:['Arbusto de muchos tallos desde la base (o arbolito si se le quitan), de 3–6 m, con la corteza lisa, gris o pardo brillante','Hojas casi redondas con una punta corta, la base en corazón, el borde con dientes dobles y ásperas y peludas al tacto','En pleno invierno, antes de las hojas: «gusanillos» amarillos colgantes (amentos, las flores macho) y flores hembra diminutas como yemas con pelillos ROJOS','Fruto: avellana, envuelta en una cubierta de hojitas verdes y flecadas'],
conf:'Se parece al hamamelis o «avellano de bruja», arbusto de jardín de flores amarillas en hilos y hojas parecidas, que no da avellanas comestibles. Las avellanas con un agujerito redondo tienen gusano (balanino): tíralas. ALERGIA: las avellanas son uno de los frutos secos que más reacciones alérgicas graves causan, y su polen, en invierno, también da alergia.',
rec:'Recoge del suelo las avellanas que caen solas entre agosto y septiembre, o sacude las ramas; quita la cubierta y sécalas al sol unos días.',
prep:'Crudas o tostadas; en turrones, panellets, picada, romesco, cremas y chocolate.',
uses:'Fruto seco con grasas saludables, vitamina E y fibra.',
cult:'Ver la pestaña Huerto.',
cul:'La avellana de Reus tiene Denominación de Origen Protegida y la variedad Negreta es la más típica. Las varas largas y flexibles del avellano se usaban para hacer cestos, cercas y varitas de zahorí.',
prec:'ALERGIA a frutos secos: en personas alérgicas puede ser grave (anafilaxia). No des avellanas enteras a menores de 6 años: riesgo de atragantamiento.',
prob:[],ci:{},
tr:{porte:['arbusto','arbol'],flor:['amarilla','roja'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['bosque','humedo','cultivada']},
huerto:{trasplante:[11,12,1,2],cosecha:[8,9],
sol:'Sol o media sombra; en el litoral, mejor un sitio fresco.',suelo:'Fresco y profundo; aguanta algo de cal.',
riego:'Regular en verano, sobre todo en el litoral seco: sin agua, las avellanas salen vanas.',
marco:'4–6 m entre plantas.',
necesita:'Algo de frío en invierno y OTRA variedad cerca que suelte polen a la vez: casi ninguna es autofértil. El viento poliniza.',
pasos:['Planta en reposo dos o más variedades que se polinicen entre sí.','Decide si lo formas con un solo pie (como en el Camp de Tarragona) o en mata de varios tallos.','Quita cada año los hijuelos que salen del pie.','Riega en verano.','Recoge las avellanas que caen y sécalas.'],
asociar:'plantas de sotobosque y abono verde al pie.',
noasociar:'nada en especial.',
rotacion:'No necesita: es un arbusto de muchos años.',
plagas:['Balanino (gusano de la avellana): avellanas con un agujerito; recoge y tira las caídas antes de tiempo.','Eriófido de las yemas (borrissol): yemas hinchadas como bolitas que no brotan; quítalas en invierno.','Pulgones y chinches.','Ardillas y ratones: se comen la cosecha.'],
cosechar:'Las que caen solas, a finales de verano.',
conservar:'Secas y con cáscara, en sitio fresco y seco, hasta un año.',
variedades:'Negreta (DOP Avellana de Reus), Pauetet, Gironell, Morell, Tonda di Giffoni.',
toxico:'No es tóxico. ALERGIA a frutos secos (puede ser grave) y al polen en invierno. Avellanas enteras: riesgo de atragantamiento en menores de 6 años.',
poda:'En invierno: quita hijuelos, ramas secas y las del centro para que entre la luz. Da fruto en las ramas del año anterior: renueva poco a poco las ramas viejas.',
injerto:'Casi nunca se injerta: se multiplica por hijuelos o por acodo. A veces se injerta sobre avellano de Turquía (Corylus colurna), que no echa hijuelos.',
polinizacion:'Casi todas las variedades necesitan otra que suelte polen a la vez (lo lleva el viento); planta al menos dos.',
anosfruto:'3–5 años.'}},
{id:'castanyer',ca:'Castanyer',es:'Castaño',sci:'Castanea sativa',fam:'Fagáceas',col:'#f0e6b0',risk:1,tags:['huerto','frutal','coc'],parts:'Frutos (castañas)',harv:[10,11],flor:[6,7],
hab:'Bosques de suelos ÁCIDOS (granito, pizarra) de la montaña media húmeda: Montseny, Montnegre, Guilleries, Collsacabra, Pirineo oriental. No vive en suelos calizos.',
keys:['Árbol grande de 10–30 m, con la corteza agrietada en surcos que suben en espiral','Hojas GRANDES (15–25 cm), alargadas, SIMPLES, con dientes agudos como una sierra','Flores en largos amentos amarillo-crema y erguidos, de olor fuerte, en junio–julio','Fruto: ERIZO con muchísimas púas finas, que guarda 1–3 castañas brillantes, planas por un lado y con una puntita con pelillos'],
conf:'PELIGRO: no lo confundas con el CASTAÑO DE INDIAS (Aesculus hippocastanum), muy plantado en calles y parques: tiene hojas compuestas en mano (5–7 folíolos), flores blancas en candelabros en primavera y un fruto con POCAS púas cortas y gruesas que guarda una semilla redonda, brillante, sin punta y con una gran mancha clara. Esa semilla es TÓXICA (vómitos, diarrea): no se come ni cruda ni asada.',
rec:'Recoge del suelo las castañas que caen en octubre–noviembre; abre los erizos con el pie (con botas) y usa guantes gruesos: las púas pinchan mucho.',
prep:'Asadas (con un corte en la piel para que no revienten), hervidas, en puré, en harina, en marron glacé; con carne en guisos de otoño.',
uses:'Fruto con almidón y poca grasa; da energía.',
cult:'Ver la pestaña Huerto.',
cul:'La castanyada, la noche de Todos los Santos, se celebra con castañas asadas, boniatos, panellets y vino dulce; las castañeras venden castañas calientes por la calle. Los bosques de castaños se plantaron para la fruta y para madera de toneles y vigas.',
prec:'No confundas sus castañas con las del castaño de Indias, que son tóxicas. Las púas del erizo pinchan mucho: guantes y botas. Crudas en cantidad, indigestas.',
prob:[],ci:{},
tr:{porte:['arbol'],flor:['amarilla','blanca'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['espinas'],hab:['bosque','cultivada']},
huerto:{trasplante:[11,12,1,2],cosecha:[10,11],
sol:'Sol o media sombra.',suelo:'ÁCIDO (sin cal), suelto, profundo y fresco: en suelos calizos amarillea y muere.',
riego:'De lluvia en su zona; en verano seco, algún riego profundo los primeros años.',
marco:'8–12 m entre árboles: se hace muy grande.',
necesita:'Clima húmedo de montaña media, suelo ácido y otra variedad cerca: casi todas necesitan polinizadora.',
pasos:['Comprueba que tu suelo no tiene cal (no hace burbujas con vinagre).','Planta en reposo un árbol injertado, a ser posible de un portainjerto resistente a la tinta.','Riega los primeros veranos.','Poda poco: solo formación y ramas secas.','Recoge las castañas que caen.'],
asociar:'helechos, brezos y plantas de suelo ácido al pie.',
noasociar:'cultivos que necesiten cal o mucho riego al pie.',
rotacion:'No necesita: es un árbol de muchos años.',
plagas:['Avispilla del castaño (agallas rojizas en hojas y brotes): en Cataluña la mantienen a raya pequeños insectos que la parasitan, sobre todo Torymus sinensis, llegado de Francia, junto con parasitoides autóctonos. No fumigues: los matarías.','Chancro (manchas anaranjadas y grietas en la corteza que secan ramas): corta por debajo y desinfecta la herramienta.','Tinta (Phytophthora): raíces podridas y árbol que se seca en suelos encharcados; usa portainjertos resistentes.','Gusanos de la castaña (balanino y carpocapsa): recoge las castañas pronto.'],
cosechar:'Las que caen solas, en octubre–noviembre.',
conservar:'Frescas se estropean pronto: en la nevera 2–3 semanas; congeladas o secas, meses.',
variedades:'Variedades locales del Montseny y las Guilleries; híbridos eurojaponeses resistentes a la tinta (Marsol, Maraval, Bouche de Bétizac).',
toxico:'No es tóxico. Peligro de confundir sus castañas con las del castaño de Indias (tóxicas): ante una ingestión, 91 562 04 20.',
poda:'Poca: en invierno, formación los primeros años y quitar ramas secas o enfermas; desinfecta la herramienta (chancro).',
injerto:'Sobre franco de castaño o sobre híbridos resistentes a la tinta. Injerto de púa o de corona en primavera.',
polinizacion:'Casi todas las variedades necesitan otra cerca que dé polen a la vez.',
anosfruto:'4–6 años injertado; más de 10 de semilla.'}},
{id:'garrofer',ca:'Garrofer',es:'Algarrobo',sci:'Ceratonia siliqua',fam:'Leguminosas',col:'#a8402a',risk:1,tags:['huerto','frutal','coc'],parts:'Frutos (garrofas o algarrobas)',harv:[8,9],flor:[8,9,10,11],
hab:'Árbol del litoral mediterráneo sin heladas, de secano y suelos calizos: Baix Ebre, Montsià, Baix Camp, Garraf, Baleares y País Valencià. Antes era el árbol de los bancales de secano de la costa.',
keys:['Árbol siempre verde de 5–10 m, de copa ancha y redonda, con el tronco grueso y retorcido','Hojas COMPUESTAS de 4–10 folíolos redondeados, duros y brillantes, SIN folíolo al final','Flores pequeñas, rojizas, sin pétalos, en racimos que salen DIRECTAMENTE del tronco y de las ramas viejas, en otoño; huelen fuerte','Fruto: garrofa, vaina marrón oscura de 10–25 cm, gruesa, carnosa y dulce, con semillas muy duras'],
conf:'Las vainas de la falsa acacia (Robinia pseudoacacia), árbol con espinas de calles y márgenes, son FINAS, planas y secas, y sus semillas y corteza son TÓXICAS: no las confundas con las garrofas, que son gruesas y dulces. En América se llama también algarrobo a otros árboles (Prosopis).',
rec:'Varea o recoge las garrofas cuando están marrón oscuro y secas, en agosto–septiembre; a la vez el árbol ya tiene las flores y frutos del año siguiente.',
prep:'Harina de algarroba (como sustituto del cacao) en bizcochos, galletas y bebidas; la goma de las semillas (garrofín, E-410) espesa helados y salsas; antes se daba al ganado.',
uses:'La harina de algarroba es dulce, con fibra y sin cafeína.',
cult:'Ver la pestaña Huerto.',
cul:'Sus semillas, muy iguales de peso, se usaban para pesar el oro y las piedras preciosas: de ahí viene la palabra «quilate». En tiempos de hambre la garrofa fue comida de personas.',
prec:'No confundas las garrofas con las vainas de la falsa acacia, que son tóxicas. No comas las semillas duras.',
prob:[],ci:{},
tr:{porte:['arbol'],flor:['roja'],umb:['no'],hoja:['compuesta'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada','seco']},
huerto:{trasplante:[3,4,10],cosecha:[8,9],
sol:'Pleno sol y calor.',suelo:'Seco, pedregoso y calizo; no soporta el encharcamiento.',
riego:'De secano; riega solo los primeros veranos.',
marco:'10–12 m entre árboles: copa muy ancha.',
necesita:'Clima sin heladas fuertes (menos de –4 °C le hace daño). Hay árboles macho, hembra y hermafroditas: los hembra necesitan uno macho o hermafrodita cerca.',
pasos:['Planta en primavera u otoño un árbol injertado de variedad productiva.','Asegúrate de que haya un algarrobo macho o hermafrodita en los alrededores.','Riega los primeros veranos.','Poda ligera para formar la copa.','Recoge las garrofas maduras a finales de verano.'],
asociar:'plantas de secano (tomillo, romero) al pie; bancales con olivos y almendros.',
noasociar:'cultivos de regadío al pie.',
rotacion:'No necesita: es un árbol de muchos siglos.',
plagas:['Polilla de la garrofa: gusanos en las vainas; recoge pronto y guarda en seco.','Oídio en las hojas.','Ratas y ratones en las garrofas guardadas.','Heladas fuertes.'],
cosechar:'Vaina marrón oscura y seca, a finales de verano.',
conservar:'Secas, en un sitio seco y protegidas de roedores, todo el año.',
variedades:'Rojal, Negra, Matalafera, Duraió, Bugadera.',
toxico:'No es tóxico. Peligro de confundir sus vainas con las de la falsa acacia (Robinia), tóxicas: ante una ingestión, 91 562 04 20.',
poda:'Ligera, en primavera o a final de verano: quita ramas secas y las que se cruzan. NO cortes las ramas viejas ni toques el tronco: las flores y las garrofas salen de ellos.',
injerto:'Casi siempre injertado de escudete o de corona sobre algarrobo de semilla, para tener una variedad hembra o hermafrodita conocida.',
polinizacion:'Los árboles hembra necesitan polen de uno macho o hermafrodita cercano (basta 1 por cada 10–20 hembras); los hermafroditas dan fruto solos.',
anosfruto:'5–8 años injertado.'}}
);
window.PACKS.push({n:59,fecha:'2026-12-18 05:15',titulo:'Frutales 5: avellano, castaño y algarrobo',ids:['avellaner','castanyer','garrofer'],nota:'Frutos secos y de secano: la avellana (ojo con la alergia), la castaña (no confundir con el castaño de Indias) y la garrofa.'});

window.NEWPL.push(
{id:'llimoner',ca:'Llimoner',es:'Limonero',sci:'Citrus limon',fam:'Rutáceas',col:'#fdf4f0',risk:1,tags:['huerto','frutal','coc'],parts:'Frutos (limones)',harv:[10,11,12,1,2,3,4,5],flor:[3,4,5,9,10],
hab:'Cultivado en huertos, patios y macetas del litoral sin heladas fuertes; en la península, sobre todo en Murcia y Alicante. En maceta se da bien en terrazas soleadas.',
keys:['Árbol siempre verde de 3–6 m, con ESPINAS en las ramas','Hojas ovaladas, de borde finamente dentado, con el rabillo sin ala o con un ala muy estrecha; huelen a limón al estrujarlas','Brotes tiernos y capullos de color VIOLÁCEO; flores blancas por dentro y rosadas por fuera, muy perfumadas (azahar)','Fruto: limón amarillo, ovalado, con un pezón en la punta'],
conf:'Se parece a la lima y a los otros cítricos; el naranjo amargo de las calles tiene el rabillo de la hoja con un ala ancha y frutos redondos naranjas. Ojo: el jugo y el aceite de la piel de los cítricos, y sobre todo de la lima y el limón, QUEMAN la piel con el sol (manchas y ampollas).',
rec:'Cosecha los limones cuando estén amarillos (o verde-amarillos) y cedan un poco; corta con tijera dejando un trocito de rabillo. Pueden quedarse semanas en el árbol.',
prep:'Zumo y ralladura en mil platos y postres; limonada, crema catalana (ralladura), mermelada, limones en sal.',
uses:'Rico en vitamina C; zumo de limón con agua tibia y miel, remedio casero clásico para la garganta.',
cult:'Ver la pestaña Huerto.',
cul:'Llegó a la península con los árabes. El limonero «cuatro estaciones» florece y da limones varias veces al año.',
prec:'El jugo y el aceite de la piel con el sol pueden quemar la piel (fitofotodermatitis): lávate las manos y la cara después de exprimir o cortar limones si vas a estar al sol. El ácido daña el esmalte dental si se toma a menudo puro: enjuágate después. Espinas en las ramas.',
prob:[],ci:{},
tr:{porte:['arbol','arbusto'],flor:['blanca','rosa'],umb:['no'],hoja:['entera'],olor:['si'],cuad:['no'],def:['espinas'],hab:['cultivada']},
huerto:{trasplante:[3,4,5],cosecha:[10,11,12,1,2,3,4,5],
sol:'Pleno sol, protegido del viento y del frío.',suelo:'Suelto y muy bien drenado; en suelos muy calizos amarillea (usa un portainjerto tolerante o aporta hierro).',
riego:'Regular todo el año, sin encharcar: poco y a menudo en verano; en maceta, cuando la tierra se seque arriba.',
marco:'4–5 m entre árboles; en maceta, un contenedor de 50 litros o más.',
necesita:'Clima sin heladas fuertes (por debajo de unos –3 °C se daña). Es autofértil.',
pasos:['Planta en primavera, cuando ya no hiele, con el injerto bien por encima de la tierra.','Riega a menudo el primer verano y protégelo del frío el primer invierno.','Quita los brotes que salgan por debajo del injerto.','Abona en primavera y verano con abono para cítricos.','Cosecha a medida que maduran.'],
asociar:'capuchina y caléndula al pie para atraer fauna útil.',
noasociar:'césped o cultivos con mucho riego pegados al tronco (pudren el cuello).',
rotacion:'No necesita: es un árbol de muchos años.',
plagas:['Minador de los cítricos (galerías plateadas en las hojas nuevas): sin importancia en árboles adultos.','Pulgón, mosca blanca y cochinillas (piojo rojo, cotonet): jabón potásico, aceite de parafina y fauna útil.','Araña roja en verano seco.','Gomosis o aguado (Phytophthora): cuello del tronco con goma y corteza podrida por encharcamiento. Si ves hojas jóvenes con bultitos y hoyuelos (psila africana, que transmite una enfermedad grave), avisa al Servei de Sanitat Vegetal de la Generalitat.'],
cosechar:'Amarillo o verde-amarillo y algo blando.',
conservar:'En el frutero, 1–2 semanas; en la nevera, más. El zumo y la ralladura se congelan.',
variedades:'Fino (Primofiori), Verna, Eureka, Lisboa, cuatro estaciones; el Meyer (híbrido, menos ácido) va bien en maceta.',
toxico:'No es tóxico. Jugo y aceite de la piel FOTOTÓXICOS: con el sol, manchas y ampollas; lava la piel. Ácido: daña el esmalte dental.',
poda:'Ligera, después de la cosecha principal y fuera de heladas: quita chupones, ramas secas y las que crecen hacia dentro. No necesita podas fuertes.',
injerto:'Sobre Citrus macrophylla (vigoroso, aguanta la cal), citrange Carrizo, mandarino Cleopatra o Forner-Alcaide 5. Injerto de escudete.',
polinizacion:'Autofértil: un solo árbol da fruto.',
anosfruto:'2–3 años injertado.'}},
{id:'mandariner',ca:'Mandariner',es:'Mandarino (clementino)',sci:'Citrus reticulata y Citrus clementina',fam:'Rutáceas',col:'#fdfaf0',risk:1,tags:['huerto','frutal','coc'],parts:'Frutos (mandarinas, clementinas)',harv:[10,11,12,1,2],flor:[3,4,5],
hab:'Cultivado en el litoral sin heladas fuertes: en Cataluña, sobre todo en el Baix Ebre y el Montsià; en la península, en Castellón y Valencia.',
keys:['Árbol siempre verde de 2–5 m, de copa redonda, sin espinas o con pocas','Hojas lanceoladas, estrechas, con el rabillo con un ala muy pequeña; huelen a mandarina al estrujarlas','Flores blancas de azahar, muy perfumadas, en primavera','Fruto: mandarina, pequeña, naranja, algo aplastada, con la piel fina que se pela muy fácil'],
conf:'Se parece al naranjo dulce y al naranjo amargo de las calles (de frutos amargos que solo sirven para mermelada); la mandarina es más pequeña, aplastada y se pela con los dedos. Como en todos los cítricos, el aceite de la piel puede irritar con el sol.',
rec:'Cosecha cuando la piel esté naranja y el fruto dulce; corta con tijera dejando un trocito de rabillo, sin tirar (se rompe la piel).',
prep:'Fresca; zumo; gajos en ensaladas y postres; piel seca para aromatizar.',
uses:'Fruta con vitamina C y fibra, fácil de comer para los niños.',
cult:'Ver la pestaña Huerto.',
cul:'Las clementinas de les Terres de l\'Ebre tienen Indicación Geográfica Protegida. La clementina se atribuye al hermano Clément, que la encontró en Argelia a finales del siglo XIX.',
prec:'Sin riesgos especiales. El aceite de la piel puede irritar la piel con el sol en personas sensibles.',
prob:[],ci:{},
tr:{porte:['arbol','arbusto'],flor:['blanca'],umb:['no'],hoja:['entera'],olor:['si'],cuad:['no'],def:['no'],hab:['cultivada']},
huerto:{trasplante:[3,4,5],cosecha:[10,11,12,1,2],
sol:'Pleno sol, protegido del viento y del frío.',suelo:'Suelto y bien drenado; en suelos calizos, portainjerto tolerante.',
riego:'Regular, sin encharcar; más en verano.',
marco:'4–5 m entre árboles; también en maceta grande.',
necesita:'Clima sin heladas fuertes. Las clementinas dan fruto sin semillas si no hay otras variedades cerca.',
pasos:['Planta en primavera, sin heladas, con el injerto por encima de la tierra.','Riega a menudo el primer verano.','Quita los brotes que salgan por debajo del injerto.','Abona en primavera y verano.','Cosecha cuando estén dulces.'],
asociar:'capuchina y caléndula al pie.',
noasociar:'cultivos con mucho riego pegados al tronco.',
rotacion:'No necesita: es un árbol de muchos años.',
plagas:['Minador, pulgón, mosca blanca y cochinillas: jabón potásico, aceite de parafina y fauna útil.','Araña roja.','Mosca de la fruta en las variedades de otoño: trampas.','Gomosis por encharcamiento. Hojas con bultitos y hoyuelos (psila africana): avisa al Servei de Sanitat Vegetal de la Generalitat.'],
cosechar:'Naranja y dulce; con tijera.',
conservar:'En sitio fresco, 1–2 semanas; en la nevera, algo más.',
variedades:'Clementinas: Clemenules, Fina, Hernandina (las tres de la IGP Terres de l\'Ebre), Oroval, Marisol; satsumas (Owari); híbridos: Ortanique, Nadorcott, Fortune.',
toxico:'No es tóxico.',
poda:'Ligera, después de la cosecha: aclara el centro, quita chupones y ramas secas.',
injerto:'Sobre citrange Carrizo, mandarino Cleopatra o Forner-Alcaide 5. Injerto de escudete.',
polinizacion:'Autofértil o sin necesidad de polinización. Las clementinas cerca de otras variedades (polinización cruzada por abejas) pueden salir con semillas.',
anosfruto:'2–3 años injertado.'}},
{id:'kiwi',ca:'Kiwi',es:'Kiwi',sci:'Actinidia deliciosa',fam:'Actinidiáceas',col:'#f6eecc',risk:1,tags:['huerto','frutal','coc'],parts:'Frutos (kiwis)',harv:[10,11],flor:[5,6],
hab:'Trepadora de China cultivada en zonas húmedas y templadas: Galicia, Asturias y, en Cataluña, el Maresme y Girona. Necesita agua y protección del viento.',
keys:['Trepadora leñosa muy vigorosa, de hoja caduca, con los tallos jóvenes cubiertos de PELOS ROJIZOS','Hojas grandes, casi redondas, con la base en corazón, verde oscuro por encima y con pelusa blanquecina por debajo','Flores blanco-crema de 4–5 cm que amarillean al envejecer; hay plantas MACHO (solo estambres) y plantas HEMBRA (con un centro blanco con muchos estilos)','Fruto: kiwi, ovalado y peludo por fuera, con la pulpa verde y semillitas negras en círculo'],
conf:'No tiene confusiones peligrosas. El minikiwi (Actinidia arguta) da frutos pequeños, lisos, que se comen con piel y aguanta más el frío. ALERGIA: el kiwi es una de las frutas que más alergias da, a veces graves, sobre todo en niños.',
rec:'Cosecha en octubre–noviembre, antes de las heladas, cuando los frutos aún están duros; maduran en casa en unos días (más rápido junto a manzanas).',
prep:'Crudo, pelado o con cuchara; en macedonias y batidos. Crudo corta la gelatina y ablanda la carne: añádelo al final.',
uses:'Muy rico en vitamina C y fibra; tradicionalmente, para el estreñimiento.',
cult:'Ver la pestaña Huerto.',
cul:'Se llamaba «grosella china»; los neozelandeses le pusieron el nombre de su pájaro nacional, el kiwi, para venderlo en el mundo en los años 1950–60.',
prec:'ALERGIA al kiwi: picor de boca, urticaria e incluso reacciones graves; ojo en niños y en personas alérgicas al látex o al polen. Sus pelos pueden irritar la boca.',
prob:[],ci:{},
tr:{porte:['arbusto'],flor:['blanca'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['cultivada','humedo']},
huerto:{trasplante:[11,12,1,2,3],cosecha:[10,11],
sol:'Sol o media sombra; protegido del viento (rompe los brotes) y de las heladas tardías.',suelo:'Ácido o neutro, profundo, fresco y bien drenado; en suelos calizos amarillea.',
riego:'Abundante y regular en verano: tiene hojas grandes y gasta mucha agua.',
marco:'4–5 m entre plantas, sobre una pérgola o espaldera en T de 1,8–2 m de alto.',
necesita:'Una estructura fuerte para trepar, agua y una planta MACHO por cada 6–8 hembras (o una variedad autofértil).',
pasos:['Planta en reposo una o varias hembras y al menos un macho.','Monta antes la pérgola o espaldera y ata un solo tallo hasta arriba.','Forma brazos horizontales sobre los alambres.','Poda en invierno y despunta en verano.','Cosecha los kiwis duros en otoño y déjalos madurar en casa.'],
asociar:'nada en especial; mantillo al pie para guardar humedad.',
noasociar:'cultivos que compitan por el agua al pie.',
rotacion:'No necesita: es una planta de muchos años.',
plagas:['Cochinillas en los troncos: frótalas o usa aceite de parafina en invierno.','Chancro bacteriano (PSA): manchas en hojas, brotes secos y exudados rojizos en el tronco; poda por debajo, desinfecta la tijera y avisa al Servei de Sanitat Vegetal de la Generalitat.','Podredumbre gris (Botrytis) de los frutos guardados.','Caracoles y babosas en los brotes jóvenes.'],
cosechar:'Duro, en octubre–noviembre, antes de las heladas.',
conservar:'Duros, en la nevera, varios meses; para madurarlos, unos días a temperatura ambiente con manzanas.',
variedades:'Hayward (hembra, la más común) con machos Tomuri o Matua; Summerkiwi; de pulpa amarilla (Actinidia chinensis); autofértil: Jenny; minikiwi (Actinidia arguta).',
toxico:'No es tóxico. ALERGIA al kiwi, a veces grave.',
poda:'En invierno: da fruto en los brotes del año que nacen de ramas del año anterior; corta las ramas que ya dieron fruto y deja ramas nuevas cada 30–50 cm. En verano, despunta los brotes largos.',
injerto:'Se multiplica por estaca o injertando la variedad sobre kiwi de semilla.',
polinizacion:'Hay plantas macho y hembra: solo las hembras dan kiwis, y necesitan un macho cerca (1 por cada 6–8). Las abejas y el viento llevan el polen.',
anosfruto:'3–5 años.'}}
);
window.PACKS.push({n:60,fecha:'2026-12-18 05:25',titulo:'Frutales 6: limonero, mandarino y kiwi',ids:['llimoner','mandariner','kiwi'],nota:'Dos cítricos de la costa (ojo con el zumo de limón al sol) y el kiwi, que necesita planta macho y hembra. Con este pack terminan los frutales de esta tanda.'});

window.NEWPL.push(
{id:'boix',ca:'Boix',es:'Boj',sci:'Buxus sempervirens',fam:'Buxáceas',col:'#d8d880',risk:1,tags:['madera','toxica'],parts:'Ninguna: hojas tóxicas; se usa la madera',harv:[],flor:[3,4],
hab:'Matorrales y bosques claros de suelos calizos de la montaña media: Prepirineo, Pirineo, sierras de Lleida y Tarragona; forma bojedales en las umbrías. Muy plantado en setos y jardines. Desde 2014, cuando llegó a la Garrotxa, la polilla del boj ha arrasado cerca del 40 % de los bojedales catalanes.',
keys:['Arbusto siempre verde de 1–5 m, muy ramoso, de crecimiento lentísimo','Hojas pequeñas (1–3 cm), OPUESTAS, ovaladas, duras y brillantes, con el borde entero y a menudo una muesca en la punta','Huele fuerte (como a orín de gato), sobre todo con humedad','Flores diminutas verde-amarillentas en grupitos, en marzo–abril; fruto: cápsula con 3 «cuernos»'],
conf:'Se parece al arrayán o murta (Myrtus communis), de hojas opuestas más puntiagudas que huelen bien al estrujarlas, y al aladierno (Rhamnus alaternus), de hojas ALTERNAS y con dientecillos. Las hojas de boj NO se usan en infusiones: son tóxicas.',
rec:'No se recogen las hojas. La madera se corta de ejemplares muertos o de podas; no cortes boj vivo en el monte, ya muy castigado por la polilla.',
prep:'No tiene ningún uso alimentario ni medicinal casero.',
uses:'Madera para tallar, tornear y grabar; seto de jardín.',
cult:'Sol o sombra, suelo bien drenado (le va la cal); aguanta la poda. En el jardín, vigila la polilla del boj (orugas verdes con rayas negras que se comen las hojas en primavera y verano): retíralas a mano o usa un insecticida biológico (Bacillus thuringiensis).',
cul:'Su madera, amarilla, muy dura y de grano finísimo, era la de los grabados de imprenta, los peines, las cucharas y las piezas de ajedrez. El nombre Buxus viene del griego puxos, caja, por las cajitas que se hacían con ella.',
prec:'Hojas, corteza y raíces tóxicas: no las tomes en infusión ni se las des a animales. El serrín puede irritar y dar alergia: mascarilla al trabajarlo.',
prob:[],ci:{},
tr:{porte:['arbusto'],flor:['verde','amarilla'],umb:['no'],hoja:['entera'],olor:['si'],cuad:['no'],def:['no'],hab:['seco','bosque','cultivada']},
peligro:{partes:'Hojas, corteza y raíces.',
sustancia:'Alcaloides (como la ciclovirobuxina).',
sintomas:'Vómitos, dolor de barriga y diarrea; en cantidad, mareo, temblores y convulsiones.',
tiempo:'En pocas horas.',
piel:'La savia y el serrín pueden irritar la piel: lava con agua y jabón.',
auxilios:['Saca los restos de la boca; que se enjuague y escupa.','No provoques el vómito.','Llama al Servicio de Información Toxicológica (91 562 04 20).','Llama al 112 si tiene convulsiones, está muy adormilado o le cuesta respirar.'],
mascotas:'Tóxico para perros, gatos y caballos: vómitos, diarrea, babeo; los caballos pueden tener cólicos graves. No tires restos de poda a los cercados. Llama al veterinario.',
casa:'Como seto no da problemas si no se mastica: enseña a los niños que no se comen sus hojas y recoge los restos de poda.'},
madera:{dureza:'Muy dura y compacta: de las maderas europeas más duras.',
densidad:'Muy pesada: unos 830–980 kg/m³ seca, según la fuente; casi no flota.',
veta:'Amarillo pálido muy uniforme, casi sin veta visible y de grano finísimo.',
talla:'Excelente: la gubia y el formón cortan limpio en todas direcciones y admite detalles finísimos y grabado a la testa. Necesita herramientas muy afiladas.',
secado:'Lento y delicado: se raja si se seca deprisa. Seca piezas pequeñas, con las testas selladas, a la sombra y durante mucho tiempo.',
defectos:'Troncos delgados y retorcidos: solo da piezas pequeñas. Grietas de secado.',
lena:'Arde bien y da mucho calor, pero las piezas son pequeñas.',
carbon:'Bueno: en Mallorca los carboneros usaban a veces el boj balear como carbón de calidad. Del boj común no hay datos fiables de uso en forja.',
polvo:'El serrín puede irritar la piel, los ojos y las vías respiratorias y dar alergia o asma. Trabaja con aspiración y mascarilla FFP2.',
usos:'Cucharas, peines, piezas de ajedrez, bolas, flautas y otros instrumentos, mangos, reglas, planchas de grabado.',
evitar:'No uses sus hojas ni ramas con hojas para ahumar ni asar. Compra boj de origen controlado o aprovecha ejemplares muertos.'}},
{id:'alzina',ca:'Alzina',es:'Encina',sci:'Quercus ilex',fam:'Fagáceas',col:'#d8c870',risk:1,tags:['madera','coc'],parts:'Bellotas; madera',harv:[10,11,12],flor:[4,5],
hab:'El árbol de los encinares: forma bosques en casi toda Cataluña por debajo de unos 1.000 m, en suelos calizos y silíceos. En el interior seco y en el sur la sustituye la carrasca (Quercus ilex subsp. rotundifolia), de bellotas más dulces.',
keys:['Árbol siempre verde de 5–20 m, de copa densa y redondeada; corteza gris oscura agrietada en placas pequeñas','Hojas duras, verde oscuro por encima y gris-blanquecinas y PELUDAS por debajo; de borde entero en los árboles adultos y con dientes PINCHUDOS en los rebrotes y árboles jóvenes','Flores en amentos amarillentos colgantes en primavera','Fruto: bellota con una cúpula de escamas apretadas'],
conf:'Las hojas pinchudas de las encinas jóvenes recuerdan al ACEBO (Ilex aquifolium), de hojas brillantes por las dos caras y bolitas ROJAS TÓXICAS. La coscoja (Quercus coccifera) es un arbusto de hojas pinchudas verdes y lisas por las dos caras. El alcornoque (Quercus suber) tiene la corteza de corcho.',
rec:'Recoge las bellotas caídas en otoño, sanas y sin agujeros. Para la madera, aprovecha podas, aclareos y árboles caídos: el encinar se corta con permiso y siguiendo una gestión forestal.',
prep:'Bellotas tostadas o hervidas, o en harina después de quitarles el amargor (taninos) en remojo varios días cambiando el agua. Las de carrasca, más dulces, se comían tostadas.',
uses:'Leña y carbón de los mejores; bellotas para el ganado y, en tiempos de hambre, para las personas.',
cult:'Crece despacio; aguanta la sequía, el frío y la poda. Siembra bellotas frescas en otoño, en maceta honda, porque echan una raíz muy larga desde el principio.',
cul:'El carbón de encina, hecho en las carboneras del bosque, abasteció durante siglos las cocinas, las forjas y las ciudades catalanas. Con la madera se hacían ejes de carros, mazos y mangos de herramientas.',
prec:'Bellotas crudas en cantidad: indigestas por los taninos. Muchas bellotas son tóxicas para el ganado (caballos, vacas) y para los perros. El serrín de encina, como el de otras maderas duras, puede causar cáncer de nariz si se respira a menudo: aspiración y mascarilla.',
prob:[],ci:{},
tr:{porte:['arbol'],flor:['amarilla','verde'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['espinas','no'],hab:['bosque','seco']},
madera:{dureza:'Muy dura y muy resistente al roce y al golpe.',
densidad:'Muy pesada: alrededor de 900 kg/m³ o más.',
veta:'Duramen pardo rojizo oscuro y albura más clara; grano fino, con radios brillantes (espejuelos) en el corte radial.',
talla:'Difícil: muy dura, embota los filos y se astilla en las vetas cruzadas. Mejor para torno y piezas robustas que para detalle fino; tállala algo verde y con herramientas muy afiladas.',
secado:'Muy difícil: se raja y se tuerce mucho. Seca despacio, a la sombra, con las testas selladas, durante años.',
defectos:'Grietas, torceduras, troncos irregulares y nudos; casi nunca da tablas largas y rectas.',
lena:'De las mejores: mucho calor, brasa muy duradera y poco humo. Necesita estar bien seca (dos años).',
carbon:'Excelente: es el carbón tradicional para cocinar, la barbacoa y la forja.',
polvo:'El polvo de las maderas duras como la encina está clasificado como cancerígeno (cáncer de nariz y senos) si se respira a menudo. Trabaja con aspiración y mascarilla FFP2 o FFP3.',
usos:'Leña, carbón, mangos de herramientas, mazos, ejes y ruedas, suelos, piezas de torno.',
evitar:'No quemes nunca madera pintada, barnizada o tratada. Las bellotas en grandes cantidades son tóxicas para el ganado.'}},
{id:'arboc',ca:'Arboç',es:'Madroño',sci:'Arbutus unedo',fam:'Ericáceas',col:'#f6f0e0',risk:1,tags:['madera','coc'],parts:'Frutos (madroños); madera',harv:[10,11,12],flor:[10,11,12],
hab:'Encinares, alcornocales y matorrales de toda la Cataluña litoral y prelitoral, sobre todo en suelos ácidos: Montseny, Montnegre, Gavarres, Garrotxa, Ports.',
keys:['Arbusto o arbolito siempre verde de 2–8 m, con la corteza ROJIZA que se pela en tiras','Hojas lanceoladas, brillantes, de borde aserrado, con el rabillo rojizo','Flores blancas o rosadas en forma de farolillo (como un cascabel), en racimos colgantes, en otoño','Fruto: madroño, bola de 2 cm cubierta de granitos, que pasa de amarillo a naranja y rojo; tarda un año en madurar y coincide con las flores'],
conf:'No se confunde con plantas peligrosas. Las hojas recuerdan a las del laurel, que no tiene dientes y huele al estrujarlas. En jardines hay otros madroños (Arbutus andrachne y sus híbridos), también de fruto comestible.',
rec:'Recoge los madroños bien rojos y blandos, de octubre a diciembre. La madera, de podas o aclareos.',
prep:'Crudos, maduros y en poca cantidad; en mermelada, confitura y licor de madroño.',
uses:'Fruta silvestre con vitamina C; madera para tallar, leña y carbón.',
cult:'Sol o media sombra, suelo bien drenado, mejor ácido; aguanta la sequía. Es muy decorativo en otoño, con flores y frutos a la vez.',
cul:'Su nombre latino, unedo, se explica como «unum edo», «como solo uno», porque comer muchos sienta mal. El oso y el madroño son el símbolo de Madrid.',
prec:'Los madroños muy maduros fermentan en el árbol y tienen algo de alcohol: comer muchos puede marear un poco y sentar mal. Moderación, y sobre todo en niños.',
prob:[],ci:{},
tr:{porte:['arbusto','arbol'],flor:['blanca','rosa'],umb:['no'],hoja:['entera'],olor:['no'],cuad:['no'],def:['no'],hab:['bosque','seco']},
madera:{dureza:'Dura.',
densidad:'Densa y pesada; no se ha encontrado un dato fiable de densidad para darlo aquí.',
veta:'Rosada a pardo rojiza, de grano fino y uniforme.',
talla:'Buena: se talla bien en verde y admite detalle; buena para cucharas y piezas de torno.',
secado:'Delicado: tiende a rajarse y a torcerse. Desbasta en verde y deja secar despacio, a la sombra.',
defectos:'Troncos tortuosos y de poco diámetro; grietas de secado.',
lena:'Muy buena: arde con mucho calor.',
carbon:'Muy apreciado: con su carbón se abastecían antiguamente las fraguas.',
polvo:'Sin datos específicos; como con cualquier madera, usa aspiración y mascarilla FFP2.',
usos:'Cucharas, cazos y utensilios de cocina, mangos, piezas de torno, leña y carbón.',
evitar:'No cortes los madroños del monte: aprovecha podas y aclareos autorizados.'}}
);
window.PACKS.push({n:61,fecha:'2026-12-18 05:40',titulo:'Madera 1: boj, encina y madroño',ids:['boix','alzina','arboc'],nota:'Primer pack de maderas: nueva pestaña «Madera» (dureza, densidad, veta, talla, secado, leña, carbón y polvo) y filtro «Madera». Sin datos inventados: cuando no hay uno fiable, se dice.'});
