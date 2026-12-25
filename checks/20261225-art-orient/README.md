# Сверка положения картинок со страницей книги (2026-12-25)

Владелец: «Да, проверь». Каждая картинка записи сравнивается со страницей своей книги в восьми положениях (`pipeline/art/orient.py`); спорные смотрит Codex (`pipeline/art/codex_orient.md`), решения Codex ведущий проверяет на листах «было / станет» и только потом заменяет файлы.

## Автоматическая сверка (3908 картинок)

| Итог | Картинок |
|---|---|
| `ok` | 3048 |
| `no_page` | 351 |
| `not_found` | 305 |
| `turned` | 203 |
| `timeout` | 1 |

`no_page` — книги нет в библиотеке (веб-помощник, картотека владельца) или страница не найдена; `timeout` — страница рисуется дольше 2 минут (повторится при следующем запуске).

## Codex (508 картинок: `turned` + `not_found`)

| Решение | Картинок |
|---|---|
| `ok` | 375 |
| `crop` | 97 |
| `mirror` | 25 |
| `ccw` | 6 |
| `ask` | 4 |
| `cw` | 1 |

## Заменено: 61 файлов (старые — в `.cache/art-orient/backup/`, вне git)

Повороты и отражения — все проверены глазами; вырезки — только там, где был срезан текст, захвачен чужой текст или испорчен фон. Вырезано заново со страницы при 300 dpi по рамке Codex; где страница при 300 dpi не совпала (поворот или номер страницы), взята вырезка Codex.

| Файл | Книга, с. | Исправление |
|---|---|---|
| `art/characters/gothic-countess-thomas-nemo.webp` | gothic-by-gaslight-en 54 | mirror |
| `art/items/derelict-crystal-bow.webp` | the-derelict-en 23 | mirror |
| `art/handouts/masks-australia-carlyle-papers-4.webp` | masks-of-nyarlathotep-en 504 | ccw |
| `art/handouts/masks-china-carlyle-papers-10.webp` | masks-of-nyarlathotep-en 596 | ccw |
| `art/handouts/masks-ru-campaign-expedition-11-2.webp` | masks-of-nyarlathotep-ru-players 9 | ccw |
| `art/characters/london3-thames-george-quayle.webp` | london-3-mythos-london-en 29 | mirror |
| `art/characters/kc-pregen-dorothy-lane.webp` | keepers-companion-en 211 | mirror |
| `art/characters/kc-pregen-jack-halloran.webp` | keepers-companion-en 211 | mirror |
| `art/creatures/howl-core-chimera.webp` | howl-of-the-chimeras-en 48 | mirror |
| `art/creatures/cof-liberation-abominable-mi-go.webp` | children-of-fear-en 265 | mirror |
| `art/characters/manco-angelo-caputo.webp` | cursed-idol-of-manco-capac-en 44 | mirror |
| `art/characters/manco-beat-cops.webp` | cursed-idol-of-manco-capac-en 45 | mirror |
| `art/characters/manco-henchmen.webp` | cursed-idol-of-manco-capac-en 44 | mirror |
| `art/characters/manco-irene-cooper.webp` | cursed-idol-of-manco-capac-en 44 | mirror |
| `art/characters/manco-the-firekeeper.webp` | cursed-idol-of-manco-capac-en 30 | mirror |
| `art/creatures/manco-demon-of-pacaritambo.webp` | cursed-idol-of-manco-capac-en 46 | mirror |
| `art/handouts/leningrad-handout-c-police-notes.webp` | shadows-of-leningrad-en 43 | ccw |
| `art/characters/chimney-khenk-erikson.webp` | hung-by-the-chimney-en 6 | mirror |
| `art/scenes/convicts-tol-a-option-three-foul-sorcery.webp` | convicts-tol-04-en 13 | mirror |
| `art/creatures/mm1-wild-boar.webp` | malleus-monstrorum-1-en 202 | mirror |
| `art/scenarios/wwc-cw-b-intersections.webp` | wwc-cold-war-en 172 | cw |
| `art/creatures/convicts-tol-b-standard-zombies.webp` | convicts-tol-06-en 12 | mirror |
| `art/rules/convicts-core-australia-map.webp` | convicts-cthulhu-en 7 | ccw |
| `art/creatures/tv-mythos-cold-one.webp` | temnye-veka-tri-stsenariya-ru 168 | mirror |
| `art/creatures/tv-cu-sith.webp` | temnye-veka-tri-stsenariya-ru 169 | mirror |
| `art/creatures/tv-old-one.webp` | temnye-veka-tri-stsenariya-ru 175 | mirror |
| `art/occupations/ages-monakh-monakhinya.webp` | temnye-veka-tri-stsenariya-ru 78 | mirror |
| `art/occupations/ages-palomnik.webp` | temnye-veka-tri-stsenariya-ru 79 | mirror |
| `art/occupations/ages-strazhnik.webp` | temnye-veka-tri-stsenariya-ru 66 | mirror |
| `art/occupations/ages-tselitel.webp` | temnye-veka-tri-stsenariya-ru 67 | mirror |
| `art/characters/stagefright-xander-turner.webp` | stage-fright-en 10 | mirror |
| `art/handouts/stagefright-stage-5-map.webp` | stage-fright-en 36 | ccw |
| `art/handouts/hotoe-crusader-handout-devils-simulare-summary.webp` | hotoe-book-6-handouts-en 99 | вырезка со с. 99 (физ.) при 300 dpi: 0.5051 0.2844 0.8909 0.8797 |
| `art/handouts/hotoe-zagreb-vinkovci-vinkovci-handout-3-note-from-hotel-lehrner.webp` | hotoe-book-6-handouts-en 119 | вырезка со с. 119 (физ.) при 300 dpi: 0.5071 0.1078 0.8909 0.3578 |
| `art/handouts/hotoe-zagreb-vinkovci-vinkovci-handout-4-cudoviste-stalks-vinkovci.webp` | hotoe-book-6-handouts-en 119 | вырезка со с. 119 (физ.) при 300 dpi: 0.5071 0.4172 0.8909 0.8547 |
| `art/handouts/hotoe-zagreb-vinkovci-zagreb-handout-6-tattooed-skin.webp` | hotoe-book-6-handouts-en 113 | вырезка со с. 113 (физ.) при 300 dpi: 0.1111 0.1094 0.8909 0.3453 |
| `art/handouts/highway-handout-07-van.webp` | highway-of-blood-en 103 | вырезка со с. 103 (физ.) при 300 dpi: 0.0808 0.0625 0.9192 0.5 |
| `art/handouts/highway-handout-08-motorcycle.webp` | highway-of-blood-en 103 | вырезка со с. 103 (физ.) при 300 dpi: 0.0808 0.55 0.9192 0.9297 |
| `art/handouts/redballs-papers-1-manwaring-letter.webp` | eyes-like-red-balls-en 5 | вырезка со с. 5 (физ.) при 300 dpi: 0.0626 0.0516 0.8707 0.9328 |
| `art/handouts/nezabyvay-razdatka-5-transkript.webp` | ne-zabyvay-menya-ru 12 | вырезка со с. 12 (физ.) при 300 dpi: 0.053 0.0625 0.9868 0.95 |
| `art/handouts/masks-campaign-expedition-10.webp` | masks-of-nyarlathotep-en 100 | вырезка со с. 100 (физ.) при 300 dpi: 0.184 0.073 0.852 0.671 |
| `art/handouts/masks-campaign-expedition-8.webp` | masks-of-nyarlathotep-en 99 | вырезка со с. 99 (физ.) при 300 dpi: 0.323 0.357 0.926 0.649 |
| `art/handouts/masks-england-carlyle-papers-2.webp` | masks-of-nyarlathotep-en 197 | вырезка со с. 197 (физ.) при 300 dpi: 0.065 0.504 0.507 0.925 |
| `art/items/masks-campaign-device-of-rods-wheels-and-mirrors.webp` | masks-of-nyarlathotep-en 469 | вырезка со с. 469 (физ.) при 300 dpi: 0.074 0.451 0.449 0.852 |
| `art/handouts/mansions-crooked-3-family-slain.webp` | osobnyaki-bezumiya-ru 193 | вырезка со с. 193 (физ.) при 300 dpi: 0.578 0.158 0.967 0.496 |
| `art/creatures/abom-voice-dimensional-shambler-voice.webp` | petersens-abominations-en 179 | вырезка со с. 179 (физ.) при 300 dpi: 0.345 0.566 0.625 0.892 |
| `art/handouts/masks-ru-america-carlyle-papers-1-2.webp` | masks-of-nyarlathotep-ru-players 10 | вырезка Codex (рендер 150 dpi): страница при 300 dpi не совпала по повороту или номеру |
| `art/characters/torches-arthur-hansen-sheet.webp` | little-torches-en 60 | вырезка со с. 60 (физ.) при 300 dpi: 0.025 0.018 0.975 0.999 |
| `art/characters/torches-cicero-washington-sheet.webp` | little-torches-en 56 | вырезка со с. 56 (физ.) при 300 dpi: 0.025 0.018 0.975 0.999 |
| `art/characters/torches-ian-walsh-sheet.webp` | little-torches-en 57 | вырезка со с. 57 (физ.) при 300 dpi: 0.025 0.018 0.975 0.999 |
| `art/characters/torches-morgan-starbuck-sheet.webp` | little-torches-en 58 | вырезка со с. 58 (физ.) при 300 dpi: 0.025 0.018 0.975 0.999 |
| `art/characters/torches-neda-rashbar-sheet.webp` | little-torches-en 59 | вырезка со с. 59 (физ.) при 300 dpi: 0.025 0.018 0.975 0.999 |
| `art/characters/torches-rhonda-persopoulos-sheet.webp` | little-torches-en 55 | вырезка со с. 55 (физ.) при 300 dpi: 0.025 0.018 0.975 0.999 |
| `art/handouts/pc-pandora-handout-11-unaussprechlichen-kulten.webp` | pulp-cthulhu-en 184 | вырезка со с. 246 (физ.) при 300 dpi: 0.0 0.371 0.499 0.917 |
| `art/handouts/hunt-handout-1.webp` | temnye-veka-tri-stsenariya-ru 232 | вырезка со с. 232 (физ.) при 300 dpi: 0.202 0.25 0.812 0.931 |
| `art/organizations/arkham-southside-eye-of-amara.webp` | arkham-en 153 | вырезка со с. 153 (физ.) при 300 dpi: 0.016 0.472 0.524 0.913 |
| `art/locations/arkham-arkham-138-sanders-wax-museum.webp` | arkham-en 150 | вырезка со с. 150 (физ.) при 300 dpi: 0.496 0.586 0.906 0.983 |
| `art/locations/arkham-arkham-441-bryants-apothecary.webp` | arkham-en 226 | вырезка со с. 226 (физ.) при 300 dpi: 0.482 0.514 0.947 0.925 |
| `art/characters/hotoe-london-james-beddows.webp` | hotoe-book-4-en 32 | вырезка Codex (рендер 150 dpi): страница при 300 dpi не совпала по повороту или номеру |
| `art/characters/hotoe-london-julius-smith.webp` | hotoe-book-4-en 32 | вырезка Codex (рендер 150 dpi): страница при 300 dpi не совпала по повороту или номеру |
| `art/handouts/danvich-dnevnik.webp` | hellouin-v-danviche-ru 7 | вырезка со с. 7 (физ.) при 300 dpi: 0.169 0.115 0.834 0.854 |

## Отклонено: 68 вырезок Codex

Косметика: в кадр попала линия колонтитула или чуть срезана рамка, а вырезка Codex мельче старой (рендер 150 dpi). Оставлены как есть.

- `art/handouts/hotoe-dreamlands-handout-1.webp` — crop: 0.1091 0.1812 0.3960 0.9453
- `art/handouts/hotoe-dreamlands-handout-2.webp` — crop: 0.4141 0.1625 0.8768 0.9453
- `art/handouts/hotoe-fez-handout-diary-summary.webp` — crop: 0.5051 0.1406 0.8909 0.8844
- `art/handouts/hotoe-london-handout-2.webp` — crop: 0.5051 0.3203 0.8889 0.8984
- `art/handouts/hotoe-london-handout-5.webp` — crop: 0.5111 0.1078 0.8889 0.9469
- `art/handouts/hotoe-london-handout-6.webp` — crop: 0.3111 0.1719 0.6929 0.7937
- `art/handouts/hotoe-london-telegram-2.webp` — crop: 0.1636 0.5484 0.8283 0.8922
- `art/handouts/hotoe-paris-handout-6.webp` — crop: 0.3091 0.1094 0.6929 0.9453
- `art/handouts/hotoe-paris-timetable.webp` — crop: 0.1677 0.0969 0.8364 0.9141
- `art/handouts/hotoe-crusader-handout-devils-simulare-introductory.webp` — crop: 0.1111 0.1906 0.4929 0.5656
- `art/handouts/hotoe-trieste-handout-1.webp` — crop: 0.2566 0.1625 0.7414 0.9469
- `art/handouts/hotoe-venice-handout-2.webp` — crop: 0.1111 0.1031 0.4909 0.9469
- `art/handouts/hotoe-zagreb-vinkovci-zagreb-handout-1-illuminated-manuscript.webp` — crop: 0.1111 0.1609 0.4949 0.7422
- `art/handouts/hotoe-zagreb-vinkovci-zagreb-handout-2-embroidered-carpet.webp` — crop: 0.5111 0.1609 0.8949 0.7422
- `art/handouts/hotoe-zagreb-vinkovci-zagreb-handout-7-torn-diary-page.webp` — crop: 0.1091 0.3812 0.4909 0.9297
- `art/handouts/hotoe-zagreb-vinkovci-zagreb-handout-8-whirling-sentences.webp` — crop: 0.5071 0.3812 0.8889 0.9297
- `art/handouts/hotoe-constantinople-handout-1.webp` — crop: 0.1091 0.3250 0.4909 0.6984
- `art/handouts/hotoe-constantinople-handout-3.webp` — crop: 0.5131 0.3250 0.8808 0.8562
- `art/handouts/gothic-childe-handout-4.webp` — crop: 0.0848 0.0750 0.9152 0.6672
- `art/handouts/highway-handout-10-luxury-car.webp` — crop: 0.0808 0.4938 0.9192 0.9297
- `art/handouts/waterwolf-handout-02.webp` — crop: 0.0808 0.0813 0.9475 0.9328
- `art/handouts/nezabyvay-razdatka-4-clio-messenger.webp` — crop: 0.0508 0.0672 0.9669 0.6391
- `art/handouts/masks-america-carlyle-papers-15.webp` — crop: 0.118 0.094 0.895 0.923
- `art/handouts/masks-america-carlyle-papers-9.webp` — crop: 0.467 0.092 0.944 0.558
- `art/handouts/masks-campaign-expedition-7.webp` — crop: 0.111 0.087 0.707 0.359
- `art/handouts/masks-egypt-carlyle-papers-3.webp` — crop: 0.016 0.104 0.528 0.596
- `art/handouts/mansions-corbitt-1-theodore-death.webp` — crop: 0.207 0.525 0.825 0.885
- `art/handouts/mansions-corbitt-2-obituary-and-nurse.webp` — crop: 0.262 0.349 0.830 0.905
- `art/handouts/mansions-corbitt-4-diaries-5.webp` — crop: 0.135 0.118 0.967 0.902
- `art/handouts/mansions-memphis-4-bhutan-diary.webp` — crop: 0.157 0.151 0.951 0.913
- `art/handouts/otel-pismo-zhurnalista-18-noyabrya.webp` — crop: 0.074 0.200 0.934 0.773
- `art/handouts/otel-pismo-zhurnalista-20-noyabrya.webp` — crop: 0.083 0.198 0.935 0.774
- `art/creatures/hotoe-sanguis-fill.webp` — crop: 0.507 0.139 0.881 0.479
- `art/handouts/taynik-mestnye-svodki.webp` — crop: 0.0825 0.396 0.506 0.974
- `art/handouts/masks-ru-china-carlyle-papers-5-2.webp` — crop: 0.086 0.120 0.968 0.907
- `art/handouts/pc-pandora-handout-2-box-stolen.webp` — crop: 0.109 0.091 0.898 0.503
- `art/handouts/pc-pandora-handout-6-greek-mythology.webp` — crop: 0.073 0.432 0.930 0.924
- `art/handouts/bed-1a-agnes-note.webp` — crop: 0.151 0.278 0.858 0.725
- `art/handouts/bed-1b-mounira-letter.webp` — crop: 0.078 0.037 0.964 0.941
- `art/handouts/wwc-covert-a-cadenza-handout-fredericks-report.webp` — crop: 0.116 0.405 0.865 0.916
- `art/handouts/wwc-covert-a-forcing-handout-1-stoat-file.webp` — crop: 0.114 0.164 0.865 0.906
- `art/handouts/chr-ruchey-3-plemena-indeytsev.webp` — crop: 0.073 0.090 0.453 0.790
- `art/handouts/chr-ruchey-4-mify-i-legendy.webp` — crop: 0.490 0.090 0.891 0.734
- `art/handouts/chr-dues-5-nabroski-devida.webp` — crop: 0.159 0.132 0.934 0.901
- `art/handouts/nameless-amaranthine-handout-7.webp` — crop: 0.508 0.084 0.891 0.395
- `art/handouts/nameless-space-space-1b-church-jargon.webp` — crop: 0.111 0.548 0.491 0.946
- `art/handouts/nameless-space-space-1b-continued-cast-and-crew.webp` — crop: 0.111 0.085 0.883 0.950
- `art/handouts/nameless-space-space-2-you-have-been-emptied.webp` — crop: 0.506 0.085 0.887 0.623
- `art/handouts/nameless-space-space-4-the-truth-behind-the-space-between.webp` — crop: 0.507 0.084 0.894 0.521
- `art/characters/astrid-chantal.webp` — crop p141: 0.512 0.704 0.735 0.900
- `art/characters/franklin-dakota.webp` — crop p141: 0.535 0.298 0.745 0.482
- `art/characters/luke-atkinson.webp` — crop p135: 0.104 0.597 0.473 0.903
- `art/characters/sam-marsh.webp` — crop p138: 0.742 0.692 0.983 0.898
- `art/characters/sean-wolf.webp` — crop p131: 0.488 0.147 0.842 0.462
- `art/characters/svainung-svei.webp` — crop p132: 0.198 0.552 0.541 0.891
- `art/handouts/dvt-genius-1-croswell-letter.webp` — crop: 0.075 0.095 0.855 0.814
- `art/handouts/dvt-genius-2-asylum-letter.webp` — crop: 0.230 0.128 1.000 0.848
- `art/handouts/dvt-genius-5-shine-diary.webp` — crop: 0.237 0.103 0.995 0.887
- `art/handouts/dvt-genius-5-shine-diary-2-2.webp` — crop: 0.096 0.104 0.837 0.876
- `art/handouts/dvt-ties-1-hackett-letter.webp` — crop: 0.078 0.098 0.852 0.833
- `art/handouts/moon-extra-handout-7.webp` — crop: 0.129 0.429 0.635 0.970
- `art/locations/castle-soldiers-chamber.webp` — crop: 0.065 0.093 0.959 0.567
- `art/handouts/harvest-ep1-harvest-papers-4.webp` — crop: 0.308 0.559 0.690 0.940
- `art/handouts/harvest-ep1-harvest-papers-7.webp` — crop: 0.508 0.093 0.879 0.628
- `art/items/tide-altar.webp` — crop p18: 0.110 0.518 0.508 0.910
- `art/items/tide-idol-bokruga.webp` — crop p78: 0.515 0.090 0.915 0.483
- `art/items/tide-tsilindry-kadaterona.webp` — crop p24: 0.512 0.508 0.914 0.908
- `art/handouts/idol-listovka-egipetskaya-feeriya.webp` — crop: 0.495 0.043 0.938 0.716

## Codex не решил (4) — оставлены как есть

- `art/locations/hotoe-london-doom-locomotive.webp` — ask: схема найдена на физ. с. 42, но прямоугольная вырезка захватывает текст колонок. Чистая схема есть в PDF как объект 777 0
- `art/handouts/manco-03-cursed-expedition-article.webp` — ask: на физической с. 39 низ статьи закрыт другой вырезкой, а на с. 38 и 40 полной версии нет
- `art/handouts/chr-ruchey-6-ispoved-keyda.webp` — ask: на физической с. 41 обрезаны правый край раздатки и концы строк, на с. 40 и 42 полной версии нет
- `art/locations/arkham-arkham-720-keenans-laundry.webp` — ask: на физ. с. 226 над объявлением напечатан текст соседней парикмахерской. Прямоугольная вырезка без этого текста срезает часть заголовка прачечной

## Не сделано

- `no_page` (351) и `timeout` (1) не сверены: у большинства нет книги в библиотеке; у 92 книга есть, но страница не найдена (56 — `keeper-rulebook-ru`).
