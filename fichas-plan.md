# Plan de PAQUETES NUEVOS con ficha + remedios + láminas (pedido del usuario, 11-12-2026 08:29)
Pedido literal: «Encadena más paquetes de plantas con toda la ficha e ilustraciones. Empecemos por 10 paquetes adicionales».
La VERSION publicada está en packs-plan.md (línea VERSION). Actualízala tras cada publicación.

## Método (cada turno = 1 paquete de 3 plantas NUEVAS)
1. Investiga la monografía EMA/HMPC de cada planta (WebSearch rápido; si no hay, dilo en «fuente» y sé prudente).
2. En packs.js añade, siguiendo EXACTAMENTE el patrón del Pack 16 (malvi/trepo/primavera):
   - window.NEWPL.push({...}) con TODOS los campos: id,ca,es,sci,fam,col,risk(1–3),tags(dig,resp,rel,piel,diu,cor,coc),parts,harv,flor,
     hab,keys[4],conf (confusiones tóxicas PRIMERO),rec,prep,uses,cult,cul,prec,prob(ids de PROBS),ci(claves CI de index.html: emb,lact,nin,ado,
     antic,cor,antid,sed,contr,diab,tir,diur,med,hig,ren,epi,comp,lab,refl,asma; 'x'/'p'),tr (valores válidos de QS).
   - window.PACKS.push({n,fecha,titulo,ids,nota}).
   - window.REM[id] = {resumen,dosis{adulto,max,ninos,duracion,inter},recetas[3],sobre{hay,sintomas,consecuencias,hacer[con 112 y 91 562 04 20],frenar},fuente}.
   - Reglas de seguridad: edades EMA; miel nunca <1 año; oleatos solo con planta SECA; 112 primero para síntomas graves; ci coherente con el texto.
3. node --check packs.js; node lam/tools/audit.js (las 2 líneas de genciana/arnica son normales); node lam/tools/dumppl.js (actualiza lam/plants.json).
4. Láminas: escribe lam/pNN.py (NN = número de pack) siguiendo lam/p16.py y lam-plan.md (6 láminas; «qué evitar» = confusión MÁS peligrosa de conf,
   danger=True si es tóxica). No dibujes umbelas si la planta no las tiene (usa branch_tree / corymb_heads para ramilletes).
   cd lam && python3 build.py id1 id2 id3 && python3 tools/shot.py /tmp/pNN.png ; mira la vista previa (recortes con PIL) y corrige solapes.
5. Pruebas: python3 lam/tools/t2.py, t4.py, t10.py («errs []»), python3 lam/tools/t_lam.py («bad []»).
6. Publica con publish_files (mode patch, base_version = VERSION): packs.js, ilus/index.js y los 3 ilus/<id>.js nuevos (si tocaste gen.py, todos los ilus).
7. Actualiza VERSION en packs-plan.md, marca HECHO aquí y termina con una línea breve para el usuario.
Si el paquete asignado ya está HECHO, haz el siguiente pendiente. Si todos están hechos, solo confirma.

## Paquetes (16–25)
16. malvi (Althaea officinalis), trepo (Verbascum thapsus), primavera (Primula veris) — HECHO (versión 1796974399-2c5a)
17. reina-prats (Filipendula ulmaria), salze (Salix alba/purpurea, corteza), bedoll (Betula pendula, hoja) — HECHO (versión 1796974637-8cf9)
18. boixerola (Arctostaphylos uva-ursi; ojo boj Buxus tóxico), bruguerola (Calluna vulgaris), vara-or (Solidago virgaurea; ojo Senecio con PA) — HECHO (versión 1796975848-0686)
19. gerdera (Rubus idaeus, hoja), esbarzer (Rubus fruticosus, hoja), maduixera (Fragaria vesca, hoja) — HECHO (1796976863-0636)
20. peu-lleo (Alchemilla vulgaris), tormentilla (Potentilla erecta), sarronets (Capsella bursa-pastoris) — HECHO (1796977413-5375)
21. noguer (Juglans regia, hoja), roure (Quercus robur/petraea, corteza), galzeran (Ruscus aculeatus; bayas tóxicas) — HECHO (1796978919-f65c)
22. berbena (Verbena officinalis), xicoira (Cichorium intybus), carxofa (Cynara cardunculus/scolymus, hoja) — HECHO (1796980383-b200)
23. camamilla-romana (Chamaemelum nobile), sempreviva (Helichrysum stoechas; ojo Santolina), donzell (Artemisia absinthium; tuyona, alto riesgo) — HECHO (1796980621-58d6)
24. all (Allium sativum; ojo ajos silvestres vs cólquico/lirio de los valles), nabiu (Vaccinium myrtillus; ojo belladona), lli (Linum usitatissimum, semilla) — HECHO (1796981890-38e7)
25. vinya (Vitis vinifera, hoja roja), castanyer-india (Aesculus hippocastanum; semilla tóxica cruda, confusión con castaña), panis (Zea mays, estigmas) — HECHO (1796983460-a67b)
R4. HECHA 10:29 UTC (1796984935-64f1): C1–C3, I1–I12 y menores M1–M24 aplicados (M2 dosis EMA fresa; M24 todos).
    publica; SendUserMessage con resumen.

## TANDA 2 (pedida 12:29 hora local, 11 dic): 10 paquetes más, 26–35, mismo método (pasos 1–7)
Ojo: no repetir ids existentes; usar ids nuevos en catalán sin acentos. Cada paquete: NEWPL + PACKS (n:26…) + REM + lam/pNN.py (6 láminas) + pruebas + publicar.
26. anis (Pimpinella anisum, fruto comprado), comi (Carum carvi, fruto), julivert (Petroselinum crispum) — umbelíferas: ojo cicuta, enante y Aethusa (julivert de gos); recomendar semillas compradas — HECHO (1796988850-76ed)
27. passiflora (Passiflora incarnata), escolzia (Eschscholzia californica), civada (Avena sativa, hierba/grano verde) — sueño y nervios — HECHO (1796989745-5dc3)
28. equinacia (Echinacea purpurea), hamamelis (Hamamelis virginiana, externo), consolda (Symphytum officinale; SOLO externo, alcaloides pirrolizidínicos; ojo dedalera) — HECHO (1796990386-af55)
29. centaura (Centaurium erythraea), te-muntanya (Sideritis spp.), matricaria (Tanacetum parthenium; vs manzanilla) — HECHO (1796991896-ad77)
30. gram (Elymus repens, rizoma), gavo (Ononis spinosa, raíz), herniaria (Herniaria glabra) — urinarias — HECHO (1796993404-148a)
31. heura (Hedera helix, hoja; bayas tóxicas, dermatitis), serpol (Thymus serpyllum), hisop (Hyssopus officinalis; convulsiones con aceite) — HECHO (1796994908-1a4f)
32. melilot (Melilotus officinalis; cumarinas), salicaria (Lythrum salicaria), freixe (Fraxinus excelsior/angustifolia, hoja) — HECHO (1796996509-aa95)
33. frangula (Frangula alnus, corteza envejecida 1 año; alto riesgo), fenigrec (Trigonella foenum-graecum, semilla), celidonia (Chelidonium majus; hepatotóxica: ficha de «no tomar», solo conocerla) — HECHO (1796997966-a1cd)
34. menta-pebrera (Mentha x piperita), taronger (Citrus aurantium, flor de azahar), gingebre (Zingiber officinale, rizoma comprado) — HECHO (1796999457-3db2)
35. cassis (Ribes nigrum, hoja), centinodia (Polygonum aviculare), ruda (Ruta graveolens; tóxica/abortiva: ficha de «no tomar») — HECHO (1797000930-983c)
R5. Revisión experta (agente) de packs 26–35 como R4 → revision-5.md; aplicar C, I y menores; publicar; SendUserMessage resumen. — HECHA 15:37 UTC (1797003421-cd62). Si llega el turno R5 programado, solo confirmar.
- gen.py: evitar_plate(..., left_warn=True) pone «!» naranja en la izquierda (fichas de «no tomar», p.ej. ruda en pack 35).

36. aloc (Vitex agnus-castus), pilosella (Pilosella officinarum), pensament (Viola tricolor/arvensis) — HECHO (1797004645-a3c6). Pedido suelto del usuario 16:52; sin revisión experta aún.

GITHUB: la app también está en github.com/MarcBasquensDuran/cuaderno-plantas (clon en /home/claude/cuaderno-plantas, rama main; Pages en https://marcbasquensduran.github.io/cuaderno-plantas/). Tras cada publicación del artefacto, copiar index.html, packs.js e ilus/ al clon, commit y push. PWA: manifest.webmanifest, sw.js (registro solo en github.io), iconos; si cambian archivos base, subir CACHE de sw.js (cuaderno-plantas-vN) para forzar actualización.
- FOTOS fuera de Claude (12 dic): IndexedDB cpm-fotos + sync Google Drive (drive.file, carpeta «Cuaderno plantas - fotos», appProperties lid/plant/kind/date) + ZIP. ID de cliente lo pega el usuario en «Mi herbario» (localStorage cpm-gclient). Test con Drive simulado: /tmp/fotos/test.py.

## TANDA HUERTO (cultivos), pedida 12 dic 19:52 local: 5 packs de más a menos habituales
Esquema: NEWPL normal con tags ['huerto','coc'], prob:[], ci:{} (o lo que toque), cult:'Ver la pestaña Huerto.', SIN REM, y campo huerto:{semillero[],siembra[],trasplante[],cosecha[] (meses litoral catalán), sol, suelo, riego, marco, necesita, pasos[], asociar, noasociar, rotacion, plagas[], cosechar, conservar, variedades (locales catalanas/españolas), toxico}. harv = meses de cosecha. audit.js ya lo valida.
Láminas: lam/pNN.py como siempre; «evitar» = mala hierba tóxica parecida, parte tóxica de la propia planta o confusión real. Reutilizables en p37: compound_leaf, solanum_flower, tomato_fruit, nightshade_plant, tuber, globe, onion_bulb, narcissus.
Tras publicar el artefacto: copiar index.html, packs.js, ilus/index.js e ilus/<ids>.js a /home/claude/cuaderno-plantas, commit y push (git -c push.negotiate=true push).
37. tomaquet, patata, ceba — HECHO (1797101923-bdd4)
38. enciam (lechuga, Lactuca sativa), pebrot (pimiento, Capsicum annuum), carbasso (calabacín, Cucurbita pepo) — HECHO (1797103798-efcd)
39. mongeta (judía, Phaseolus vulgaris; cruda tóxica), blat-de-moro (maíz, Zea mays), albergina (berenjena, Solanum melongena) — HECHO (1797105612-3d12)
40. pastanaga (zanahoria, Daucus carota; OJO evitar: cicuta/Aethusa), cogombre (pepino, Cucumis sativus), bleda (acelga, Beta vulgaris) — HECHO (1797107406-d9a3)
41. carbassa (calabaza, Cucurbita maxima/moschata; cucurbitacinas amargas), pesol (guisante, Pisum sativum; evitar: Lathyrus/guisante de olor tóxico), melo (melón, Cucumis melo) — HECHO (1797109202-dac6)
R6. Revisión experta (agente) de 37–41: horticultura (calendarios litoral catalán, marcos, plagas), toxicidad, láminas en lam/review6/ → revision-6.md; aplicar todo, publicar artefacto + GitHub, SendUserMessage resumen. — HECHA 21:40 UTC (1797111636-4abb), artefacto + GitHub.

## TANDA HUERTO 2 (pedida 17 dic 18:15 local): 10 packs más de cultivos, de más a menos habituales
Mismo esquema y método que TANDA HUERTO (campo huerto, tags ['huerto','coc'], sin REM; teléfonos 112 y 91 562 04 20 en huerto.toxico si hay riesgo real; rasgos de «evitar» comparando la MISMA fase de la planta, p. ej. roseta con roseta; variedades solo si son seguras). Publicar artefacto + GitHub tras cada pack. Cada aviso programado hace el PRIMER elemento sin «HECHO» de esta lista (pack o revisión).
42. porro (puerro), espinac (espinaca), fava (haba; favismo) — HECHO (versión 1797528149-a0b1)
43. col (col/repollo), broquil (brócoli), coliflor — HECHO (versión 1797528898-de20)
44. rave (rábano), remolatxa (remolacha), api (apio; confusión con cicuta y fotosensibilidad) — HECHO (versión 1797529222-4ff7)
45. sindria (sandía), cigro (garbanzo), gira-sol (girasol) — HECHO (versión 1797529504-4b75)
46. nap (nabo), canonges (canónigos), ruca (rúcula) — HECHO (versión 1797529833-f5fe)
R7. Revisión experta (agente) de 42–46 — HECHO: aplicados C1–C2, I1–I10 y M1–M13 (versión 1797531619-ac7b). Informe en revision-7.md.
47. escarola, xirivia (chirivía; fototóxica y confusión con cicuta), moniato (boniato) — HECHO (versión 1797530160-13d6)
48. esparrec (espárrago; bayas tóxicas), cibulet (cebollino; confusión con colchicum/narciso), llentia (lenteja) — HECHO (versión 1797530458-b23b)
49. col-arrissada (kale), ruibarbre (ruibarbo; hojas tóxicas), nyamera (tupinambo) — HECHO (versión 1797530720-87e9)
50. cacauet (cacahuete; alergia), okra, physalis (alquequenje; verde tóxico) — HECHO (versión 1797531010-a03b)
51. blat (trigo; cornezuelo), ordi (cebada), arros (arroz, Delta de l'Ebre) — HECHO (versión 1797531285-b96a)
R8. Revisión experta (agente) de 47–51 — HECHO: aplicados C1, I1–I3 y M1–M11 (versión 1797532221-2172). Informe en revision-8.md. TANDA HUERTO 2 TERMINADA.

## TANDA 3: TÓXICAS DE CASA, FRUTALES Y MADERA (pedida el 17-12 a las 21:47: «los primeros 10 packs cada 10 minutos, concatenados, desde las 04:00»)
Mismo método general (ficha completa + 6 láminas + comprobaciones + artefacto + GitHub + VERSION + HECHO). Antes de empezar: si en mejoras-plan.md queda algún paquete sin HECHO, termínalo primero. Cada aviso hace el PRIMER elemento sin «HECHO» de esta tanda.
Esquemas nuevos (créalos en el primer pack de cada tipo, con audit.js adaptado, pestaña propia en index.html y prueba en navegador móvil/oscuro):
- TÓXICAS (52–54): tags ['toxica'], sin REM ni huerto; pestaña «Peligro»: partes tóxicas, sustancia, síntomas y en cuánto tiempo, primeros auxilios (enlazar a la pantalla de emergencia de M1 con la planta ya puesta), mascotas, con qué se confunde; teléfonos 91 562 04 20 y 112. Filtro «Tóxicas» en la lista. risk 3 cuando haya riesgo grave. Lámina «evitar» = la confusión típica o la parte más peligrosa.
- FRUTALES (55–60): tags ['huerto','frutal','coc']; reutiliza el campo huerto (plantación, cosecha, marco, riego, plagas, variedades catalanas, toxico) y añade poda, injerto (portainjertos habituales), polinizacion (autofértil o necesita otra variedad), anosfruto (años hasta dar fruto); la pestaña Huerto los muestra si existen. Aviso común: semillas y huesos con amigdalina (cianuro) donde toque.
- MADERA (61 en adelante): campo madera {dureza, densidad (kg/m³ aprox.), veta, talla (cómo responde a gubia y formón), secado, defectos, lena (poder calorífico, chispas, humo), carbon (calidad para forja/barbacoa), polvo (alergias/toxicidad del serrín), usos, evitar}; pestaña «Madera»; filtro «Madera». Sin valores inventados: si no hay dato fiable, dilo.
52. ponsetia (flor de Pascua), difenbaquia (dieffenbachia), potus (potos) — plantas de interior. HECHO (esquema TÓXICAS creado: campo peligro, pestaña «Peligro», filtro «Tóxica», etiquetas TOXL, enlace PELIGRO.ficha; audit/xaudit adaptados; prueba /tmp/m1/t8.py; versión 1797563617-5d33)
53. baladre (adelfa; humo y agua del jarrón tóxicos), teix (tejo), ricí (ricino). HECHO (ids baladre, teix, rici; confus.js con ficha: para adelfa/tejo/ricino; enlaces sin duplicados; prueba /tmp/m1/t9.py; versión 1797564193-ca25)
54. estramoni (estramonio), sarriassa (aro, Arum italicum), lantana. HECHO (confus.js estramonio→ficha; versión 1797564580-991f)
R11. Revisión experta (agente: toxicología clínica y botánica) de 52–54 → revision-11.md; aplicar todo; publicar; GitHub; SendUserMessage. HECHO (hecha directamente con WebSearch: 0 críticos, 2 importantes, 3 menores, aplicada; versión 1797568326-681b)
55. pomera (manzano), perera (peral), codonyer (membrillero). HECHO (esquema FRUTALES creado: tag frutal, sección «Árbol frutal» en Huerto, filtro, excluidos de Mi huerto; audit adaptado; prueba /tmp/m1/t11.py; versión 1797565084-d290)
56. cirerer (cerezo), prunera (ciruelo), albercoquer (albaricoquero; amigdalina). HECHO (límite EFSA de almendras de albaricoque comprobado; versión 1797565592-af16)
57. presseguer (melocotonero), nesprer (níspero), ametller (almendro; almendra amarga). HECHO (nesprer = níspero japonés, Eriobotrya; versión 1797566142-e113)
58. figuera (higuera; látex fototóxico), magraner (granado), caquier (caqui). HECHO (versión 1797566778-84b2)
R12. Revisión experta (agente: fruticultura mediterránea y seguridad) de 55–58 → revision-12.md; aplicar todo; publicar; GitHub; SendUserMessage. HECHO (0 críticos, 9 importantes, 17 menores, todo aplicado; versión 1797568246-0a8d)
59. avellaner (avellano; alergia), castanyer (castaño; ojo con el castaño de Indias, ya en la app), garrofer (algarrobo). HECHO (versión 1797567439-9622)
60. llimoner (limonero; fototoxicidad), mandariner (mandarino), kiwi. HECHO (versión 1797567969-9fcb)
61. MADERA 1: crear pestaña «Madera» y fichas boix (boj; hojas tóxicas; madera de talla fina), alzina (encina; leña y carbón), arboç (madroño; frutos con alcohol al sobremadurar). HECHO (ids boix, alzina, arboc; esquema MADERA: tag madera, campo madera, pestaña y filtro, audit; boj de confus.js enlazado; prueba /tmp/m1/t12.py; versión 1797569247-1d8f)
R13. Revisión experta (agente: carpintería/talla, leñas y carbón, toxicología, fruticultura) de 59–61 → revision-13.md; aplicar todo; publicar; GitHub; SendUserMessage final con resumen de toda la tanda. HECHO (hecha directamente con WebSearch: 0 críticos, 1 importante, 2 menores, aplicada; versión 1797569476-8678). TANDA 3 TERMINADA.

## TANDA 4 (pedida el 18-12 a las 10:01: «Haz otros 10 packs más de plantas»)
Mismo método que la tanda 3. Esquemas: MADERA (tag 'madera' + campo madera; si además es tóxica, tag 'toxica' + peligro), HUERTO (tags ['huerto','coc'] + campo huerto), FRUTOS SILVESTRES (tags ['huerto','frutal','coc'] + huerto con poda, injerto, polinizacion, anosfruto). Ids en ASCII sin acentos. Revisiones con agente que use solo WebSearch (no WebFetch: nadie puede aprobarlo); si el agente se bloquea, hacerla directamente.
62. MADERA 2: faig (haya; hayucos crudos en cantidad, tóxicos), auro (arce), om (olmo). HECHO (versión 1797584987-93b6)
63. MADERA 3: pollancre (chopo), platan (plátano de sombra; pelos irritantes y alergia), vern (aliso).  — HECHO (versión 1797586230-33c1)
64. MADERA 4: avet (abeto), xiprer (ciprés; alergia al polen), savina (sabina negral, Juniperus phoenicea). HECHO (versión 1797586950-e3d2)
65. MADERA 5: lledoner (almez), robinia (falsa acacia; semillas y corteza tóxicas; madera durísima), llentiscle (lentisco). HECHO (versión 1797587485-bffb)
R14. Revisión experta de 62–65 (maderas, leñas, carbón, toxicología) → revision-14.md; aplicar; publicar; GitHub; SendUserMessage. HECHO (versión 1797587816-1825)
66. HUERTO 3a: col-brusselles (col de Bruselas), colirap (colinabo), mostassa (mostaza). HECHO (versión 1797588662-175d)
67. HUERTO 3b: creixens (berro; confusiones con umbelíferas acuáticas tóxicas y fasciola), verdolaga, endivia. HECHO (versión 1797589431-2024)
68. HUERTO 3c: card (cardo), xalota (chalota), calcot (calçot).
69. HUERTO 3d: soja (cruda tóxica), quinoa (saponinas), segol (centeno; cornezuelo).
R15. Revisión experta de 66–69 → revision-15.md; aplicar; publicar; GitHub; SendUserMessage.
70. FRUTOS SILVESTRES 1: aranyoner (endrino; amigdalina), server (serbal común), ginjoler (azufaifo).
71. FRUTOS SILVESTRES 2: murta (arrayán), groseller (grosellero rojo), nespler (níspero europeo).
R16. Revisión experta de 70–71 → revision-16.md; aplicar; publicar; GitHub; SendUserMessage final con resumen de toda la tanda.

## TANDA 5 (pedida el 18-12 a las 11:16: «Concatena cada 5 minutos otros 10 packs de plantas adicionales»)
Empieza cuando acabe la TANDA 4 (avisos cada 5 minutos desde las 12:20). Mismo método y esquemas que la TANDA 4; las silvestres comestibles y aromáticas, con el esquema medicinal/cocina de siempre (tags de uso + 'coc' si se comen; REM solo si hay remedio casero seguro); las tóxicas, con el esquema TÓXICAS (tags ['toxica'], peligro con 91 562 04 20 y 112, sin REM ni huerto). Si llegan varios avisos juntos, haz un elemento por aviso.
72. SILVESTRES 1: borratja (borraja; alcaloides pirrolizidínicos, confusión con dedalera de joven), fonoll-mari (hinojo marino), lletso (cerraja; confusión con lechetreznas y lechuga silvestre).
73. SILVESTRES 2: colitxos (colleja), vinagrella (acedera; oxalato, confusión con aro/digital), blet (bledo; nitratos).
74. AROMÁTICAS 2: coriandre (cilantro; confusión con cicuta de joven), estrago (estragón; estragol), anet (eneldo; umbelífera, confusión con cicuta).
75. MEDICINALES 6: espernallac (santolina), altea (malvavisco), saponaria (jabonera; saponinas, no por boca).
R17. Revisión experta de 72–75 → revision-17.md; aplicar; publicar; GitHub; SendUserMessage.
76. TÓXICAS 2: cicuta (Conium maculatum), aconit (acónito), didalera (dedalera).
77. TÓXICAS 3: belladona, lliri-maig (lirio de los valles), colquic (cólquico).
78. HUERTO 4: api-rave (apionabo), col-xinesa (col china / pak choi), fajol (alforfón; fagopirismo, alérgeno).
R18. Revisión experta de 76–78 (toxicología a fondo) → revision-18.md; aplicar; publicar; GitHub; SendUserMessage.
79. FRUTALES 3: alvocat (aguacate; tóxico para animales), pistatxer (pistachero; aflatoxinas), datiler (palmera datilera; picudo rojo).
80. FRUTOS SILVESTRES 3: morera, figuera-de-moro (chumbera; gloquidios, invasora), atzeroler (acerolo).
81. MADERA 6: surera (alcornoque; corcho), ailant (ailanto; invasor, savia irritante), tamariu (taray).
R19. Revisión experta de 79–81 → revision-19.md; aplicar; publicar; GitHub; SendUserMessage final con resumen de toda la tanda.
