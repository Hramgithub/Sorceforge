# Ревизия базы знаний 2026-12-04

Скрипт `python tools/audit.py` (только чтение `kb/`); записей прочитано: 31993 (мест 6714, карт 672, персонажей 5760, сцен 4412). Все находки — в `findings.json` (класс, проверка, файл, id, суть, уверенность); здесь — первые 60 по каждой проверке, по книгам.

Уверенность: **high** — нарушение правила видно из данных; **medium** — вероятная ошибка, нужен взгляд; **low** — кандидат на просмотр, много законных случаев.

<!-- manual:start -->
<!-- manual:end -->

## Сводка

| Класс | Проверка | Находок | high / medium / low | Исправление |
|---|---|---:|---|---|
| **Карты** | | **322** | | |
| | Метка ведёт на несуществующую запись (`map.target_missing`) | 0 | 0 / 0 / 0 | авто: нет — нужна верная цель; но список короткий |
| | Координаты метки вне 0–100 (`map.coords`) | 0 | 0 / 0 / 0 | авто: нет — положение правится в редакторе меток (Р-160) |
| | Поле `location`/`shows` карты ведёт на несуществующую запись или не на место (`map.location_missing`) | 0 | 0 / 0 / 0 | авто: нет |
| | `location` карты — не город верхнего уровня: просмотрщик показывает карту только в разделе «Карта» города (`map.location_not_top`) | 0 | 0 / 0 / 0 | авто: да — `location` = город по цепочке `part_of`, изображаемое место — в `shows` |
| | Место, которое показывает карта (`shows`), не лежит в городе карты (`location`) (`map.location_shows`) | 0 | 0 / 0 / 0 | чтение: поправить `location` карты или `part_of` места; метки такой карты в «вне города» не повторяются |
| | Нет файла картинки карты в `app/maps/` (`map.image_missing`) | 0 | 0 / 0 / 0 | авто: нет — картинку надо вырезать из книги |
| | Карта без меток (и без пометки «меток нет» в `quality.notes`) (`map.no_spots`) | 0 | 0 / 0 / 0 | авто: нет — метки ставятся по распознаванию и глазами |
| | Разные метки одной карты ведут на одно место (не пара A/B, без `text`) (`map.dup_target`) | 43 | 0 / 5 / 38 | авто: нет — одна из меток ведёт не туда, нужна сверка по картинке |
| | Один и тот же номер дважды на карте, обе метки — на одно место, без `note` (`map.dup_label`) | 84 | 0 / 0 / 84 | авто: частично — если второй кружок на карте есть, достаточно `note` |
| | Метка карты указывает на место вне города карты (цепочка `part_of` не доходит до `location` карты) (`map.outside_city`) | 88 | 0 / 68 / 20 | авто: нет — либо `part_of` места, либо `location` карты |
| | Номер метки не совпадает с `number` записи, на которую она ведёт (`map.label_number`) | 61 | 0 / 6 / 55 | авто: нет — ошибка либо в цели, либо в `number` |
| | Место района с `number` без метки на карте района (`map.district_missing`) | 36 | 0 / 36 / 0 | авто: нет — метку надо найти на картинке; иногда место стоит не в том районе |
| | Метка карты района ведёт на место другого района (`map.other_district`) | 10 | 0 / 0 / 10 | чтение: соседние места на краю карты района законны; проверить, не стоит ли место не в том районе |
| **Группировка мест** | | **632** | | |
| | Место без `part_of`, а тип не город / корабль / город сценария (`grouping.no_part_of`) | 0 | 0 / 0 / 0 | авто: нет — родителя выбирает человек |
| | `part_of` на несуществующую запись, не на место или цикл (`grouping.bad_part_of`) | 0 | 0 / 0 / 0 | авто: нет |
| | У города больше одной области «Окрестности …» (`grouping.many_environs`) | 0 | 0 / 0 / 0 | полуавто: слить области в одну, места перевесить скриптом |
| | Место с номером прямо под городом, а номер в диапазоне района (`grouping.under_city_in_range`) | 0 | 0 / 0 / 0 | авто: да — `part_of` → район по номеру (диапазон района однозначен) |
| | Место с номером в районе, а номер — из диапазона другого района (`grouping.wrong_district`) | 0 | 0 / 0 / 0 | авто: да при однозначном диапазоне, иначе чтение |
| | Места одной книги с одинаковым `number` под одним городом (`grouping.same_number`) | 6 | 6 / 0 / 0 | чтение: двойник или опечатка номера |
| | Место прямо под городом, у которого есть районы (в гайде — вперемешку с районами или в «Прочих») (`grouping.under_city_with_districts`) | 588 | 0 / 588 / 0 | чтение: район по карте или адресу; то же место путеводителя — слить (Р-154) |
| | Район без мест (`grouping.empty_district`) | 38 | 0 / 38 / 0 | чтение: удалить район или разнести в него места |
| **Подписи мест (keeper_hint)** | | **74** | | |
| | Подпись места похожа на спойлер (тайна, улика, проверка, культ, проценты, кубы) (`hint.spoiler`) | 74 | 0 / 24 / 50 | чтение: подпись переписывается в нейтральное «что это за место», остальное — в описание |
| **Связи** | | **248** | | |
| | Симметричная связь записана в обеих карточках (`relations.sym_both`) | 6 | 6 / 0 / 0 | авто: да — оставить одну, `note_back` взять из второй |
| | Ссылка или связь записи на саму себя (`relations.self`) | 2 | 0 / 0 / 2 | авто: да — убрать |
| | В `residents` — умерший или похороненный (по словам в заметке или в описании человека) (`relations.dead_resident`) | 206 | 0 / 28 / 178 | чтение: перенос из `residents` в `refs` после проверки текста |
| | `form_of` у именованной особи (персонаж или особь сценария) — должно быть `instance_of` (`relations.form_of_instance`) | 27 | 1 / 0 / 26 | полуавто: у персонажей — замена типа; у существ книг — чтение |
| | Здание названо именем человека или с псевдонимом «Семья …» (`relations.house_named`) | 2 | 0 / 2 / 0 | чтение: новое название «Дом …», старое — в `corrections` |
| | Повтор одного id в списке записи (`refs`, `residents`, `members` и т. п.) (`relations.list_dup`) | 5 | 5 / 0 / 0 | авто: да — убрать повтор (при разных `note` — объединить) |
| **Двойники (Р-154)** | | **92** | | |
| | Записи одного вида с одинаковым названием в разных книгах (или книга + общая), без `same_as` (`twins.cross_book`) | 64 | 0 / 27 / 37 | чтение: общая запись или законное совпадение имён (Р-99) |
| | Записи одного вида с одинаковым названием внутри одной книги (`twins.same_book`) | 28 | 0 / 13 / 15 | чтение: слить или переименовать |
| **Сироты** | | **12** | | |
| | Сюжетная запись книги, на которую никто не ссылается и которая сама никуда не ссылается (`orphans.isolated`) | 4 | 0 / 0 / 4 | чтение: привязать к сцене/месту или убрать |
| | Документ, предмет или организация книги, на которые никто не ссылается (сами ссылаются только на место или людей) (`orphans.unused`) | 8 | 0 / 0 / 8 | чтение: найти сцену или шаг сценария, где его дают, и сослаться оттуда |
| **Номера мест в тексте без ссылки** | | **52** | | |
| | В описании места или сцены назван номер места того же города, а ссылки на это место нет (`text_refs.number`) | 52 | 0 / 21 / 31 | полуавто: добавить id в `refs` по номеру (числа из 3+ цифр почти всегда верны) |

## Карты

### Метка ведёт на несуществующую запись — 0

Проверка `map.target_missing`; решения: Р-120. Исправление: авто: нет — нужна верная цель; но список короткий.

Находок нет.

### Координаты метки вне 0–100 — 0

Проверка `map.coords`; решения: Р-120. Исправление: авто: нет — положение правится в редакторе меток (Р-160).

Находок нет.

### Поле `location`/`shows` карты ведёт на несуществующую запись или не на место — 0

Проверка `map.location_missing`; решения: Р-120. Исправление: авто: нет.

Находок нет.

### `location` карты — не город верхнего уровня: просмотрщик показывает карту только в разделе «Карта» города — 0

Проверка `map.location_not_top`; решения: Р-120. Исправление: авто: да — `location` = город по цепочке `part_of`, изображаемое место — в `shows`.

Находок нет.

### Место, которое показывает карта (`shows`), не лежит в городе карты (`location`) — 0

Проверка `map.location_shows`; решения: Р-120. Исправление: чтение: поправить `location` карты или `part_of` места; метки такой карты в «вне города» не повторяются.

Находок нет.

### Нет файла картинки карты в `app/maps/` — 0

Проверка `map.image_missing`; решения: Р-120. Исправление: авто: нет — картинку надо вырезать из книги.

Находок нет.

### Карта без меток (и без пометки «меток нет» в `quality.notes`) — 0

Проверка `map.no_spots`; решения: Р-120, Р-206. Исправление: авто: нет — метки ставятся по распознаванию и глазами.

Находок нет.

### Разные метки одной карты ведут на одно место (не пара A/B, без `text`) — 43

Проверка `map.dup_target`; решения: Р-120, Р-155, Р-209. Исправление: авто: нет — одна из меток ведёт не туда, нужна сверка по картинке.

По книгам: _общие — 1, chernovodnyy-ruchey-ru — 4, children-of-fear-en — 2, dveri-vo-tmu-ru — 1, gothic-by-gaslight-en — 1, hotoe-book-1-en — 1, hotoe-book-2-en — 4, hotoe-book-3-en — 5, idol-tota-ru — 1, kholodnyy-urozhay-ru — 1, lager-sanni-ru — 1, masks-of-nyarlathotep-en — 1, mts-kharkov-37-ru — 1, osobnyaki-bezumiya-ru — 2, ostrov-luchezarnoy-nadezhdy-ru — 6, otel-skaylayn-ru — 1, starter-edge-of-darkness-ru — 2, the-derelict-en — 3, tsarstvo-terrora-ru — 5

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| _общие | `kb/maps/innsmouth-smugglers-tunnels.json` | метки «D2», «D1» → одно место «Завалы с засадой» | low |
| chernovodnyy-ruchey-ru | `kb/books/chernovodnyy-ruchey-ru/maps/blackwater-karta-ferma-dzharvi.json` | метки «Пастбище для свиней», «Загон для свиней», «Выгребная яма», «Свинарник», «Хлев для коров» → одно место «Скотный двор Джарви» | low |
| chernovodnyy-ruchey-ru | `kb/books/chernovodnyy-ruchey-ru/maps/blackwater-karta-ferma-dzharvi.json` | метки «Сарай с утварью», «Бойня» → одно место «Прочие постройки фермы Джарви» | low |
| chernovodnyy-ruchey-ru | `kb/books/chernovodnyy-ruchey-ru/maps/blackwater-karta-ferma-karmodi.json` | метки «Туалет», «Фермерский дом» → одно место «Фермерский дом Кармоди» | low |
| chernovodnyy-ruchey-ru | `kb/books/chernovodnyy-ruchey-ru/maps/blackwater-karta-ferma-karmodi.json` | метки «Конюшня», «Загон для лошадей» → одно место «Конюшня Кармоди» | low |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/spirits-nalanda-university-players.json` | метки «4», «5» → одно место «Вихары 4 и 5» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/spirits-nalanda-university.json` | метки «4», «5» → одно место «Вихары 4 и 5» | medium |
| dveri-vo-tmu-ru | `kb/books/dveri-vo-tmu-ru/maps/darkness-map-3-lair.json` | метки «Горячий источник», «Шкуры и подушки» → одно место «Жилые комнаты» | low |
| gothic-by-gaslight-en | `kb/books/gothic-by-gaslight-en/maps/dreadfuls-book-club.json` | метки «THE STACKS», «LIBRARY» → одно место «Библиотека и читальный зал Книжного клуба» | low |
| hotoe-book-1-en | `kb/books/hotoe-book-1-en/maps/express-route-map.json` | метки «Constantinople», «Constantinople (Istanbul)» → одно место «Константинополь» | low |
| hotoe-book-2-en | `kb/books/hotoe-book-2-en/maps/dream-dreamlands-map-players.json` | метки «Desert of Cuppar-Nombo», «Cuppar-Nombo» → одно место «Куппар-Номбо» | low |
| hotoe-book-2-en | `kb/books/hotoe-book-2-en/maps/dream-dreamlands-map-players.json` | метки «A brief stop in Dream», «(Aira)» → одно место «Аира» | low |
| hotoe-book-2-en | `kb/books/hotoe-book-2-en/maps/dream-dreamlands-map.json` | метки «Desert of Cuppar-Nombo», «Cuppar-Nombo» → одно место «Куппар-Номбо» | low |
| hotoe-book-2-en | `kb/books/hotoe-book-2-en/maps/dream-dreamlands-map.json` | метки «A brief stop in Dream», «(Aira)» → одно место «Аира» | low |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/maps/vinkovci-belenzada-laboratory.json` | метки «6ft High Fence Topped with Barbed Wire», «To Vinkovci» → одно место «Лаборатория: стена и ворота» | low |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/maps/vinkovci-belenzada-laboratory.json` | метки «Guard House», «Bunk Room», «Gun Cabinet» → одно место «Лаборатория: караульня» | low |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/maps/vinkovci-belenzada-laboratory.json` | метки «Office», «Meeting Room», «First Floor», «Bedroom», «Living Room», «W.C.», «Second Floor» → одно место «Лаборатория: контора и квартира» | low |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/maps/vinkovci-belenzada-laboratory.json` | метки «The Kennels», «The Experiments» → одно место «Лаборатория: псарня» | low |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/maps/vinkovci-belenzada-laboratory.json` | метки «Surgical Lab», «Human Cadavers», «Ice Blocks» → одно место «Лаборатория: хирургическая» | low |
| idol-tota-ru | `kb/books/idol-tota-ru/maps/plan-lechebnitsy-arkhema.json` | метки «Палата», «Палата Артура Ормонда» → одно место «Палата Артура Ормонда» | low |
| kholodnyy-urozhay-ru | `kb/books/kholodnyy-urozhay-ru/maps/karta-regiona.json` | метки «РЕКА САМАРА», «SAMARA RIVER» → одно место «Река Самара» | medium |
| lager-sanni-ru | `kb/books/lager-sanni-ru/maps/lager-sanni.json` | метки «CLIFFS», «Обрыв», «CLIFFS» → одно место «Обрывы» | medium |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/australia-commonwealth-of-australia.json` | метки «To Hong Kong and Shanghai», «To Hong Kong» → одно место «Гонконг» | medium |
| mts-kharkov-37-ru | `kb/books/mts-kharkov-37-ru/maps/karta-stantsii.json` | метки «5Б», «7» → одно место «Зернохранилище «Сталин»» | low |
| osobnyaki-bezumiya-ru | `kb/books/osobnyaki-bezumiya-ru/maps/memphis-map-house.json` | метки «20», «Подвал» → одно место «Подвал» | low |
| osobnyaki-bezumiya-ru | `kb/books/osobnyaki-bezumiya-ru/maps/memphis-map-house.json` | метки «21», «Чердак» → одно место «Библиотека» | low |
| ostrov-luchezarnoy-nadezhdy-ru | `kb/books/ostrov-luchezarnoy-nadezhdy-ru/maps/plan-stsilly.json` | метки «1», «1», «1. Шлюпки» → одно место «Шлюпки» | low |
| ostrov-luchezarnoy-nadezhdy-ru | `kb/books/ostrov-luchezarnoy-nadezhdy-ru/maps/plan-stsilly.json` | метки «2», «2», «2», «2. Пушки» → одно место «Пушки» | low |
| ostrov-luchezarnoy-nadezhdy-ru | `kb/books/ostrov-luchezarnoy-nadezhdy-ru/maps/plan-stsilly.json` | метки «3», «3», «3. Склад оружия» → одно место «Склад оружия» | low |
| ostrov-luchezarnoy-nadezhdy-ru | `kb/books/ostrov-luchezarnoy-nadezhdy-ru/maps/plan-stsilly.json` | метки «4», «4», «4. Склад провизии» → одно место «Склад провизии» | low |
| ostrov-luchezarnoy-nadezhdy-ru | `kb/books/ostrov-luchezarnoy-nadezhdy-ru/maps/plan-stsilly.json` | метки «5», «5», «5», «5», «5. Кают компания» → одно место «Кают-компания» | low |
| ostrov-luchezarnoy-nadezhdy-ru | `kb/books/ostrov-luchezarnoy-nadezhdy-ru/maps/plan-stsilly.json` | метки «6», «6. Каюта капитана» → одно место «Каюта капитана» | low |
| otel-skaylayn-ru | `kb/books/otel-skaylayn-ru/maps/plan-podvala.json` | метки «Резервуар для выращивания», «Больничные кровати», «Инвентарь» → одно место «Помещение с резервуаром» | low |
| starter-edge-of-darkness-ru | `kb/books/starter-edge-of-darkness-ru/maps/farm-players.json` | метки «Ферма: первый этаж», «Старая ферма» → одно место «Фермерский дом» | low |
| starter-edge-of-darkness-ru | `kb/books/starter-edge-of-darkness-ru/maps/farm.json` | метки «Ферма: первый этаж», «Старая ферма» → одно место «Фермерский дом» | low |
| the-derelict-en | `kb/books/the-derelict-en/maps/groenland-tropisch-deck-plan.json` | метки «HOLD 1», «HOLD 1 LVL 1», «HOLD 1 LVL 2» → одно место «Трюм 1 «Гренланд Тропиш»» | low |
| the-derelict-en | `kb/books/the-derelict-en/maps/groenland-tropisch-deck-plan.json` | метки «HOLD 2», «HOLD 2 LVL 1», «HOLD 2 LVL 2» → одно место «Трюм 2 «Гренланд Тропиш»» | low |
| the-derelict-en | `kb/books/the-derelict-en/maps/groenland-tropisch-deck-plan.json` | метки «HOLD 3», «HOLD 3 LVL 1», «HOLD 3 LVL 2» → одно место «Трюм 3 «Гренланд Тропиш»» | low |
| tsarstvo-terrora-ru | `kb/books/tsarstvo-terrora-ru/maps/1789-fenalik-cellar.json` | метки «Логово Феналика», «Зал со статуей» → одно место «Зал со статуей» | low |
| tsarstvo-terrora-ru | `kb/books/tsarstvo-terrora-ru/maps/1789-fenalik-estate.json` | метки «16», «16», «16», «16», «16», «16», «16», «16», «16», «Комната для прислуги» → одно место «Комнаты прислуги» | low |
| tsarstvo-terrora-ru | `kb/books/tsarstvo-terrora-ru/maps/1789-fenalik-estate.json` | метки «Гардероб», «Обувная» → одно место «Гардеробные» | low |
| tsarstvo-terrora-ru | `kb/books/tsarstvo-terrora-ru/maps/1794-rigault-rooms.json` | метки «Операционный стол», «Операционная» → одно место «Операционная Риго» | low |
| tsarstvo-terrora-ru | `kb/books/tsarstvo-terrora-ru/maps/1794-zann-attic.json` | метки «Чердак Цанна», «5 этаж (чердак)» → одно место «Комната на чердаке» | low |

### Один и тот же номер дважды на карте, обе метки — на одно место, без `note` — 84

Проверка `map.dup_label`; решения: Р-120. Исправление: авто: частично — если второй кружок на карте есть, достаточно `note`.

По книгам: _общие — 10, children-of-fear-en — 7, dveri-vo-tmu-ru — 1, fears-sharp-little-needles-en — 6, hotoe-book-3-en — 2, karnaval-bezumiya-ru — 2, lechebnitsa-ru — 1, masks-of-nyarlathotep-en — 25, nameless-horrors-en — 1, ograblenie-po-arkhemski-ru — 1, osobnyaki-bezumiya-ru — 6, pogonya-v-poezde-ru — 1, pulp-cthulhu-en — 4, secrets-of-the-kremlin-en — 4, shadows-of-leningrad-en — 1, ten-nad-providensom-ru — 4, the-derelict-en — 5, tsarstvo-terrora-ru — 3

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| _общие | `kb/maps/innsmouth-outskirts.json` | «1002» ×10 → «Удалённые фермерские дома» | low |
| _общие | `kb/maps/innsmouth-outskirts.json` | «1003» ×7 → «Фермерские дома» | low |
| _общие | `kb/maps/innsmouth-plan.json` | «106» ×4 → «Разные руины» | low |
| _общие | `kb/maps/innsmouth-plan.json` | «505» ×9 → «Заброшенные склады» | low |
| _общие | `kb/maps/innsmouth-plan.json` | «507» ×3 → «Рыбоупаковочные цеха» | low |
| _общие | `kb/maps/innsmouth-plan.json` | «802» ×22 → «Кирпичные и каменные склады» | low |
| _общие | `kb/maps/innsmouth-plan.json` | «901» ×6 → «Старые причалы» | low |
| _общие | `kb/maps/innsmouth-plan.json` | «903» ×4 → «Рыбацкие хижины» | low |
| _общие | `kb/maps/innsmouth-reef.json` | «C» ×2 → «Пещеры с барельефами» | low |
| _общие | `kb/maps/innsmouth-reef.json` | «B» ×2 → «Пещеры с глифами Р’льеха» | low |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/spirits-nalanda-university-players.json` | «S» ×2 → «Святилища» | low |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/spirits-nalanda-university-players.json` | «A» ×4 → «Нераскопанные холмы» | low |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/spirits-nalanda-university-players.json` | «B» ×2 → «Контуры вихар» | low |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/spirits-nalanda-university.json` | «S» ×2 → «Святилища» | low |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/spirits-nalanda-university.json` | «A» ×4 → «Нераскопанные холмы» | low |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/spirits-nalanda-university.json` | «B» ×2 → «Контуры вихар» | low |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/spirits-sitala-devi-mandir.json` | «7» ×2 → «Брошенные жилища» | low |
| dveri-vo-tmu-ru | `kb/books/dveri-vo-tmu-ru/maps/darkness-map-2-catacombs.json` | «5» ×3 → «Пристанища выродков» | low |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/maps/phlebotomy-ferguson-clinic.json` | «12» ×2 → «Задняя терраса/крыльцо» | low |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/maps/phlebotomy-ferguson-clinic.json` | «27» ×2 → «Открытые пространства над нижним этажом» | low |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/maps/waiting-new-life-clinic.json` | «1» ×8 → «Палаты пациентов» | low |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/maps/walter-whispering-willow.json` | «L» ×2 → «Прачечная» | low |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/maps/walter-whispering-willow.json` | «V» ×2 → «Комната ожидания для посетителей» | low |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/maps/walter-whispering-willow.json` | «A» ×2 → «Архив» | low |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/maps/venice-venice-1923-players.json` | «Canal Grande» ×3 → «Большой канал» | low |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/maps/venice-venice-1923.json` | «Canal Grande» ×3 → «Большой канал» | low |
| karnaval-bezumiya-ru | `kb/books/karnaval-bezumiya-ru/maps/karta-igrokov.json` | «29» ×3 → «Портативные туалеты» | low |
| karnaval-bezumiya-ru | `kb/books/karnaval-bezumiya-ru/maps/karta-khranitelya.json` | «29» ×3 → «Портативные туалеты» | low |
| lechebnitsa-ru | `kb/books/lechebnitsa-ru/maps/plan-lechebnitsy.json` | «Комнаты пациентов» ×2 → «Больничное крыло» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/china-ho-fang-mansion.json` | «8» ×3 → «Гостевые комнаты особняка Хо Фана» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/china-ho-fang-mansion.json` | «13» ×13 → «Спальни особняка Хо Фана» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/china-ho-fang-mansion.json` | «14» ×5 → «Кладовые особняка Хо Фана» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/china-ho-fang-warehouse.json` | «4» ×2 → «Туалет склада Хо Фана» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/china-ho-fang-warehouse.json` | «1» ×4 → «Кабинеты склада Хо Фана» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/egypt-tunnels-below.json` | «B» ×2 → «Вход «B»» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/egypt-tunnels-below.json` | «C» ×2 → «Вход «C»» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/egypt-tunnels-below.json` | «D» ×2 → «Вход «D»» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-blue-pyramid-club.json` | «1» ×2 → «Лифт» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-blue-pyramid-club.json` | «5» ×2 → «Лестница» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-limehouse.json` | «S» ×14 → «Железнодорожные станции у Лаймхауса» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-misr-house.json` | «2» ×8 → «Спальни» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-misr-house.json` | «1» ×8 → «Ванные» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-misr-house.json` | «3» ×3 → «Кладовые» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-misr-house.json` | «7» ×6 → «Уборные» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-misr-house.json` | «17» ×9 → «Комнаты слуг» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-misr-house.json` | «16» ×10 → «Темница Миср-хауса» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-penhew-foundation.json` | «4» ×2 → «Библиотека Фонда» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-penhew-foundation.json` | «7» ×3 → «Кабинеты служащих» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-penhew-foundation.json` | «11» ×2 → «Комнаты приезжих учёных» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-penhew-foundation.json` | «15» ×4 → «Картотеки» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-penhew-foundation.json` | «17» ×2 → «Смотровые» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-plum-castle.json` | «23» ×8 → «Камеры темницы» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/england-shipley-house.json` | «2» ×3 → «Спальни дома Шипли» | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/maps/peru-ruins.json` | «8» ×2 → «Трупная яма» | low |
| nameless-horrors-en | `kb/books/nameless-horrors-en/maps/celebrity-retreat.json` | «Emptying Suites» ×2 → «Комнаты Опустошения Ретрита» | low |
| ograblenie-po-arkhemski-ru | `kb/books/ograblenie-po-arkhemski-ru/maps/osobnyak-martinesa-2-etazh.json` | «Гостевая спальня» ×2 → «Гостевые спальни» | low |
| osobnyaki-bezumiya-ru | `kb/books/osobnyaki-bezumiya-ru/maps/code-map-estate.json` | «3» ×2 → «Автомобили» | low |
| osobnyaki-bezumiya-ru | `kb/books/osobnyaki-bezumiya-ru/maps/code-map-house.json` | «7» ×3 → «Лестница для слуг» | low |
| osobnyaki-bezumiya-ru | `kb/books/osobnyaki-bezumiya-ru/maps/code-map-house.json` | «16» ×2 → «Место отдыха» | low |
| osobnyaki-bezumiya-ru | `kb/books/osobnyaki-bezumiya-ru/maps/code-map-house.json` | «15» ×2 → «Ванные» | low |
| … | | ещё 24 — в `findings.json` | |

### Метка карты указывает на место вне города карты (цепочка `part_of` не доходит до `location` карты) — 88

Проверка `map.outside_city`; решения: Р-120, Р-209. Исправление: авто: нет — либо `part_of` места, либо `location` карты.

По книгам: children-of-fear-en — 52, convicts-cthulhu-en — 3, convicts-tol-02-en — 3, griby-s-yuggota-ru — 1, hotoe-book-2-en — 12, hotoe-book-3-en — 4, lokhmotya-korolya-ru — 6, masks-of-nyarlathotep-en — 3, petersens-abominations-en — 1, the-derelict-en — 2, treasure-for-the-watcher-en — 1

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| children-of-fear-en | `kb/books/children-of-fear-en/maps/bones-northern-india-and-the-himalayas-1924.json` | метка «Route: Peshawar to Rajgir» → «Великий колёсный путь» (children-of-fear-en/location/song-grand-trunk-road); город записи — Центральная Азия, Тибетское нагорье и Северная Индия, город карты — Северная Индия и Гималаи | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/campaign-central-asia-1923-players.json` | метка «TAKLA MAKAN» → «Пустыня Такла-Макан» (children-of-fear-en/location/song-taklamakan-desert); город записи — Таримская впадина, город карты — Центральная Азия, Тибетское нагорье и Северная Индия | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/campaign-central-asia-1923-players.json` | метка «Pasighat» → «Пасигхат» (children-of-fear-en/location/heart-pasighat); город записи — Ассам, город карты — Центральная Азия, Тибетское нагорье и Северная Индия | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/campaign-central-asia-1923.json` | метка «TAKLA MAKAN» → «Пустыня Такла-Макан» (children-of-fear-en/location/song-taklamakan-desert); город записи — Таримская впадина, город карты — Центральная Азия, Тибетское нагорье и Северная Индия | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/campaign-central-asia-1923.json` | метка «Danakosha Lake» → «Озеро Данакоша» (children-of-fear-en/location/heart-danakosha-lake); город записи — Ассам, город карты — Центральная Азия, Тибетское нагорье и Северная Индия | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/campaign-central-asia-1923.json` | метка «Pasighat» → «Пасигхат» (children-of-fear-en/location/heart-pasighat); город записи — Ассам, город карты — Центральная Азия, Тибетское нагорье и Северная Индия | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/feast-northern-india-and-the-tibetan-plateau-1924-players.json` | метка «5» → «Монастырь Гумбум» (children-of-fear-en/location/gates-kumbum-monastery); город записи — Коридор Ганьсу, город карты — Тибет | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/feast-northern-india-and-the-tibetan-plateau-1924-players.json` | метка «8» → «Монастырь Дзогчен» (children-of-fear-en/location/feast-dzogchen-monastery); город записи — Кам, город карты — Тибет | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/feast-northern-india-and-the-tibetan-plateau-1924-players.json` | метка «Powo Dzong» → «Пово-дзонг» (children-of-fear-en/location/liberation-powo-dzong); город записи — Пемакё, город карты — Тибет | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/feast-northern-india-and-the-tibetan-plateau-1924-players.json` | метка «Tankar» → «Танкар» (children-of-fear-en/location/gates-tankar); город записи — Коридор Ганьсу, город карты — Тибет | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/feast-northern-india-and-the-tibetan-plateau-1924.json` | метка «5» → «Монастырь Гумбум» (children-of-fear-en/location/gates-kumbum-monastery); город записи — Коридор Ганьсу, город карты — Тибет | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/feast-northern-india-and-the-tibetan-plateau-1924.json` | метка «8» → «Монастырь Дзогчен» (children-of-fear-en/location/feast-dzogchen-monastery); город записи — Кам, город карты — Тибет | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/feast-northern-india-and-the-tibetan-plateau-1924.json` | метка «Powo Dzong» → «Пово-дзонг» (children-of-fear-en/location/liberation-powo-dzong); город записи — Пемакё, город карты — Тибет | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/feast-northern-india-and-the-tibetan-plateau-1924.json` | метка «Tankar» → «Танкар» (children-of-fear-en/location/gates-tankar); город записи — Коридор Ганьсу, город карты — Тибет | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «GYALA» → «Гьяла» (children-of-fear-en/location/liberation-gyala); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «PEMAKOCHUNG» → «Монастырь Пемакочунг» (children-of-fear-en/location/liberation-pemakochung); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «Gyala Pelri 23,460 ft» → «Гьяла-Пелри» (children-of-fear-en/location/liberation-gyala-pelri); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «Namche Barwa 25,445 ft» → «Намче-Барва» (children-of-fear-en/location/liberation-namche-barwa); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «Gyala Pelri (inset)» → «Гьяла-Пелри» (children-of-fear-en/location/liberation-gyala-pelri); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «Su La Pass» → «Перевал Су-Ла» (children-of-fear-en/location/liberation-su-la); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «GANDE» → «Ганде» (children-of-fear-en/location/liberation-gande); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «GYALA (inset)» → «Гьяла» (children-of-fear-en/location/liberation-gyala); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «TUMBATSE» → «Тумбаце» (children-of-fear-en/location/liberation-tumbatse); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «PEMAKOCHUNG (inset)» → «Монастырь Пемакочунг» (children-of-fear-en/location/liberation-pemakochung); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «Namche Barwa (inset)» → «Намче-Барва» (children-of-fear-en/location/liberation-namche-barwa); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «Nyima La Pass» → «Перевал Ньима-Ла» (children-of-fear-en/location/liberation-nyima-la); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «Valley of the White Ape» → «Долина Белой Обезьяны» (children-of-fear-en/location/liberation-valley-of-the-white-ape); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «PE» → «Пе» (children-of-fear-en/location/liberation-pe); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «Doshong La Pass» → «Перевал Дошунг-Ла» (children-of-fear-en/location/liberation-doshung-la); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories-players.json` | метка «METOK» → «Меток» (children-of-fear-en/location/liberation-metok); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «GYALA» → «Гьяла» (children-of-fear-en/location/liberation-gyala); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «PEMAKOCHUNG» → «Монастырь Пемакочунг» (children-of-fear-en/location/liberation-pemakochung); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «Gyala Pelri 23,460 ft» → «Гьяла-Пелри» (children-of-fear-en/location/liberation-gyala-pelri); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «Namche Barwa 25,445 ft» → «Намче-Барва» (children-of-fear-en/location/liberation-namche-barwa); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «Gyala Pelri (inset)» → «Гьяла-Пелри» (children-of-fear-en/location/liberation-gyala-pelri); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «Su La Pass» → «Перевал Су-Ла» (children-of-fear-en/location/liberation-su-la); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «GANDE» → «Ганде» (children-of-fear-en/location/liberation-gande); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «GYALA (inset)» → «Гьяла» (children-of-fear-en/location/liberation-gyala); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «TUMBATSE» → «Тумбаце» (children-of-fear-en/location/liberation-tumbatse); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «PEMAKOCHUNG (inset)» → «Монастырь Пемакочунг» (children-of-fear-en/location/liberation-pemakochung); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «Namche Barwa (inset)» → «Намче-Барва» (children-of-fear-en/location/liberation-namche-barwa); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «Nyima La Pass» → «Перевал Ньима-Ла» (children-of-fear-en/location/liberation-nyima-la); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «Valley of the White Ape» → «Долина Белой Обезьяны» (children-of-fear-en/location/liberation-valley-of-the-white-ape); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «PE» → «Пе» (children-of-fear-en/location/liberation-pe); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «Doshong La Pass» → «Перевал Дошунг-Ла» (children-of-fear-en/location/liberation-doshung-la); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/heart-assam-and-surrounding-territories.json` | метка «METOK» → «Меток» (children-of-fear-en/location/liberation-metok); город записи — Пемакё, город карты — Ассам | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/song-mountain-passes-players.json` | метка «Andan Dheri» → «Ступа Андан-Дхери» (children-of-fear-en/location/song-andan-dheri-stupa); город записи — Чакдара, город карты — Горные перевалы | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/song-mountain-passes-players.json` | метка «Khyber Pass» → «Хайберский проход» (children-of-fear-en/location/song-khyber-pass); город записи — Пешавар, город карты — Горные перевалы | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/song-mountain-passes.json` | метка «Andan Dheri» → «Ступа Андан-Дхери» (children-of-fear-en/location/song-andan-dheri-stupa); город записи — Чакдара, город карты — Горные перевалы | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/song-mountain-passes.json` | метка «Khyber Pass» → «Хайберский проход» (children-of-fear-en/location/song-khyber-pass); город записи — Пешавар, город карты — Горные перевалы | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/song-mountain-passes.json` | метка «NORTHERN SILK ROAD» → «Северный Шёлковый путь» (children-of-fear-en/location/song-northern-silk-road); город записи — Таримская впадина, город карты — Горные перевалы | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/maps/song-mountain-passes.json` | метка «SOUTHERN SILK ROAD» → «Южный Шёлковый путь» (children-of-fear-en/location/song-southern-silk-road); город записи — Таримская впадина, город карты — Горные перевалы | medium |
| convicts-cthulhu-en | `kb/books/convicts-cthulhu-en/maps/new-south-wales-1802.json` | метка «1» → «Элизабет-Фарм (поместье Макартура)» (convicts-cthulhu-en/location/elizabeth-farm); город записи — Парраматта, город карты — Сидней | medium |
| convicts-cthulhu-en | `kb/books/convicts-cthulhu-en/maps/new-south-wales-1802.json` | метка «2» → «Ферма Верье» (convicts-cthulhu-en/location/verrier-farm); город записи — Парраматта, город карты — Сидней | medium |
| convicts-cthulhu-en | `kb/books/convicts-cthulhu-en/maps/new-south-wales-1802.json` | метка «3» → «Ферма Кушингов» (convicts-cthulhu-en/location/cushing-farm); город записи — Парраматта, город карты — Сидней | medium |
| convicts-tol-02-en | `kb/books/convicts-tol-02-en/maps/french-exploration-in-australia.json` | метка «Botany Bay — January, 1788» → «Ботани-Бей» (convicts-cthulhu-en/location/botany-bay); город записи — Сидней, город карты — Новая Голландия (Австралия) | medium |
| convicts-tol-02-en | `kb/books/convicts-tol-02-en/maps/french-exploration-in-australia.json` | метка «Recherche Bay — April, 1792 & January, 1793» → «Бухта Решерш» (convicts-tol-02-en/location/recherche-bay); город записи — Земля Ван-Димена, город карты — Новая Голландия (Австралия) | medium |
| convicts-tol-02-en | `kb/books/convicts-tol-02-en/maps/french-exploration-in-australia.json` | метка «Hobart Town» → «Хобарт-Таун» (convicts-cthulhu-en/location/hobart-town); город записи — Земля Ван-Димена, город карты — Новая Голландия (Австралия) | medium |
| griby-s-yuggota-ru | `kb/books/griby-s-yuggota-ru/maps/moon-peru.json` | метка «Lake Titicaca» → «Озеро Титикака» (coc:location:lake-titicaca); город записи — Пуно, город карты — Лима | medium |
| hotoe-book-2-en | `kb/books/hotoe-book-2-en/maps/dream-dreamlands-map-players.json` | метка «River Skai» → «Река Скай» (hotoe-book-2-en/location/dream-river-skai); город записи — Ултар, город карты — Экспресс Страны грёз | low |
| … | | ещё 28 — в `findings.json` | |

### Номер метки не совпадает с `number` записи, на которую она ведёт — 61

Проверка `map.label_number`; решения: Р-206, Р-209. Исправление: авто: нет — ошибка либо в цели, либо в `number`.

По книгам: arkham-guide-hort-ru — 11, bless-the-beast-and-children-ru — 10, fogbound-en — 3, hotoe-book-2-en — 5, sny-o-yaponii-ru — 22, starter-dead-mans-stomp-ru — 9, tsarstvo-terrora-ru — 1

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| arkham-guide-hort-ru | `kb/books/arkham-guide-hort-ru/maps/environs.json` | метка «1002» → «Пещера Змеиное логово» с number «OS116» (место другой книги: у карты может быть своя нумерация) | low |
| arkham-guide-hort-ru | `kb/books/arkham-guide-hort-ru/maps/environs.json` | метка «1003» → «Старый особняк Картеров» с number «OS115» (место другой книги: у карты может быть своя нумерация) | low |
| arkham-guide-hort-ru | `kb/books/arkham-guide-hort-ru/maps/environs.json` | метка «1004» → «Спортивное поле Мискатоникского университета» с number «OS110» (место другой книги: у карты может быть своя нумерация) | low |
| arkham-guide-hort-ru | `kb/books/arkham-guide-hort-ru/maps/environs.json` | метка «1005» → «Городская свалка» с number «OS102» (место другой книги: у карты может быть своя нумерация) | low |
| arkham-guide-hort-ru | `kb/books/arkham-guide-hort-ru/maps/environs.json` | метка «1007» → «Медоу-Хилл» с number «OS105» (место другой книги: у карты может быть своя нумерация) | low |
| arkham-guide-hort-ru | `kb/books/arkham-guide-hort-ru/maps/environs.json` | метка «1008» → «Кларкс-Корнерс» с number «OS113» (место другой книги: у карты может быть своя нумерация) | low |
| arkham-guide-hort-ru | `kb/books/arkham-guide-hort-ru/maps/environs.json` | метка «1009» → «Дом Гуди Фаулер» с number «OS117» (место другой книги: у карты может быть своя нумерация) | low |
| arkham-guide-hort-ru | `kb/books/arkham-guide-hort-ru/maps/environs.json` | метка «1010» → «Испепелённая пустошь» с number «OS112» (место другой книги: у карты может быть своя нумерация) | low |
| arkham-guide-hort-ru | `kb/books/arkham-guide-hort-ru/maps/environs.json` | метка «1012» → «Поместье Кроуниншилд» с number «OS114» (место другой книги: у карты может быть своя нумерация) | low |
| arkham-guide-hort-ru | `kb/books/arkham-guide-hort-ru/maps/environs.json` | метка «1013» → «Аркхэмский аэродром» с number «OS118» (место другой книги: у карты может быть своя нумерация) | low |
| arkham-guide-hort-ru | `kb/books/arkham-guide-hort-ru/maps/environs.json` | метка «1015» → «Придорожная закусочная Феннера» с number «OS108» (место другой книги: у карты может быть своя нумерация) | low |
| bless-the-beast-and-children-ru | `kb/books/bless-the-beast-and-children-ru/maps/karta-arkhema.json` | метка «4» → «Редакция «Аркхэм газетт»» с number «110» | medium |
| bless-the-beast-and-children-ru | `kb/books/bless-the-beast-and-children-ru/maps/karta-arkhema.json` | метка «1» → «Полицейский участок Аркхэма» с number «228» (место другой книги: у карты может быть своя нумерация) | low |
| bless-the-beast-and-children-ru | `kb/books/bless-the-beast-and-children-ru/maps/karta-arkhema.json` | метка «2» → «Отель «Мискатоник»» с number «634» (место другой книги: у карты может быть своя нумерация) | low |
| bless-the-beast-and-children-ru | `kb/books/bless-the-beast-and-children-ru/maps/karta-arkhema.json` | метка «3» → «Редакция «Аркхэм Адвертайзер»» с number «131» (место другой книги: у карты может быть своя нумерация) | low |
| bless-the-beast-and-children-ru | `kb/books/bless-the-beast-and-children-ru/maps/karta-arkhema.json` | метка «6» → «Тауэр-билдинг» с number «119» (место другой книги: у карты может быть своя нумерация) | low |
| bless-the-beast-and-children-ru | `kb/books/bless-the-beast-and-children-ru/maps/karta-arkhema.json` | метка «7» → «Первая пресвитерианская церковь» с number «817» (место другой книги: у карты может быть своя нумерация) | low |
| bless-the-beast-and-children-ru | `kb/books/bless-the-beast-and-children-ru/maps/karta-arkhema.json` | метка «8» → «Аркхэмская молочная» с number «405» (место другой книги: у карты может быть своя нумерация) | low |
| bless-the-beast-and-children-ru | `kb/books/bless-the-beast-and-children-ru/maps/karta-arkhema.json` | метка «9» → «Управление аркхэмского трамвая» с number «224» (место другой книги: у карты может быть своя нумерация) | low |
| bless-the-beast-and-children-ru | `kb/books/bless-the-beast-and-children-ru/maps/karta-arkhema.json` | метка «10» → «Таксомоторная компания «Аркхэм кэб»» с number «236» (место другой книги: у карты может быть своя нумерация) | low |
| bless-the-beast-and-children-ru | `kb/books/bless-the-beast-and-children-ru/maps/karta-arkhema.json` | метка «11» → «Клуб «Мискатоник»» с number «804» (место другой книги: у карты может быть своя нумерация) | low |
| fogbound-en | `kb/books/fogbound-en/maps/porthollow-player-map.json` | метка «4» → «Сувенирная лавка» с number «5» | medium |
| fogbound-en | `kb/books/fogbound-en/maps/porthollow-player-map.json` | метка «5» → «Причалы» с number «6» | medium |
| fogbound-en | `kb/books/fogbound-en/maps/porthollow-player-map.json` | метка «6» → «Часовня Святого Андрея» с number «7» | medium |
| hotoe-book-2-en | `kb/books/hotoe-book-2-en/maps/fez-gaslight-london-players.json` | метка «3» → «Дом Парламента» с number «42» (место другой книги: у карты может быть своя нумерация) | low |
| hotoe-book-2-en | `kb/books/hotoe-book-2-en/maps/fez-gaslight-london-players.json` | метка «4» → «Британский музей» с number «7» (место другой книги: у карты может быть своя нумерация) | low |
| hotoe-book-2-en | `kb/books/hotoe-book-2-en/maps/london-city-1923-players.json` | метка «2» → «Дом Парламента» с number «42» (место другой книги: у карты может быть своя нумерация) | low |
| hotoe-book-2-en | `kb/books/hotoe-book-2-en/maps/london-city-1923-players.json` | метка «3» → «Британский музей» с number «7» (место другой книги: у карты может быть своя нумерация) | low |
| hotoe-book-2-en | `kb/books/hotoe-book-2-en/maps/london-city-1923.json` | метка «3» → «Дом Парламента» с number «42» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «1» → «Дом ветеранов долины Мискатоника» с number «601» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «2» → «Юго-западная трансформаторная подстанция» с number «602» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «3» → «Аркхэмская государственная средняя школа» с number «603» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «5» → «Мискатоникская атлетическая ассоциация» с number «605» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «6» → «Джонатан-Эдвардс-холл» с number «609» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «7» → «Спортивный комплекс Акстона» с number «611» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «8» → «Медицинский колледж» с number «624» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «10» → «Университетская прачечная и паровая станция» с number «625» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «12» → «Научный корпус» с number «612» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «13» → «Научный флигель Чарльза Тайнера» с number «613» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «14» → «Мемориальная колокольня Копли» с number «615» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «15» → «Мемориальный корпус Роберта Картера» с number «614» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «16» → «Лужайка со статуей» с number «616» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «17» → «Джордж-Локсли-холл» с number «618» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «18» → «Западное общежитие» с number «617» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «19» → «Восточное общежитие» с number «620» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «21» → «Дерби-холл» с number «621» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «22» → «Дом президента университета» с number «622» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «23» → «Библиотека Орна» с number «623» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «25» → «Административный корпус Хойта» с number «629» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «27» → «Общество предотвращения жестокого обращения с животными» с number «635» (место другой книги: у карты может быть своя нумерация) | low |
| sny-o-yaponii-ru | `kb/books/sny-o-yaponii-ru/maps/miskatonic-campus.json` | метка «28» → «Женская гостиница Гарриет Ботсфорд» с number «637» (место другой книги: у карты может быть своя нумерация) | low |
| starter-dead-mans-stomp-ru | `kb/books/starter-dead-mans-stomp-ru/maps/harlem-players.json` | метка «4» → ««Смоллс Парадайз»» с number «5» | medium |
| starter-dead-mans-stomp-ru | `kb/books/starter-dead-mans-stomp-ru/maps/harlem-players.json` | метка «5» → «Гарлемская больница» с number «28» (место другой книги: у карты может быть своя нумерация) | low |
| starter-dead-mans-stomp-ru | `kb/books/starter-dead-mans-stomp-ru/maps/harlem-players.json` | метка «6» → «Нью-Йоркская публичная библиотека (гарлемский филиал на 135-й улице)» с number «13» (место другой книги: у карты может быть своя нумерация) | low |
| starter-dead-mans-stomp-ru | `kb/books/starter-dead-mans-stomp-ru/maps/harlem-players.json` | метка «7» → «Колумбийский университет» с number «20» (место другой книги: у карты может быть своя нумерация) | low |
| starter-dead-mans-stomp-ru | `kb/books/starter-dead-mans-stomp-ru/maps/harlem-players.json` | метка «8» → «Собор Святого Иоанна Богослова» с number «26» (место другой книги: у карты может быть своя нумерация) | low |
| starter-dead-mans-stomp-ru | `kb/books/starter-dead-mans-stomp-ru/maps/harlem.json` | метка «6» → «Гарлемская больница» с number «28» (место другой книги: у карты может быть своя нумерация) | low |
| starter-dead-mans-stomp-ru | `kb/books/starter-dead-mans-stomp-ru/maps/harlem.json` | метка «8» → «Нью-Йоркская публичная библиотека (гарлемский филиал на 135-й улице)» с number «13» (место другой книги: у карты может быть своя нумерация) | low |
| starter-dead-mans-stomp-ru | `kb/books/starter-dead-mans-stomp-ru/maps/harlem.json` | метка «9» → «Колумбийский университет» с number «20» (место другой книги: у карты может быть своя нумерация) | low |
| starter-dead-mans-stomp-ru | `kb/books/starter-dead-mans-stomp-ru/maps/harlem.json` | метка «10» → «Собор Святого Иоанна Богослова» с number «26» (место другой книги: у карты может быть своя нумерация) | low |
| … | | ещё 1 — в `findings.json` | |

### Место района с `number` без метки на карте района — 36

Проверка `map.district_missing`; решения: Р-209. Исправление: авто: нет — метку надо найти на картинке; иногда место стоит не в том районе.

По книгам: _общие — 1, new-tales-miskatonic-valley-2e-en — 28, secrets-of-the-kremlin-en — 5, starter-dead-mans-stomp-ru — 2

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| _общие | `kb/maps/innsmouth-new-town-square.json` | «Топливная лавка Иннсмута» (712) — в районе «Современный торговый район», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Аптека «Уэллхелс»» (701) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Велосипедный магазин «Кампус»» (702) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Цветы Олмена» (703-A) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Парикмахерская «Колледж»» (703-B) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Похоронное бюро Мелера» (704) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Старое аркхэмское кладбище» (705) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Баня «Саутсайд»» (706) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Церковь Бейфрайарс» (707) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Закусочная «Юниверсити спа»» (708) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Гараж Мискатоникского университета» (709) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Отель «Льюистон-хаус»» (710) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Первая баптистская церковь Аркхэма» (711) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Школа позитивного мышления» (712) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Меблированные комнаты Смита» (713) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Католическая церковь Святого Михаила» (714) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Пекарня Хогана» (716) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Спортзал «Саутсайд»» (717) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Аркхэмская академия для слепых» (718) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Храм надежды» (719) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Прачечная Кинана» (720) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Кафе-мороженое «Коббс»» (721) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Новоанглийская школа бухгалтерии» (722) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Ведьмин дом» (723) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Юношеская христианская ассоциация (YMCA)» (724) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Проход Орна» (725) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Театр «Империал»» (726) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Трансформаторная подстанция Френч-Хилла» (727) — в районе «Френч-Хилл», метки на карте района нет | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | «Христианская ассоциация молодых женщин (YWCA)» (728) — в районе «Френч-Хилл», метки на карте района нет | medium |
| secrets-of-the-kremlin-en | `kb/books/secrets-of-the-kremlin-en/maps/kremlin-plan.json` | «Темница 1» (1) — в районе «Кремль», метки на карте района нет | medium |
| secrets-of-the-kremlin-en | `kb/books/secrets-of-the-kremlin-en/maps/kremlin-plan.json` | «Темница 2» (2) — в районе «Кремль», метки на карте района нет | medium |
| secrets-of-the-kremlin-en | `kb/books/secrets-of-the-kremlin-en/maps/kremlin-plan.json` | «Темница 3» (3) — в районе «Кремль», метки на карте района нет | medium |
| secrets-of-the-kremlin-en | `kb/books/secrets-of-the-kremlin-en/maps/kremlin-plan.json` | «Темница 4» (4) — в районе «Кремль», метки на карте района нет | medium |
| secrets-of-the-kremlin-en | `kb/books/secrets-of-the-kremlin-en/maps/kremlin-plan.json` | «Темница 5 — Библиотека Ивана Грозного» (5) — в районе «Кремль», метки на карте района нет | medium |
| starter-dead-mans-stomp-ru | `kb/books/starter-dead-mans-stomp-ru/maps/harlem-players.json` | «Старый гараж» (4) — в районе «Гарлем», метки на карте района нет | medium |
| starter-dead-mans-stomp-ru | `kb/books/starter-dead-mans-stomp-ru/maps/harlem-players.json` | «Комната Лироя Тёрнера» (7) — в районе «Гарлем», метки на карте района нет | medium |

### Метка карты района ведёт на место другого района — 10

Проверка `map.other_district`; решения: Р-209. Исправление: чтение: соседние места на краю карты района законны; проверить, не стоит ли место не в том районе.

По книгам: _общие — 7, new-tales-miskatonic-valley-2e-en — 1, petersens-abominations-en — 2

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| _общие | `kb/maps/innsmouth-new-church-green.json` | метка «105» → «Руины с тоннелем» из района «Трущобы Северного побережья» | low |
| _общие | `kb/maps/innsmouth-new-church-green.json` | метка «103» → «Старая методистская епископальная церковь Эсбери» из района «Трущобы Северного побережья» | low |
| _общие | `kb/maps/innsmouth-new-church-green.json` | метка «501» → «Аффинажная компания Марша» из района «Прибрежная промышленная зона и торговые районы» | low |
| _общие | `kb/maps/innsmouth-new-town-square.json` | метка «503» → «Пожарная часть» из района «Прибрежная промышленная зона и торговые районы» | low |
| _общие | `kb/maps/innsmouth-new-town-square.json` | метка «605» → ««Сад» (бар и гриль)» из района «Южный жилой район» | low |
| _общие | `kb/maps/innsmouth-new-town-square.json` | метка «К 506» → «Опасный мост» из района «Прибрежная промышленная зона и торговые районы» | low |
| _общие | `kb/maps/innsmouth-new-town-square.json` | метка «К 604» → «Сквер на Элиот-стрит» из района «Южный жилой район» | low |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/maps/youth-arkham-locations.json` | метка «Washburne’s Delinquency» → «Разбитые витрины на Ист-Мейн-стрит» из района «Ривертаун» | low |
| petersens-abominations-en | `kb/books/petersens-abominations-en/maps/pleasant-grove.json` | метка «PLEASANT HILLS» → «Плезант-Хиллз» из района «Балч-Спрингс» | low |
| petersens-abominations-en | `kb/books/petersens-abominations-en/maps/pleasant-grove.json` | метка «REYES CALLEJEROS» → «Плезант-Хиллз» из района «Балч-Спрингс» | low |

## Группировка мест

### Место без `part_of`, а тип не город / корабль / город сценария — 0

Проверка `grouping.no_part_of`; решения: Р-163, Р-189, Р-197. Исправление: авто: нет — родителя выбирает человек.

Находок нет.

### `part_of` на несуществующую запись, не на место или цикл — 0

Проверка `grouping.bad_part_of`; решения: Р-78. Исправление: авто: нет.

Находок нет.

### У города больше одной области «Окрестности …» — 0

Проверка `grouping.many_environs`; решения: Р-209. Исправление: полуавто: слить области в одну, места перевесить скриптом.

Находок нет.

### Место с номером прямо под городом, а номер в диапазоне района — 0

Проверка `grouping.under_city_in_range`; решения: Р-209, Р-80. Исправление: авто: да — `part_of` → район по номеру (диапазон района однозначен).

Находок нет.

### Место с номером в районе, а номер — из диапазона другого района — 0

Проверка `grouping.wrong_district`; решения: Р-209. Исправление: авто: да при однозначном диапазоне, иначе чтение.

Находок нет.

### Места одной книги с одинаковым `number` под одним городом — 6

Проверка `grouping.same_number`; решения: Р-206, Р-209. Исправление: чтение: двойник или опечатка номера.

По книгам: _общие — 5, hotoe-book-4-en — 1

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| _общие | `kb/locations/grand-bazaar.json` | № 13 в книге hotoe-book-2-en, город «Константинополь»: «Гранд-базар» (kb/locations/grand-bazaar.json); «Дом профессора Демира» (kb/books/hotoe-book-2-en/locations/fez-demirs-house.json); на одной карте: hotoe-book-2-en/map/fez-gaslight-constantinople | high |
| _общие | `kb/locations/haghia-sophia.json` | № 1 в книге hotoe-book-2-en, город «Константинополь»: «Святая София» (kb/locations/haghia-sophia.json); «Константинополь 1923: вокзал Сиркеджи» (kb/books/hotoe-book-4-en/locations/constantinople-sirkeci-station.json); на одной карте: hotoe-book-2-en/map/fez-gaslight-constantinople, hotoe-book-2-en/map/fez-gaslight-constantinople-players, hotoe-book-4-en/map/constantinople-1923, hotoe-book-4-en/map/constantinople-1923-players | high |
| _общие | `kb/locations/paris-catacombs.json` | № 8 в книге hotoe-book-2-en, город «Париж»: «Катакомбы» (kb/locations/paris-catacombs.json); «Отель «Дю Рин»» (kb/books/hotoe-book-2-en/locations/paris-hotel-du-rhin.json); на одной карте: hotoe-book-2-en/map/paris-city-1923, hotoe-book-2-en/map/paris-city-1923-players | high |
| _общие | `kb/locations/paris-charenton-asylum.json` | № 10 в книге hotoe-book-2-en, город «Париж»: «Шарантонская психиатрическая больница» (kb/locations/paris-charenton-asylum.json); «Дом Дельпласа» (kb/books/hotoe-book-2-en/locations/paris-delplace-house.json); на одной карте: hotoe-book-2-en/map/paris-city-1923 | high |
| _общие | `kb/locations/paris-royal-library.json` | № 3 в книге hotoe-book-2-en, город «Париж»: «Национальная библиотека» (kb/locations/paris-royal-library.json); «Библиотека Тьера» (kb/books/hotoe-book-2-en/locations/paris-bibliotheque-thiers.json); на одной карте: hotoe-book-2-en/map/paris-city-1923, hotoe-book-2-en/map/paris-city-1923-players | high |
| hotoe-book-4-en | `kb/books/hotoe-book-4-en/locations/sofia-central-mineral-baths.json` | № 8 в книге hotoe-book-4-en, город «София»: «Центральные минеральные бани» (kb/books/hotoe-book-4-en/locations/sofia-central-mineral-baths.json); «Дорога на Чукурово и к пещерам Искыра» (kb/books/hotoe-book-4-en/locations/sofia-road-to-chukurovo.json); на одной карте: hotoe-book-4-en/map/sofia-city-1923 | high |

### Место прямо под городом, у которого есть районы (в гайде — вперемешку с районами или в «Прочих») — 588

Проверка `grouping.under_city_with_districts`; решения: Р-159, Р-209. Исправление: чтение: район по карте или адресу; то же место путеводителя — слить (Р-154).

По книгам: _общие — 21, beyond-the-edge-of-darkness-en — 2, bezymyannyy-tuman-ru — 7, bless-the-beast-and-children-ru — 3, chernovodnyy-ruchey-ru — 1, children-of-fear-en — 32, convicts-cthulhu-en — 11, convicts-tol-02-en — 1, convicts-tol-04-en — 1, convicts-tol-06-en — 9, convicts-tol-07-en — 1, convicts-tol-08-en — 2, convicts-tol-09-en — 2, convicts-tol-10-en — 1, convicts-tol-11-en — 1, convicts-tol-15-en — 1, cursed-idol-of-manco-capac-en — 2, dveri-vo-tmu-ru — 3, eliksir-zhizni-ru — 3, eyes-like-red-balls-en — 1, fears-sharp-little-needles-en — 3, fogbound-en — 1, gothic-by-gaslight-en — 6, griby-s-yuggota-ru — 11, highway-of-blood-en — 13, hotoe-book-2-en — 22, hotoe-book-3-en — 50, hotoe-book-4-en — 18, hotoe-travelers-companion-en — 1, idol-tota-ru — 1, invictus-assignment-en — 4, kanikuly-v-innsmute-ru — 1, karnaval-bezumiya-ru — 1, keeper-rulebook-ru — 3, lark-in-a-cage-en — 3, lokhmotya-korolya-ru — 17, london-3-mythos-london-en — 8, masks-of-nyarlathotep-en — 70, mify-hastura-ru — 3, naedine-s-tmoy-ru — 14, nameless-horrors-en — 37, new-tales-miskatonic-valley-2e-en — 19, odno-nebolshoe-deltse-ru — 3, ograblenie-po-arkhemski-ru — 1, osobnyaki-bezumiya-ru — 13, pax-cthuliana-ru — 1, petersens-abominations-en — 1, pickmans-legacy-en — 3, pobeg-iz-innsmuta-ru — 1, popalis-ru — 4, prizrak-ru — 7, rozhdestvenskaya-vecherinka-ru — 6, secrets-of-the-kremlin-en — 5, sny-o-yaponii-ru — 1, stage-fright-en — 1, sudba-bratev-vashington-ru — 1, taynik-butlegerov-ru — 2, ten-nad-providensom-ru — 1, terror-ru — 6, thing-torments-poet-en — 5, time-to-harvest-1-en — 15, time-to-harvest-2-en — 2, time-to-harvest-4-en — 4, time-to-harvest-6-en — 1, tsarstvo-terrora-ru — 13, tumany-san-kristobal-ru — 5, vedomo-li-lyubvi-ru — 1, whats-in-the-cellar-en — 1, wwc-cold-war-en — 1, wwc-covert-actions-en — 15, wwc-london-en — 48, wwc-section-46-en — 1, year-of-the-goat-en — 8

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| _общие | `kb/locations/bosphorus.json` | место прямо под городом «Константинополь», у которого есть районы: адрес — «—» | medium |
| _общие | `kb/locations/boston-globe.json` | место прямо под городом «Бостон», у которого есть районы: адрес — «Вашингтон-стрит» | medium |
| _общие | `kb/locations/cairo-main-station.json` | место прямо под городом «Каир», у которого есть районы: адрес — «—» | medium |
| _общие | `kb/locations/central-park.json` | место прямо под городом «Нью-Йорк», у которого есть районы: адрес — «Манхэттен» | medium |
| _общие | `kb/locations/century-house.json` | место прямо под городом «Лондон», у которого есть районы: адрес — «—» | medium |
| _общие | `kb/locations/golden-horn.json` | место прямо под городом «Константинополь», у которого есть районы: адрес — «—» | medium |
| _общие | `kb/locations/greene-club.json` | место прямо под городом «Лондон», у которого есть районы: адрес — «—» | medium |
| _общие | `kb/locations/innsmouth-dom-kroufordov.json` | место прямо под городом «Иннсмут», у которого есть районы: адрес — «Северный конец Хэнкок-стрит, последний дом слева перед болот» | medium |
| _общие | `kb/locations/innsmouth-katera-vidzhilant-i-spektr.json` | место прямо под городом «Иннсмут», у которого есть районы: адрес — «Суда Береговой охраны США; во время рейда — между Рифом Дьяв» | medium |
| _общие | `kb/locations/innsmouth-kelli-kouv.json` | место прямо под городом «Иннсмут», у которого есть районы: адрес — «Бухточка к северу от города» | medium |
| _общие | `kb/locations/innsmouth-kutter-uraniya.json` | место прямо под городом «Иннсмут», у которого есть районы: адрес — «Судно Береговой охраны США; во время рейда — за Рифом Дьявол» | medium |
| _общие | `kb/locations/innsmouth-podvodnaya-lodka-s-19.json` | место прямо под городом «Иннсмут», у которого есть районы: адрес — «Подлодка ВМС США; во время рейда — у Рифа Дьявола и над Й’ха» | medium |
| _общие | `kb/locations/innsmouth-reka-manukset.json` | место прямо под городом «Иннсмут», у которого есть районы: адрес — «Течёт через весь город с запада к гавани; мосты на Вашингтон» | medium |
| _общие | `kb/locations/lake-hali.json` | место прямо под городом «Каркоза», у которого есть районы: адрес — «—» | medium |
| _общие | `kb/locations/paris-invalides.json` | место прямо под городом «Париж», у которого есть районы: адрес — «—» | medium |
| _общие | `kb/locations/paris-luxembourg-garden.json` | место прямо под городом «Париж», у которого есть районы: адрес — «—» | medium |
| _общие | `kb/locations/paris-notre-dame.json` | место прямо под городом «Париж», у которого есть районы: адрес — «—» | medium |
| _общие | `kb/locations/paris-palais-royal.json` | место прямо под городом «Париж», у которого есть районы: адрес — «—» | medium |
| _общие | `kb/locations/paris-tuileries.json` | место прямо под городом «Париж», у которого есть районы: адрес — «—» | medium |
| _общие | `kb/locations/regents-canal.json` | место прямо под городом «Лондон», у которого есть районы: адрес — «—» | medium |
| _общие | `kb/locations/salem-hospital.json` | место прямо под городом «Салем», у которого есть районы: адрес — «Хайленд-Авеню, 81» | medium |
| beyond-the-edge-of-darkness-en | `kb/books/beyond-the-edge-of-darkness-en/locations/bertrands-apartment.json` | место прямо под городом «Аркхэм», у которого есть районы: адрес — «Солтонстолл, 180, кв. 201» | medium |
| beyond-the-edge-of-darkness-en | `kb/books/beyond-the-edge-of-darkness-en/locations/recovered-treasures.json` | место прямо под городом «Аркхэм», у которого есть районы: адрес — «Норт-Паудер-Милл-стрит, 499» | medium |
| bezymyannyy-tuman-ru | `kb/books/bezymyannyy-tuman-ru/locations/bostonskaya-publichnaya-biblioteka.json` | место прямо под городом «Бостон», у которого есть районы: адрес — «—» | medium |
| bezymyannyy-tuman-ru | `kb/books/bezymyannyy-tuman-ru/locations/detektivnoe-agentstvo.json` | место прямо под городом «Бостон», у которого есть районы: адрес — «—» | medium |
| bezymyannyy-tuman-ru | `kb/books/bezymyannyy-tuman-ru/locations/gorodskoy-arkhiv.json` | место прямо под городом «Бостон», у которого есть районы: адрес — «—» | medium |
| bezymyannyy-tuman-ru | `kb/books/bezymyannyy-tuman-ru/locations/kladbishche-kopps-khill.json` | место прямо под городом «Бостон», у которого есть районы: адрес — «—» | medium |
| bezymyannyy-tuman-ru | `kb/books/bezymyannyy-tuman-ru/locations/magazin-derrika-yorka.json` | место прямо под городом «Бостон», у которого есть районы: адрес — «—» | medium |
| bezymyannyy-tuman-ru | `kb/books/bezymyannyy-tuman-ru/locations/massachusetskaya-bolnitsa.json` | место прямо под городом «Бостон», у которого есть районы: адрес — «—» | medium |
| bezymyannyy-tuman-ru | `kb/books/bezymyannyy-tuman-ru/locations/zabroshennyy-dom-u-kladbishcha.json` | место прямо под городом «Бостон», у которого есть районы: адрес — «—» | medium |
| bless-the-beast-and-children-ru | `kb/books/bless-the-beast-and-children-ru/locations/dom-pokhititeley.json` | место прямо под городом «Аркхэм», у которого есть районы: адрес — «Хилл-стрит, Аркхэм» | medium |
| bless-the-beast-and-children-ru | `kb/books/bless-the-beast-and-children-ru/locations/dom-segreto.json` | место прямо под городом «Аркхэм», у которого есть районы: адрес — «—» | medium |
| bless-the-beast-and-children-ru | `kb/books/bless-the-beast-and-children-ru/locations/mesto-obnaruzheniya-trupa.json` | место прямо под городом «Аркхэм», у которого есть районы: адрес — «западная сторона Баундари-стрит между Вашингтон- и Мискатони» | medium |
| chernovodnyy-ruchey-ru | `kb/books/chernovodnyy-ruchey-ru/locations/blackwater-dom-geriga.json` | место прямо под городом «Аркхэм», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/bones-rajgir-hospital.json` | место прямо под городом «Раджгир», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/bones-rajgir-library.json` | место прямо под городом «Раджгир», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/bones-rajgir-main-kund.json` | место прямо под городом «Раджгир», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/bones-rajgir-market.json` | место прямо под городом «Раджгир», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/gates-sian-bell-tower.json` | место прямо под городом «Сиань», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/gates-sian-drum-tower.json` | место прямо под городом «Сиань», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/gates-sian-east-gate.json` | место прямо под городом «Сиань», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/gates-sian-kulou-house.json` | место прямо под городом «Сиань», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/gates-sian-mi-caravan-yard.json` | место прямо под городом «Сиань», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/gates-sian-north-gate.json` | место прямо под городом «Сиань», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/gates-sian-pilgrim-hostel.json` | место прямо под городом «Сиань», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/gates-sian-sai-na-house.json` | место прямо под городом «Сиань», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/gates-sian-sai-na-stall.json` | место прямо под городом «Сиань», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/gates-sian-shen-chu-den.json` | место прямо под городом «Сиань», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/gates-sian-south-gate.json` | место прямо под городом «Сиань», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/gates-sian-town-god-temple.json` | место прямо под городом «Сиань», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/gates-sian-west-gate.json` | место прямо под городом «Сиань», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/song-peshawar-1-governor-house.json` | место прямо под городом «Пешавар», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/song-peshawar-10-high-court.json` | место прямо под городом «Пешавар», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/song-peshawar-15-edwardes-college.json` | место прямо под городом «Пешавар», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/song-peshawar-16-garrison-park.json` | место прямо под городом «Пешавар», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/song-peshawar-17-kabul-river-canal.json` | место прямо под городом «Пешавар», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/song-peshawar-2-central-jail.json` | место прямо под городом «Пешавар», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/song-peshawar-4-railway-station.json` | место прямо под городом «Пешавар», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/song-peshawar-5-mission-hospital.json` | место прямо под городом «Пешавар», у которого есть районы: адрес — «—» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/song-peshawar-6-general-hospital.json` | место прямо под городом «Пешавар», у которого есть районы: адрес — «—» | medium |
| … | | ещё 528 — в `findings.json` | |

### Район без мест — 38

Проверка `grouping.empty_district`; решения: Р-80, Р-209. Исправление: чтение: удалить район или разнести в него места.

По книгам: children-of-fear-en — 4, convicts-cthulhu-en — 2, griby-s-yuggota-ru — 1, hotoe-book-4-en — 1, masks-of-nyarlathotep-en — 6, nameless-horrors-en — 2, new-tales-miskatonic-valley-2e-en — 1, petersens-abominations-en — 18, time-to-harvest-1-en — 1, wwc-london-en — 1, year-of-the-goat-en — 1

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| children-of-fear-en | `kb/books/children-of-fear-en/locations/bones-rajgir-slums.json` | район в «Раджгир» без мест | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/peking-forbidden-city.json` | район в «Императорский город» без мест | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/peking-pata-hutung.json` | район в «Пекин» без мест | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/spirits-patna-kumrahar.json` | район в «Патна» без мест | medium |
| convicts-cthulhu-en | `kb/books/convicts-cthulhu-en/locations/coal-river-wharves-and-beach.json` | район в «Коул-Ривер» без мест | medium |
| convicts-cthulhu-en | `kb/books/convicts-cthulhu-en/locations/hobart-town.json` | район в «Земля Ван-Димена» без мест | medium |
| griby-s-yuggota-ru | `kb/books/griby-s-yuggota-ru/locations/bay-chinatown.json` | район в «Сан-Франциско» без мест | medium |
| hotoe-book-4-en | `kb/books/hotoe-book-4-en/locations/sofia-quarter-of-the-spanish-jews.json` | район в «София» без мест | medium |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/locations/china-zhabei.json` | район в «Шанхай» без мест | medium |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/locations/kenya-indian-quarter.json` | район в «Найроби» без мест | medium |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/locations/kenya-industrial-area.json` | район в «Найроби» без мест | medium |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/locations/kenya-mombasa-old-town.json` | район в «Момбаса» без мест | medium |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/locations/kenya-private-estates.json` | район в «Найроби» без мест | medium |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/locations/kenya-somali-town.json` | район в «Найроби» без мест | medium |
| nameless-horrors-en | `kb/books/nameless-horrors-en/locations/covent-garden-dunwich.json` | район в «Данвич (Саффолк)» без мест | medium |
| nameless-horrors-en | `kb/books/nameless-horrors-en/locations/the-daine.json` | район в «Данвич (Саффолк)» без мест | medium |
| new-tales-miskatonic-valley-2e-en | `kb/books/new-tales-miskatonic-valley-2e-en/locations/kingsport-southshore.json` | район в «Кингспорт» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/arnold-station.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/buckner-park.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/buckner-terrace.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/cedar-run.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/elam.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/fireside.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/kleberg.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/lake-june.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/parkdale.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/piedmont.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/pleasant-hills.json` | район в «Балч-Спрингс» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/pleasant-mound.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/rylie.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/scyene.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/seagoville.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/spruce-square.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/urbandale.json` | район в «Даллас» без мест | medium |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/woodland-springs.json` | район в «Даллас» без мест | medium |
| time-to-harvest-1-en | `kb/books/time-to-harvest-1-en/locations/waterfront.json` | район в «Коббс-Корнерс» без мест | medium |
| wwc-london-en | `kb/books/wwc-london-en/locations/docklands.json` | район в «Лондон» без мест | medium |
| year-of-the-goat-en | `kb/books/year-of-the-goat-en/locations/north-harpers-orchard.json` | район в «Харперс-Орчард» без мест | medium |

## Подписи мест (keeper_hint)

### Подпись места похожа на спойлер (тайна, улика, проверка, культ, проценты, кубы) — 74

Проверка `hint.spoiler`; решения: Р-209. Исправление: чтение: подпись переписывается в нейтральное «что это за место», остальное — в описание.

По книгам: _общие — 3, children-of-fear-en — 6, convicts-tol-01-en — 1, convicts-tol-03-en — 1, convicts-tol-06-en — 1, emerald-lama-en — 1, fears-sharp-little-needles-en — 1, fogbound-en — 1, gallilee-springs-en — 1, gothic-by-gaslight-en — 1, hotoe-book-2-en — 2, hotoe-book-3-en — 1, howl-of-the-chimeras-en — 3, london-3-mythos-london-en — 2, masks-of-nyarlathotep-en — 1, nameless-horrors-en — 2, osobnyaki-bezumiya-ru — 1, petersens-abominations-en — 1, stage-fright-en — 2, star-on-the-shore-en — 13, thing-torments-poet-en — 1, time-to-harvest-1-en — 5, time-to-harvest-3-en — 3, we-are-all-savages-en — 1, we-dream-of-flying-en — 1, wwc-covert-actions-en — 16, wwc-london-en — 2

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| _общие | `kb/locations/arkham-215-b-federal-bond-agency.json` | [процент] поручительство под залог: 10% наличными, 20% годовых | medium |
| _общие | `kb/locations/greene-club.json` | [тайн] Отдельная комната N: библиотека, карты, тайные встречи | low |
| _общие | `kb/locations/innsmouth-213-ratusha-innsmuta.json` | [секрет] Место городских собраний и архив; Юстис Элиот, сварливый муниципальный секретарь; список выборных должностных лиц округа Иннсмут | low |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/gates-graffiti-cave.json` | [тайн] пещера с русскими надписями и потайной дверью | low |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/gates-library-cave.json` | [тайн] знаменитый тайник рукописей | low |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/liberation-valley-of-the-white-ape.json` | [тайн] тайная долина на южном склоне Намче-Барвы с озером в форме сердца | low |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/liberation-valley-of-the-white-crystal.json` | [тайн] долина за Тайным перевалом дакини над Пемакочунгом | low |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/spirits-mandir-1-hidden-catacombs-entrance.json` | [тайн] тайный вход: колонна на шарнире, шахта с лестницей | low |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/spirits-mandir-11-ashokas-treasure.json` | [тайн] зал с колодцем пишачей, тайник шкатулки | low |
| convicts-tol-01-en | `kb/books/convicts-tol-01-en/locations/lord-warehouse.json` | [тайн, культист] тайное святилище культа на антресолях; рабочие — культисты | medium |
| convicts-tol-03-en | `kb/books/convicts-tol-03-en/locations/smales-farm.json` | [культист] ферма культистов Короля в жёлтом; в большом амбаре — обряды и жёлтые зомби | low |
| convicts-tol-06-en | `kb/books/convicts-tol-06-en/locations/sydney-burial-ground.json` | [кубы] В сценарии «Ночь каторжных мертвецов» Стич проводит здесь великий ритуал: из-за множества тел заклинание поднимает 50+4d10 мертвецов (сцена «Ритуал на кладбище: план идёт прахом»). В варианте «Чёрный человек с рогами» здесь открываются врата. В «Отпускном билете» № 7 (вариант B) Фаддин призывает здесь Чёрного человека в ночи новолуния. | medium |
| emerald-lama-en | `kb/books/emerald-lama-en/locations/abugawa-dam.json` | [Мифов] место Мифов: озеро капп | low |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/locations/phlebotomy-clinic-04-admin-office.json` | [секрет] кабинет секретаря | low |
| fogbound-en | `kb/books/fogbound-en/locations/porthollow.json` | [кубы] Пять районов; каждый раз, входя в новый район, — d10: какой район сейчас на Вечном береге. | medium |
| gallilee-springs-en | `kb/books/gallilee-springs-en/locations/galilee-springs.json` | [Мифов] образцовый городок-тюрьма для свидетелей Мифов | low |
| gothic-by-gaslight-en | `kb/books/gothic-by-gaslight-en/locations/book-club.json` | [Рассудок] Штаб-квартира сыщиков кампании: Прихожая, Привратницкая, Комната ожидания, Главный зал, Читальный зал и Комната для письма, Столовая, Кухня, комнаты прислуги, спальни, Хранилище (с Несгоревшим сердцем, Liber Ivonis и «Агониями и бредом»); призраки с потерей Рассудка. | low |
| hotoe-book-2-en | `kb/books/hotoe-book-2-en/locations/fez-tower-ground-floor.json` | [культист] спальни и столовая культистов | low |
| hotoe-book-2-en | `kb/books/hotoe-book-2-en/locations/milan-santa-maria-delle-grazie.json` | [тайн] Церковь с «Тайной вечерей» | low |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/locations/sanguis-temple-barracks.json` | [культист] Спальня культистов (330 год). | low |
| howl-of-the-chimeras-en | `kb/books/howl-of-the-chimeras-en/locations/dewar-castle-third-floor-landing.json` | [улик] светлая площадка прислуги с двумя каминами; полусгоревшие улики | low |
| howl-of-the-chimeras-en | `kb/books/howl-of-the-chimeras-en/locations/lord-dewars-study-and-library.json` | [тайн] кабинет лэрда: библиотека, портрет Фиделии, потайной ящик с пистолетом, письма слуг | low |
| howl-of-the-chimeras-en | `kb/books/howl-of-the-chimeras-en/locations/storage-vault.json` | [тайн] самый аккуратный склад; фотографии, серьга Фиделии, потайная дверь к пещере | low |
| london-3-mythos-london-en | `kb/books/london-3-mythos-london-en/locations/mortlake-school-south-cellar.json` | [проверк] Находка листов; финальный ритуал (дверь Стэмп запирает — выломать её: трудная проверка СИЛ, +10 с помощником). | low |
| london-3-mythos-london-en | `kb/books/london-3-mythos-london-en/locations/reverend-leighs-room.json` | [проверк] Тщательный обыск — проверки Внимания: обычный успех — ключ в карнизе; трудный — ещё и пятно засохшей крови под кроватью (несколько дней назад там пряталось отродье); чрезвычайный — ещё и Христаллум, завёрнутый в ткань, под половицей. | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/locations/egypt-nyarlathotep-sanctum.json` | [тайн] потайной покой внутри Ломаной пирамиды | low |
| nameless-horrors-en | `kb/books/nameless-horrors-en/locations/ferguson-house.json` | [скрывает] Близнецы-Благословенные вскрывают отца в подвале | low |
| nameless-horrors-en | `kb/books/nameless-horrors-en/locations/steele-private-office.json` | [Мифов] бывший кабинет Чандлера; две книги Мифов, кожа Чандлера, компьютер | low |
| osobnyaki-bezumiya-ru | `kb/books/osobnyaki-bezumiya-ru/locations/crooked-house-19-secret-room.json` | [тайн] потайная комната | low |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/red-cedar-tree.json` | [кубы] Гвозди в стволе (Внимание), видение Шигля 1/1d3, кости на глубине 2 м с юго-запада. | medium |
| stage-fright-en | `kb/books/stage-fright-en/locations/iain-smith-office.json` | [Рассудок, кубы] Иэн без шляпы и очков — потеря Рассудка 0/1d6 | medium |
| stage-fright-en | `kb/books/stage-fright-en/locations/kleverstein-office.json` | [тайн] богемная студия продюсера; запертый ящик стола; кнопка за Шекспиром — тайная лестница на склад | low |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/lower-tunnels-lt-2.json` | [процент] купальня звёздного отродья (30%) | medium |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/lower-tunnels-lt-3.json` | [процент] свалка останков (20%) | medium |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/lower-tunnels-lt-4.json` | [процент] логово звёздного отродья (50%), малая статуя на постаменте | medium |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/loc-1-rockport-police-department.json` | [культист] полиция; оба полицейских — культисты; люк в оружейной ведёт в туннели (T1) | low |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/loc-17-old-man-douglass-house.json` | [Мифов] лесной дом отшельника Алана Дугласа; резные фигуры существ Мифов; охранные знаки | low |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/loc-21-the-old-sloop.json` | [культист] вход в туннели (T2) в подвале; южная дверь открыта для культистов; в шпиле — ядро, запечатывающее разрыв в Бездну («Ключ к Бездне») | low |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/loc-23-rockport-memorial-hall.json` | [тайн] зал ветеранов; полковник Холл; тайный туннель из подвала к туннелям под церковью Олд-Слуп | low |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/loc-25-sandy-bay-cafe.json` | [культист] кафе; Эвелин — сплетница, знает о ночных визитах культистов в Олд-Слуп | low |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/loc-26-rockport-art-association.json` | [Рассудок] галерея; в картинах — созвездие, совпадающее с расположением входов в туннели (раздатка 14); тёмные картины — Рассудок 0/1 | low |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/loc-34-224-school-street.json` | [культист] Нэша пытают двое культистов; список культистов под кухонным шкафом; заметки в кабинете исследований наверху | low |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/loc-36-sandy-bay-rock-island.json` | [тайн] тайный выход глубоководных в океан (к T6); металлическая плита | low |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/loc-4-train-depot.json` | [культист] станция; кассир Ребекка — болтливая культистка; люк под ящиками в кассе ведёт к T5 | low |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/upper-tunnels-t2.json` | [тайн] под церковью Олд-Слуп; потайная дверь в туннель полковника Холла | low |
| thing-torments-poet-en | `kb/books/thing-torments-poet-en/locations/black-duck-kabuki-house.json` | [тайн] Комната Идайны (2-й этаж), кабинет Гэйдзюцу с тайником (3-й этаж), статуя Бэндзайтэн в подвале, премьера странной пьесы в 22:00. | low |
| time-to-harvest-1-en | `kb/books/time-to-harvest-1-en/locations/jims-grill.json` | [если сыщики] Уэнделл встречает сыщиков здесь в день приезда (эпизод 1, «Поездка в закусочную Джима», с. 40). В эпизоде 5 Джейсон убивает родителей; если сыщики зайдут в закусочную, обезумевший Джейсон нападёт на них. | medium |
| time-to-harvest-1-en | `kb/books/time-to-harvest-1-en/locations/john-cutter-home.json` | [тайн, улик, проверк, если сыщики] Сыщики могут захотеть обыскать дом, когда найдут улики против помощника шерифа. Входы: окно спальни, окно кухни, передняя и задняя двери. Три способа: днём, пока помощник на службе (нужна удачная проверка Удачи, чтобы соседи не заметили); ночью, пока он спит (опасно: он чутко спит и вооружён); или в полнолуние, пока он на собрании Младых — тогда он забирает все улики с чердака с собой. Интересен только тесный чердак. Если не осмотреть его внимательно, около трёх часов уйдёт на то, чтобы перерыть пыльные коробки и добраться до дальней стены. Если сыщики не бросятся сразу рыться в коробках, а сначала осветят чердак фонарём, сразу разрешите проверку Внимания: успех показывает следы в пыли, петляющие между грудами коробок к дальней стене. В дальней части чердака удачная проверка Внимания замечает расшатанную доску в стене. Если Каттер на собрании культа, тайник пуст; иначе сыщики находят странный кинжал с навершием в виде козлиной головы и несколько любопытных пятиугольных металлических дисков, покрытых непонятными письменами и нанизанных на центральный стержень (диски ми-го). Эти предметы — знаки власти в культе Младых. | medium |
| time-to-harvest-1-en | `kb/books/time-to-harvest-1-en/locations/owen-perry-home.json` | [проверк, если сыщики, скрывает] Если расспрашивать о странностях, Перри изображает неведение, но удачная проверка Психологии показывает, что он что-то скрывает. Если сыщики дадут понять, что знают о неладном, и пройдут проверку Обаяния или Убеждения, доктор признается в ужасе, который его съедает (история с могилой Сары Маклиран и его теория о вампире). | medium |
| time-to-harvest-1-en | `kb/books/time-to-harvest-1-en/locations/town-library.json` | [проверк, если сыщики, Мифов] Каталог — «картотека Каррутерс»: без помощи Мейбл найти что-либо удастся только совмещённой проверкой Удачи и Работы в библиотеке, с её помощью — проверкой Работы в библиотеке. Если тема хоть как-то связана с Младыми, нужное, скорее всего, уже унесла и уничтожила Аманда Уэллс. Значение для кампании: в библиотеке огромная стопка старых выпусков «Газетт»; если потратить на них время, можно обнаружить необычно высокую смертность среди молодёжи Коббс-Корнерс. Позже, когда сыщики узнают о Младых, упоминание культа напомнит Мейбл о повреждённом экземпляре «Экстаза, пламени и друидов Британии» в подсобке (если Аманда узнает, что сыщики ищут сведения о культе, она предупредит собратьев — и всё может стать очень интересно). Наконец, в отделе поэзии можно случайно наткнуться на книгу Мифов — «Азатот и другие» Эдварда Пикмана Дерби: совмещённая проверка Удачи и Внимания при осмотре раздела, или Мейбл вспомнит эту тревожную книгу, если сыщик пройдёт проверку Удачи в разговоре с ней о поэзии или эзотерике. В кампании книга роли не играет: это может быть ложный след или источник полезных сведений о Мифах. | medium |
| time-to-harvest-1-en | `kb/books/time-to-harvest-1-en/locations/first-baptist-church.json` | [проверк] Сыщикам придётся постараться, чтобы заслужить уважение преподобного: если он не видит их в церкви по воскресеньям, на вопросы он не отвечает без трудной проверки Убеждения. Разговорившись, Уилсон признаётся, что некоторые дети обмениваются во время молитвы насмешливыми ухмылками. Шерифа Спенсера и преподобного часто видят вместе, что может породить самые дикие догадки. | low |
| time-to-harvest-3-en | `kb/books/time-to-harvest-3-en/locations/ymcfc-hall.json` | [процент] проповедь Дюбуа (50%) | medium |
| time-to-harvest-3-en | `kb/books/time-to-harvest-3-en/locations/charnel-house-bedroom-1.json` | [убийц] стол убийцы | low |
| time-to-harvest-3-en | `kb/books/time-to-harvest-3-en/locations/charnel-house.json` | [убийц] логово убийцы | low |
| we-are-all-savages-en | `kb/books/we-are-all-savages-en/locations/attic.json` | [проверк] Выход наружу через пушечный порт: проверка ТЕЛ, затем Лазание (обычная с верёвкой, чрезвычайная — по обледенелой кладке). | low |
| we-dream-of-flying-en | `kb/books/we-dream-of-flying-en/locations/cockpit.json` | [проверк] дверь кабины: чрезвычайная проверка СИЛ | low |
| wwc-covert-actions-en | `kb/books/wwc-covert-actions-en/locations/forest-fretilin-offices.json` | [если сыщики] Интересен только список членов ФРЕТИЛИН с адресами в Суаи — в единственном запертом шкафу; ключи висят на виду, их можно незаметно прикарманить; подойдёт и отмычка, если сыщики попросили отмычки на брифинге. | medium |
| wwc-covert-actions-en | `kb/books/wwc-covert-actions-en/locations/forest-temple-of-ti-taki-ti.json` | [проверк, Рассудок, кубы] Зрелище — проверка Рассудка 1/1d6. Жертвы дают Ти-Таки-Ти силу являть щупальца; здесь, на святом месте, уничтоженное щупальце заменяется через 1d3 раунда. По усмотрению Хранителя в хижине-святилище — повреждённый дневник экспедиции. | medium |
| wwc-covert-actions-en | `kb/books/wwc-covert-actions-en/locations/header-dining-room.json` | [проверк, Рассудок, кубы] Проверка Рассудка 1d4/1d6. | medium |
| wwc-covert-actions-en | `kb/books/wwc-covert-actions-en/locations/header-exercise-room.json` | [проверк, Рассудок, кубы] Проверка Рассудка 1d4/1d6. Внимание: строение костей адлета явно не человеческое (проверка Рассудка 1d4/1d6). Медицина или Биология: существо человекоподобное, но с ногами, сгибающимися назад, удлинёнными руками, жёсткой клочковатой шерстью, зубами и черепом хищника. | medium |
| … | | ещё 14 — в `findings.json` | |

## Связи

### Симметричная связь записана в обеих карточках — 6

Проверка `relations.sym_both`; решения: Р-114, Р-118. Исправление: авто: да — оставить одну, `note_back` взять из второй.

По книгам: children-of-fear-en — 1, highway-of-blood-en — 1, hotoe-book-3-en — 1, hotoe-book-4-en — 1, howl-of-the-chimeras-en — 1, year-of-the-goat-en — 1

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| children-of-fear-en | `kb/books/children-of-fear-en/characters/wang-enlai.json` | `knows` записана и здесь, и в «Лэнгдон Уорнер» (kb/books/children-of-fear-en/characters/langdon-warner.json) | high |
| highway-of-blood-en | `kb/books/highway-of-blood-en/characters/mordechai-osteen.json` | `relative_of` записана и здесь, и в «Иезекииль Холгейт» (kb/books/highway-of-blood-en/characters/ezekiel-holgate.json) | high |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/characters/sebastianos-friends.json` | `knows` записана и здесь, и в «Себастьяно Гременчи» (kb/books/hotoe-book-3-en/characters/sebastiano-gremanci.json) | high |
| hotoe-book-4-en | `kb/books/hotoe-book-4-en/characters/selim-makryat.json` | `relative_of` записана и здесь, и в «Мехмет Макрьят» (kb/books/hotoe-book-2-en/characters/mehmet-makryat.json) | high |
| howl-of-the-chimeras-en | `kb/books/howl-of-the-chimeras-en/characters/owen-dewar.json` | `relative_of` записана и здесь, и в «Леди Эдна (Фелтон) Дьюар» (kb/books/howl-of-the-chimeras-en/characters/edna-dewar.json) | high |
| year-of-the-goat-en | `kb/books/year-of-the-goat-en/characters/tilda-whistler.json` | `knows` записана и здесь, и в «Корал Бэгс» (kb/books/year-of-the-goat-en/characters/coral-bags.json) | high |

### Ссылка или связь записи на саму себя — 2

Проверка `relations.self`; решения: Р-30. Исправление: авто: да — убрать.

По книгам: _общие — 1, hotoe-book-1-en — 1

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| _общие | `kb/locations/orasac.json` | `tables.rows.refs` ссылается на саму запись | low |
| hotoe-book-1-en | `kb/books/hotoe-book-1-en/scenarios/horror-on-the-orient-express.json` | `tables.rows.refs` ссылается на саму запись | low |

### В `residents` — умерший или похороненный (по словам в заметке или в описании человека) — 206

Проверка `relations.dead_resident`; решения: Р-82, Р-101. Исправление: чтение: перенос из `residents` в `refs` после проверки текста.

По книгам: _общие — 21, auktsion-ru — 1, autofagiya-ru — 1, bezymyannyy-tuman-ru — 2, chernovodnyy-ruchey-ru — 1, children-of-fear-en — 3, convicts-cthulhu-en — 2, convicts-tol-04-en — 1, convicts-tol-08-en — 1, convicts-tol-12-en — 1, dead-boarder-en — 3, dveri-vo-tmu-ru — 4, fears-sharp-little-needles-en — 5, fogbound-en — 1, gothic-by-gaslight-en — 2, griby-s-yuggota-ru — 5, highway-of-blood-en — 11, hotoe-book-2-en — 8, hotoe-book-3-en — 8, hotoe-book-4-en — 1, howl-of-the-chimeras-en — 7, karnaval-bezumiya-ru — 3, kholodnyy-urozhay-ru — 1, kogda-zazhigayutsya-kostry-ru — 1, lechebnitsa-ru — 2, lokhmotya-korolya-ru — 3, london-3-mythos-london-en — 3, malenkiy-klub-uzhasov-ru — 1, masks-of-nyarlathotep-en — 5, naedine-s-hellouinom-ru — 3, naedine-s-plamenem-ru — 2, nameless-horrors-en — 4, new-tales-miskatonic-valley-2e-en — 7, novaya-zhizn-ru — 1, ograblenie-po-arkhemski-ru — 1, omerzitelnaya-pyaterka-ru — 1, osobnyaki-bezumiya-ru — 5, park-razvlecheniy-ru — 1, petersens-abominations-en — 2, pickmans-legacy-en — 1, pod-zemlyoy-i-nad-zemlyoy-ru — 3, popalis-ru — 1, poselok-berezovyy-ru — 1, pustye-stranitsy-ru — 5, shadows-of-leningrad-en — 2, star-on-the-shore-en — 3, starfall-en — 2, taming-the-waterwolf-en — 4, the-dare-en — 2, thing-torments-poet-en — 1, time-to-harvest-1-en — 6, time-to-harvest-3-en — 2, time-to-harvest-4-en — 1, tri-koshmarnykh-vechera-ru — 3, tsarstvo-terrora-ru — 1, tumany-san-kristobal-ru — 3, vedomo-li-lyubvi-ru — 2, viral-en — 1, wwc-cold-war-en — 4, wwc-covert-actions-en — 7, wwc-london-en — 4, year-of-the-goat-en — 11, zabyvayushchiysya-ru — 1

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| _общие | `kb/locations/arkham-710-lewiston-house-hotel.json` | житель «Марша Льюистон»: «…Владелица отеля «Льюистон-хаус» (710). Как и покойный муж, очень набожна и слишком уж тревожится о «безбожной мол…» | medium |
| _общие | `kb/locations/arkham-905-szymanskis-boarding-house.json` | житель «Магдалена Шиманская»: «…Хозяйка пансиона Шиманской (905), вдова: её муж Якуб умер всего три года назад. Говорит с сильным польским акцентом и…» | medium |
| _общие | `kb/locations/innsmouth-1004-enni-pernell.json` | житель «Энни Пернелл»: «…овиком. Живёт одна на ферме с тех пор, как десять лет назад умер её муж Лестер. О гибридах Иннсмута знает немало, но видит т…» | medium |
| _общие | `kb/locations/innsmouth-podvodnaya-lodka-s-19.json` | житель «Рой Акер»: «…Нервный: его лучший друг погиб в декабре позапрошлого года, когда у Род-Айленда затонула п…» | medium |
| _общие | `kb/locations/totburg-forest.json` | житель «Бегильда»: «…вущих в лесу в двух часах ходьбы от Тотбурга (№ 29). Её муж погиб: дерево, которое они рубили, сломало ему ногу, и через пару…» | medium |
| _общие | `kb/locations/totburg-roman-ruins.json` | житель «Атильда»: «…Бывшая жена тэна Освина. По общему мнению, умерла в прошлом году, упав с лошади. Вместе с призраком Гая Монса…» | medium |
| _общие | `kb/locations/totburg-sigerics-house.json` | житель «Сигерик»: «…лафа, родом из Веоргоран-Честера (Вустера) выше по Северну, умерла прошлой зимой при родах. Сигерик отказался вернуть «утренни…» | medium |
| _общие | `kb/locations/yankylma.json` | житель «Матвей Бобылёв»: заметка «мертвец» | medium |
| _общие | `kb/locations/yankylma.json` | житель «Глафира Бобылёва»: заметка «мертвец» | medium |
| _общие | `kb/locations/yankylma.json` | житель «Жители Янкылмы»: заметка «остальные старики, живые и мёртвые» | medium |
| _общие | `kb/locations/arkham-305-thorne-house.json` | житель «Мелисса Торн»: «…т дневник с секретами Аркхэма. Муж проиграл их сбережения и умер, оставив ей только дом; займы постепенно превратились в под…» | low |
| _общие | `kb/locations/arkham-820-hartwell-home.json` | житель «Мортон Хартвелл»: «…адьбы Мортон и Джанин не провели врозь ни дня, и, когда она умерла, он не смог с ней расстаться. Несмотря на пышные похороны,…» | low |
| _общие | `kb/locations/clare-melford.json` | житель «Дик Блэр»: «…с Бэкона. Эдвардс узнаёт о смерти Дженнингса от Блэра; если погиб сам Блэр, об этом пишут газеты.…» | low |
| _общие | `kb/locations/clare-melford.json` | житель «Гарольд Дженнингс»: «…поги, тяжёлую куртку и плоскую кепку. Вдовец, с тех пор как умерла жена, сторонится людей; в деревне его считают чудаком («ско…» | low |
| _общие | `kb/locations/galata-tower.json` | житель «Мелик Аксой»: «…советского перебежчика, началась перестрелка (та самая, где погиб мальчик, преследующий сны Беннетт), и Аксой видел, как ЦРУ…» | low |
| _общие | `kb/locations/galata-tower.json` | житель «Утку Маджар»: «…слуги. Мотивация: идеология. Тайны и цели. Настоящий Маджар мёртв — его убил Кудрет Озгюр, последний Брат кожи в Стамбуле. Оз…» | low |
| _общие | `kb/locations/innsmouth-207-ezotericheskiy-orden-dagona.json` | житель «Роберт Марш»: «…ровее карает болтливых горожан — последним его гнев испытал покойный Зэдок Аллен. Виновных обычно арестовывают или поручают убит…» | low |
| _общие | `kb/locations/innsmouth-401-sintiya-dzhenks-gilman.json` | житель «Синтия Дженкс Гилман»: «…женщина, которую насильно выдали за гибрида. Её первый муж умер почти пятнадцать лет назад, вскоре после свадьбы; скорбящей…» | low |
| _общие | `kb/locations/innsmouth-orden-dagona-vnutri.json` | житель «Роберт Марш»: «…ровее карает болтливых горожан — последним его гнев испытал покойный Зэдок Аллен. Виновных обычно арестовывают или поручают убит…» | low |
| _общие | `kb/locations/perla.json` | житель «Сантина Мария Сальваторе»: «…сю жизнь прожила в Перле, вдова с тех пор, как 20 лет назад умер муж Паулу; в юности потеряла сыновей-близнецов от пневмонии…» | low |
| _общие | `kb/locations/totburg-unfurths-house.json` | житель «Унфурт»: «…е (№ 18), когда поселение ещё называлось Тотилл. Жена давно умерла, двое детей захвачены викингами и проданы в рабство в Конст…» | low |
| auktsion-ru | `kb/books/auktsion-ru/locations/dom-na-pervoy-folshtrasse.json` | житель «Клаус Хундерпрест»: «…ко лет назад (три года назад, по сведениям сыщиков) от рака умерла его любимая жена Ида; он ищет способ вернуть её к жизни и в…» | low |
| autofagiya-ru | `kb/books/autofagiya-ru/locations/kayuta-113.json` | житель «Глория Рейнбек»: «…аничной поездки — побывала в Лондоне, Париже и Кале. Её сын погиб на войне; у неё есть племянница, которую она не прочь сосва…» | low |
| bezymyannyy-tuman-ru | `kb/books/bezymyannyy-tuman-ru/locations/osobnyak-genri-pirsa.json` | житель «Генри Пирс»: «…Эннис Гибсон во время вечерней прогулки 14 августа; мать её умерла при родах, а «проходимец отец» отказался от неё и уехал в А…» | low |
| bezymyannyy-tuman-ru | `kb/books/bezymyannyy-tuman-ru/locations/zabroshennyy-dom-u-kladbishcha.json` | житель «Рене Пирс»: «…её увеличился, и вскоре она родила здоровую девочку, а сама умерла. Новорождённую забрали влиятельные культисты Пирсы и назвал…» | low |
| chernovodnyy-ruchey-ru | `kb/books/chernovodnyy-ruchey-ru/locations/blackwater-dom-geriga.json` | житель «Уолт Гериг»: «…у, чтобы ухаживать за «больной матерью». На самом деле мать умерла, когда он был маленьким, и похоронена на местном кладбище:…» | low |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/heart-damroh.json` | житель «Умирающие аборы Дамро»: «…етверо аборов прячутся в подполе одной из хижин Дамро: один мёртв, трое живы, но страшно изуродованы грибковыми наростами, пр…» | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/heart-danakosha-gompa.json` | житель «Беженцы и паломники в гомпе Данакоша»: «…буддистов. Среди них может скрываться дугма; с их прибытия умер по меньшей мере один знатный беженец (отравлен). Молятся за…» | low |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/spirits-sitala-devi-mandir.json` | житель «Кумари Ма»: «…жизнь была бы куда тяжелее, и, вероятно, она давно была бы мертва, а её тело съели бы пишачи, которые теперь у неё на попечен…» | low |
| convicts-cthulhu-en | `kb/books/convicts-cthulhu-en/locations/sydney-hospital.json` | житель «Томас Джеймисон»: «…ого торговых интересов, но был заметно толковым чиновником. Умер в Лондоне в 1811 году; осталась вдова Ребекка, их сын и две…» | low |
| convicts-cthulhu-en | `kb/books/convicts-cthulhu-en/locations/sydney-hospital.json` | житель «Джон Харрис»: «…ные дела, в том числе основание Банка Нового Южного Уэльса. Умер в 1838 году. В сценарии «Гибель, пришедшая в Файв-Док»:совл…» | low |
| convicts-tol-04-en | `kb/books/convicts-tol-04-en/locations/thrashers-farmstead.json` | житель «Джоб Трэшер»: «…подлог. По церковным записям о смертях и погребениях Трэшер умер год назад и похоронен на маленьком кладбище на окраине Сидн…» | low |
| convicts-tol-08-en | `kb/books/convicts-tol-08-en/locations/hogg-house.json` | житель «Томас Хогг»: «…но, пока зовёт солдат из Дома правительства, шотландец уже мёртв.…» | low |
| convicts-tol-12-en | `kb/books/convicts-tol-12-en/locations/gundungurra-settlement.json` | житель «Джунба»: «…дюжина его соплеменников. На 8-й день сыщики узнают, что он умер накануне, а из его тела растут синие папоротниковые растени…» | low |
| dead-boarder-en | `kb/books/dead-boarder-en/locations/ma-shanks-boarding-house.json` | житель «Миссис Мадейра»: «…она успела подумать пожаловаться на ночной шум. Вдова; муж погиб в марте при несчастном случае на производстве.…» | low |
| dead-boarder-en | `kb/books/dead-boarder-en/locations/ma-shanks-boarding-house.json` | житель «Мэрион Фогель»: «…каждого. Ваши дети выросли и разъехались; супруг (супруга) умер от эпидемии гриппа двенадцать лет назад. Кое-кто, конечно,…» | low |
| dead-boarder-en | `kb/books/dead-boarder-en/locations/ma-shanks-boarding-house.json` | житель «Ники Скиргайла»: «…артнёр (персонаж игрока); Ма Шэнкс; миссис Мадейра — её муж погиб в марте при несчастном случае; ваши братья и сёстры Скиргай…» | low |
| dveri-vo-tmu-ru | `kb/books/dveri-vo-tmu-ru/locations/lake-motel.json` | житель «Роберт Брофи»: «…ода. Из-за дурных слухов Брофи эмигрировали в США; Элизабет погибла в пути от «Зелёного гниения». В Кингспорте Уильям повёз отц…» | low |
| dveri-vo-tmu-ru | `kb/books/dveri-vo-tmu-ru/locations/lake-motel.json` | житель «Уильям Брофи»: «…ле долгого отсутствия и тоже покорился воле Гла’аки. Уильям умер в 25 лет — Гла’аки забрал его 58 лет назад, так что этому т…» | low |
| dveri-vo-tmu-ru | `kb/books/dveri-vo-tmu-ru/locations/lake-robert-bedroom.json` | житель «Роберт Брофи»: «…ода. Из-за дурных слухов Брофи эмигрировали в США; Элизабет погибла в пути от «Зелёного гниения». В Кингспорте Уильям повёз отц…» | low |
| dveri-vo-tmu-ru | `kb/books/dveri-vo-tmu-ru/locations/lake-william-bedroom.json` | житель «Уильям Брофи»: «…ле долгого отсутствия и тоже покорился воле Гла’аки. Уильям умер в 25 лет — Гла’аки забрал его 58 лет назад, так что этому т…» | low |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/locations/hit-and-run-gareth-cabin.json` | житель «Джебедайя Гарет»: «…тей Миллерсберга. Был набожным человеком, пока его семья не погибла в автомобильной аварии; выжил только десятилетний внук Уиль…» | medium |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/locations/awto-ashton-law-office.json` | житель «Александр Эштон»: «…илось», и всячески вмешивается в расследование; если Хармон погиб, украдкой плюёт на тело. На визитке, найденной у Хармона: «…» | low |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/locations/hit-and-run-methodist-church.json` | житель «Дональд Халости»: «…едайю: тот был добрым набожным человеком, пока его семья не погибла в аварии; с тех пор замкнулся и живёт за городом в хижине с…» | low |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/locations/lights-out-university-library.json` | житель «Профессор Ормунд»: «…культе, ни о книге до того, как три недели назад весь культ погиб в огне. • Едва увидев книгу, он понял, что в ней заключена…» | low |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/locations/phlebotomy-ferguson-clinic.json` | житель «Лондон Синклер»: «…омочь скрыться (сцены «Изменение уравнения», «Ещё не совсем мертва!»). Если она сбежит, а сыщики причастны к вреду ей, они наж…» | low |
| fogbound-en | `kb/books/fogbound-en/locations/rumrunner-pub.json` | житель «Джеймс Прачет»: «…но было не совсем на неё похоже. Теперь он уверен, что мать мертва, но не хочет говорить этого отцу.…» | low |
| gothic-by-gaslight-en | `kb/books/gothic-by-gaslight-en/locations/kula-practice.json` | житель «Доктор Алвар Кула»: «…по несколько пинт крови у всех желающих — поэтому никто не умер и не пропал. Он не так фанатично предан Графине, как Любовн…» | low |
| gothic-by-gaslight-en | `kb/books/gothic-by-gaslight-en/locations/utterson-home.json` | житель «Александр Пул»: «…н со всеми; горячо твердит, каким хорошим человеком был его покойный хозяин и что он не виноват, что всё пошло не так. Руки у не…» | low |
| griby-s-yuggota-ru | `kb/books/griby-s-yuggota-ru/locations/castle-gypsy-camp.json` | житель «Сарена»: «…Старая цыганка, много повидавшая за свои 85 лет. Муж давно умер; с тех пор она живёт только со слабоумным сыном Вехом в ярк…» | medium |
| griby-s-yuggota-ru | `kb/books/griby-s-yuggota-ru/locations/dreamer-irene-lemond-house.json` | житель «Ирен ЛеМонд»: «…Пола одна на небольшие средства, оставленные мужем, который умер очень молодым. Через две недели после исчезновения сына под…» | low |
| griby-s-yuggota-ru | `kb/books/griby-s-yuggota-ru/locations/dreamer-woods-estate-sanatorium.json` | житель «Пол ЛеМонд»: «…ным ребёнком в сельской местности недалеко от Буффало; отец умер очень молодым, и Пола растила мать, Ирен, на небольшие сред…» | low |
| griby-s-yuggota-ru | `kb/books/griby-s-yuggota-ru/locations/well-cornwallis-mansion.json` | житель «Джереми Корнуоллис»: «…дца перед особняком. По некрологу 4 июля 1891 года младенец умер при рождении; его гроб в фамильном склепе заполнен камнями.…» | low |
| griby-s-yuggota-ru | `kb/books/griby-s-yuggota-ru/locations/well-mansion-well.json` | житель «Джереми Корнуоллис»: «…дца перед особняком. По некрологу 4 июля 1891 года младенец умер при рождении; его гроб в фамильном склепе заполнен камнями.…» | low |
| highway-of-blood-en | `kb/books/highway-of-blood-en/locations/hackett-road.json` | житель «Джейкоб Томсон»: «…с грубыми чертами и короткими седыми редкими волосами. Жена умерла до его переезда в Абаттуар. Страстный филателист; пожарный…» | medium |
| highway-of-blood-en | `kb/books/highway-of-blood-en/locations/abattoir.json` | житель «Арчибальд Смит»: «…(Cw). Стал парикмахером около восемнадцати лет назад, когда умер его отец Том. Через десять минут с Арчи сыщики делают прове…» | low |
| highway-of-blood-en | `kb/books/highway-of-blood-en/locations/benson-house.json` | житель «Питер Бенсон»: «…вьями Робом (19), Дэвидом (22) и Питером-младшим (25); жена умерла при родах Роба за несколько лет до переезда в Абаттуар, и о…» | low |
| highway-of-blood-en | `kb/books/highway-of-blood-en/locations/bensons-hardware.json` | житель «Питер Бенсон»: «…вьями Робом (19), Дэвидом (22) и Питером-младшим (25); жена умерла при родах Роба за несколько лет до переезда в Абаттуар, и о…» | low |
| highway-of-blood-en | `kb/books/highway-of-blood-en/locations/hackett-road.json` | житель «Арчибальд Смит»: «…(Cw). Стал парикмахером около восемнадцати лет назад, когда умер его отец Том. Через десять минут с Арчи сыщики делают прове…» | low |
| highway-of-blood-en | `kb/books/highway-of-blood-en/locations/kellys-drugs.json` | житель «Гарольд Келли»: «…ь из Кореи, в 1954 году открыл аптеку с женой Хелен, но она умерла вскоре после переезда в Абаттуар. Дастбилли сильно не любит…» | low |
| … | | ещё 146 — в `findings.json` | |

### `form_of` у именованной особи (персонаж или особь сценария) — должно быть `instance_of` — 27

Проверка `relations.form_of_instance`; решения: Р-82, Р-79. Исправление: полуавто: у персонажей — замена типа; у существ книг — чтение.

По книгам: children-of-fear-en — 2, convicts-tol-06-en — 1, lokhmotya-korolya-ru — 1, london-3-mythos-london-en — 2, masks-of-nyarlathotep-en — 3, nameless-horrors-en — 1, park-razvlecheniy-ru — 1, second-amphora-en — 1, starfall-en — 1, ten-nad-providensom-ru — 2, thing-torments-poet-en — 1, time-to-harvest-1-en — 3, time-to-harvest-6-en — 1, tri-koshmarnykh-vechera-ru — 5, tsarstvo-terrora-ru — 1, wwc-covert-actions-en — 1

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| children-of-fear-en | `kb/books/children-of-fear-en/creatures/feast-seven-sisters-human-form.json` | существо книги: `form_of` → «Семь Сестёр (облик демона)» — особь или разновидность? | low |
| children-of-fear-en | `kb/books/children-of-fear-en/creatures/spirits-sisirama.json` | существо книги: `form_of` → «Мордиггиан» — особь или разновидность? | low |
| convicts-tol-06-en | `kb/books/convicts-tol-06-en/creatures/quicklime-zombies.json` | существо книги: `form_of` → «Зомби» — особь или разновидность? | low |
| lokhmotya-korolya-ru | `kb/books/lokhmotya-korolya-ru/creatures/carcosa-montague-edwards-unspeakable-possessor.json` | существо книги: `form_of` → «Монтегю Эдвардс» — особь или разновидность? | low |
| london-3-mythos-london-en | `kb/books/london-3-mythos-london-en/creatures/elder-things-of-the-great-white-space.json` | существо книги: `form_of` → «Старец» — особь или разновидность? | low |
| london-3-mythos-london-en | `kb/books/london-3-mythos-london-en/creatures/swale-zombie.json` | существо книги: `form_of` → «Зомби» — особь или разновидность? | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/creatures/dream-dingoes.json` | существо книги: `form_of` → «Динго Грогана» — особь или разновидность? | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/creatures/million-favored-ones-leeches.json` | существо книги: `form_of` → «Миллион избранных» — особь или разновидность? | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/creatures/spawn-of-nyarlathotep-mother-aspect.json` | существо книги: `form_of` → «Отродье Ньярлатхотепа: облик отца» — особь или разновидность? | low |
| nameless-horrors-en | `kb/books/nameless-horrors-en/creatures/house-that-was-hawkes.json` | существо книги: `form_of` → «Астон Хоукс» — особь или разновидность? | low |
| park-razvlecheniy-ru | `kb/books/park-razvlecheniy-ru/creatures/dukh-abrakhama.json` | существо книги: `form_of` → «Абрахам Перрис» — особь или разновидность? | low |
| second-amphora-en | `kb/books/second-amphora-en/characters/abdul-kaisher.json` | персонаж: `form_of` → «Джинн («Вторая амфора»)» | high |
| starfall-en | `kb/books/starfall-en/creatures/dream-eater.json` | существо книги: `form_of` → «Филип Гейнор» — особь или разновидность? | low |
| ten-nad-providensom-ru | `kb/books/ten-nad-providensom-ru/creatures/ibnhotep-human-form.json` | существо книги: `form_of` → «Ибнхотеп» — особь или разновидность? | low |
| ten-nad-providensom-ru | `kb/books/ten-nad-providensom-ru/creatures/ibnhotep-protoshoggoths.json` | существо книги: `form_of` → «Ибнхотеп» — особь или разновидность? | low |
| thing-torments-poet-en | `kb/books/thing-torments-poet-en/creatures/kekkan-noaru-tan-bo.json` | существо книги: `form_of` → «Старец» — особь или разновидность? | low |
| time-to-harvest-1-en | `kb/books/time-to-harvest-1-en/creatures/mi-go-computer.json` | существо книги: `form_of` → «Ми-го» — особь или разновидность? | low |
| time-to-harvest-1-en | `kb/books/time-to-harvest-1-en/creatures/mi-go-librarian.json` | существо книги: `form_of` → «Ми-го» — особь или разновидность? | low |
| time-to-harvest-1-en | `kb/books/time-to-harvest-1-en/creatures/mi-go-worker.json` | существо книги: `form_of` → «Ми-го» — особь или разновидность? | low |
| time-to-harvest-6-en | `kb/books/time-to-harvest-6-en/creatures/mi-go-shoggoth.json` | существо книги: `form_of` → «Шоггот» — особь или разновидность? | low |
| tri-koshmarnykh-vechera-ru | `kb/books/tri-koshmarnykh-vechera-ru/creatures/pieces-golova.json` | существо книги: `form_of` → «Куски и Фрагменты, ожившие части тела» — особь или разновидность? | low |
| tri-koshmarnykh-vechera-ru | `kb/books/tri-koshmarnykh-vechera-ru/creatures/pieces-nogi.json` | существо книги: `form_of` → «Куски и Фрагменты, ожившие части тела» — особь или разновидность? | low |
| tri-koshmarnykh-vechera-ru | `kb/books/tri-koshmarnykh-vechera-ru/creatures/pieces-ruki.json` | существо книги: `form_of` → «Куски и Фрагменты, ожившие части тела» — особь или разновидность? | low |
| tri-koshmarnykh-vechera-ru | `kb/books/tri-koshmarnykh-vechera-ru/creatures/pieces-tulovishche.json` | существо книги: `form_of` → «Куски и Фрагменты, ожившие части тела» — особь или разновидность? | low |
| tri-koshmarnykh-vechera-ru | `kb/books/tri-koshmarnykh-vechera-ru/creatures/pieces-vnutrennosti.json` | существо книги: `form_of` → «Куски и Фрагменты, ожившие части тела» — особь или разновидность? | low |
| tsarstvo-terrora-ru | `kb/books/tsarstvo-terrora-ru/creatures/seed-bastille-thing.json` | существо книги: `form_of` → «Итакуа» — особь или разновидность? | low |
| wwc-covert-actions-en | `kb/books/wwc-covert-actions-en/creatures/adlet.json` | существо книги: `form_of` → «Упырь» — особь или разновидность? | low |

### Здание названо именем человека или с псевдонимом «Семья …» — 2

Проверка `relations.house_named`; решения: Р-82, Р-143. Исправление: чтение: новое название «Дом …», старое — в `corrections`.

По книгам: chernovodnyy-ruchey-ru — 1, masks-of-nyarlathotep-en — 1

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| chernovodnyy-ruchey-ru | `kb/books/chernovodnyy-ruchey-ru/locations/blackwater-vinokurnya-karmodi.json` | название «Винокурня Кармоди» | medium |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/locations/england-blue-pyramid-lift.json` | название «Лифт» | medium |

### Повтор одного id в списке записи (`refs`, `residents`, `members` и т. п.) — 5

Проверка `relations.list_dup`; решения: Р-30. Исправление: авто: да — убрать повтор (при разных `note` — объединить).

По книгам: _общие — 4, time-to-harvest-1-en — 1

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| _общие | `kb/characters/mordecai-oleary.json` | `relations`: coc:character:danny-obannion (works_for) ×2 | high |
| _общие | `kb/characters/niall-okeeffe.json` | `relations`: coc:character:mordecai-oleary (works_for) ×2 | high |
| _общие | `kb/locations/arkham-716-hogans-bakery.json` | `residents`: coc:character:mordecai-oleary ×2 | high |
| _общие | `kb/organizations/obannion-organization.json` | `members`: coc:character:mordecai-oleary ×2 | high |
| time-to-harvest-1-en | `kb/books/time-to-harvest-1-en/organizations/federated-oil-and-chemical.json` | `members`: time-to-harvest-3-en/character/michael-abelard ×2 | high |

## Двойники (Р-154)

### Записи одного вида с одинаковым названием в разных книгах (или книга + общая), без `same_as` — 64

Проверка `twins.cross_book`; решения: Р-154, Р-80, Р-99. Исправление: чтение: общая запись или законное совпадение имён (Р-99).

По книгам: _общие — 9, arkham-en — 3, bless-the-beast-and-children-ru — 2, convicts-cthulhu-en — 2, dead-light-en — 1, dveri-vo-tmu-ru — 2, gothic-by-gaslight-en — 1, griby-s-yuggota-ru — 1, hellouin-v-danviche-ru — 1, highway-of-blood-en — 3, hotoe-book-3-en — 1, hotoe-book-4-en — 2, innsmouth-terror-en — 1, kanikuly-v-innsmute-ru — 1, keepers-companion-en — 1, kogda-zazhigayutsya-kostry-ru — 1, lightless-beacon-ru — 1, lokhmotya-korolya-ru — 1, odno-nebolshoe-deltse-ru — 1, pobeg-iz-innsmuta-ru — 1, shadows-of-leningrad-en — 7, star-on-the-shore-en — 2, time-to-harvest-1-en — 2, time-to-harvest-2-en — 3, wwc-cold-war-en — 14

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| _общие | `kb/characters/stephen-hurst.json` | character «стивен херст» (ru) в 2 книгах: coc:character:stephen-hurst (_общие); pobeg-iz-innsmuta-ru/character/stiven-kherst (pobeg-iz-innsmuta-ru) | medium |
| _общие | `kb/creatures/horse-of-the-invisible.json` | creature «незримый конь» (ru) в 2 книгах: coc:creature:horse-of-the-invisible (_общие); mify-hastura-ru/creature/unseen-horse (mify-hastura-ru) | medium |
| _общие | `kb/locations/eagle-lake.json` | location «eagle lake» (en) в 2 книгах: coc:location:eagle-lake (_общие); fears-sharp-little-needles-en/location/pulvis-eagle-lake-lake (fears-sharp-little-needles-en) | medium |
| _общие | `kb/rules/kc-introduction.json` | rule «introduction» (en) в 6 книгах: coc:rule:kc-introduction (_общие); nameless-horrors-en/rule/nameless-horrors-introduction (nameless-horrors-en); wwc-cold-war-en/rule/introduction (wwc-cold-war-en); wwc-london-en/rule/introduction (wwc-london-en); wwc-our-american-cousins-en/rule/introduction (wwc-our-american-cousins-en); wwc-section-46-en/rule/introduction (wwc-section-46-en) | medium |
| _общие | `kb/rules/kc-skills.json` | rule «skills» (en) в 2 книгах: coc:rule:kc-skills (_общие); hotoe-book-4-en/rule/campaign-conversion-skills (hotoe-book-4-en) | medium |
| _общие | `kb/creatures/horig.json` | creature «horig» (en) в 2 книгах: coc:creature:horig (_общие); temnye-veka-tri-stsenariya-ru/creature/esewald-horig (temnye-veka-tri-stsenariya-ru); уже связаны: relations.target | low |
| _общие | `kb/creatures/pucel.json` | creature «pucel» (en) в 2 книгах: coc:creature:pucel (_общие); temnye-veka-tri-stsenariya-ru/creature/esewald-pucel (temnye-veka-tri-stsenariya-ru); уже связаны: relations.target | low |
| _общие | `kb/rules/pushing-the-roll.json` | rule «повторная проверка» (ru) в 2 книгах: coc:rule:pushing-the-roll (_общие); hotoe-book-4-en/rule/campaign-pushing-the-roll (hotoe-book-4-en); уже связаны: refs | low |
| _общие | `kb/rules/spending-luck.json` | rule «пункты удачи» (ru) в 2 книгах: coc:rule:spending-luck (_общие); hotoe-book-4-en/rule/campaign-spending-luck-points (hotoe-book-4-en); уже связаны: refs | low |
| arkham-en | `kb/books/arkham-en/characters/generic-hotel-staff.json` | character «hotel staff» (en) в 2 книгах: arkham-en/character/generic-hotel-staff (arkham-en); children-of-fear-en/character/appendix-hotel-staff (children-of-fear-en) | medium |
| arkham-en | `kb/books/arkham-en/characters/northside-lucy-james.json` | character «люси джеймс» (ru) в 2 книгах: arkham-en/character/northside-lucy-james (arkham-en); pobeg-iz-innsmuta-ru/character/lyusi-dzheyms (pobeg-iz-innsmuta-ru) | medium |
| arkham-en | `kb/books/arkham-en/characters/generic-ruffian.json` | character «ruffian» (en) в 2 книгах: arkham-en/character/generic-ruffian (arkham-en); children-of-fear-en/character/appendix-ruffian (children-of-fear-en) | low |
| bless-the-beast-and-children-ru | `kb/books/bless-the-beast-and-children-ru/characters/salli.json` | character «салли» (ru) в 3 книгах: bless-the-beast-and-children-ru/character/salli (bless-the-beast-and-children-ru); kanikuly-v-innsmute-ru/character/salli (kanikuly-v-innsmute-ru); starfall-en/character/sally (starfall-en) | low |
| bless-the-beast-and-children-ru | `kb/books/bless-the-beast-and-children-ru/characters/salli.json` | character «sally» (en) в 2 книгах: bless-the-beast-and-children-ru/character/salli (bless-the-beast-and-children-ru); starfall-en/character/sally (starfall-en) | low |
| convicts-cthulhu-en | `kb/books/convicts-cthulhu-en/locations/parramatta-hospital.json` | location «больница парраматты» (ru) в 2 книгах: convicts-cthulhu-en/location/parramatta-hospital (convicts-cthulhu-en); convicts-tol-11-en/location/parramatta-hospital (convicts-tol-11-en) | medium |
| convicts-cthulhu-en | `kb/books/convicts-cthulhu-en/rules/indigenous-investigators.json` | rule «сыщики-аборигены» (ru) в 2 книгах: convicts-cthulhu-en/rule/indigenous-investigators (convicts-cthulhu-en); convicts-tol-05-en/rule/indigenous-investigators (convicts-tol-05-en) | medium |
| dead-light-en | `kb/books/dead-light-en/locations/chalice-well.json` | location «колодец» (ru) в 2 книгах: dead-light-en/location/chalice-well (dead-light-en); starter-edge-of-darkness-ru/location/well (starter-edge-of-darkness-ru) | medium |
| dveri-vo-tmu-ru | `kb/books/dveri-vo-tmu-ru/characters/darkness-john-brown.json` | character «джон браун» (ru) в 2 книгах: dveri-vo-tmu-ru/character/darkness-john-brown (dveri-vo-tmu-ru); za-zakrytymi-dveryami-ru/character/john-brown (za-zakrytymi-dveryami-ru) | medium |
| dveri-vo-tmu-ru | `kb/books/dveri-vo-tmu-ru/locations/lake-clearing.json` | location «clearing» (en) в 2 книгах: dveri-vo-tmu-ru/location/lake-clearing (dveri-vo-tmu-ru); keepers-companion-en/location/little-miracles-clearing (keepers-companion-en) | medium |
| gothic-by-gaslight-en | `kb/books/gothic-by-gaslight-en/handouts/handout-1-hydes-revenge.json` | handout «handout #1» (en) в 5 книгах: gothic-by-gaslight-en/handout/handout-1-hydes-revenge (gothic-by-gaslight-en); gothic-by-gaslight-en/handout/handout-1-londinium-press (gothic-by-gaslight-en); highway-of-blood-en/handout/handout-01-abattoir-map (highway-of-blood-en); star-on-the-shore-en/handout/handout-1-podium-inscription (star-on-the-shore-en); starfall-en/handout/handout-1-missing-reporter-found (starfall-en); the-dare-en/handout/handout-1-grimoire-page (the-dare-en) | low |
| griby-s-yuggota-ru | `kb/books/griby-s-yuggota-ru/creatures/sands-byakhee.json` | creature «byakhee» (en) в 3 книгах: griby-s-yuggota-ru/creature/sands-byakhee (griby-s-yuggota-ru); lokhmotya-korolya-ru/creature/milan-byakhee (lokhmotya-korolya-ru); star-on-the-shore-en/creature/abyss-byakhee (star-on-the-shore-en) | medium |
| hellouin-v-danviche-ru | `kb/books/hellouin-v-danviche-ru/characters/edit.json` | character «эдит» (ru) в 2 книгах: hellouin-v-danviche-ru/character/edit (hellouin-v-danviche-ru); osobnyaki-bezumiya-ru/character/memphis-edith (osobnyaki-bezumiya-ru) | low |
| highway-of-blood-en | `kb/books/highway-of-blood-en/characters/archie-smith.json` | character «арчибальд смит» (ru) в 2 книгах: highway-of-blood-en/character/archie-smith (highway-of-blood-en); karnaval-bezumiya-ru/character/archibald-smit (karnaval-bezumiya-ru) | medium |
| highway-of-blood-en | `kb/books/highway-of-blood-en/handouts/handout-09-dustbilly-car.json` | handout «handout #9» (en) в 2 книгах: highway-of-blood-en/handout/handout-09-dustbilly-car (highway-of-blood-en); wwc-covert-actions-en/handout/puddles-handout-9-emily-photo (wwc-covert-actions-en) | low |
| highway-of-blood-en | `kb/books/highway-of-blood-en/handouts/handout-10-luxury-car.json` | handout «handout #10» (en) в 2 книгах: highway-of-blood-en/handout/handout-10-luxury-car (highway-of-blood-en); wwc-covert-actions-en/handout/puddles-handout-10-open-ticket-envelope (wwc-covert-actions-en) | low |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/creatures/belgrade-dark-young.json` | creature «dark young of shub-niggurath» (en) в 2 книгах: hotoe-book-3-en/creature/belgrade-dark-young (hotoe-book-3-en); time-to-harvest-4-en/creature/dark-young-ep4 (time-to-harvest-4-en) | medium |
| hotoe-book-4-en | `kb/books/hotoe-book-4-en/characters/charles-drake.json` | character «чарльз дрейк» (ru) в 2 книгах: hotoe-book-4-en/character/charles-drake (hotoe-book-4-en); pobeg-iz-innsmuta-ru/character/charlz-dreyk (pobeg-iz-innsmuta-ru) | medium |
| hotoe-book-4-en | `kb/books/hotoe-book-4-en/characters/bill-the-cabbie.json` | character «билл» (ru) в 2 книгах: hotoe-book-4-en/character/bill-the-cabbie (hotoe-book-4-en); kanikuly-v-innsmute-ru/character/bill (kanikuly-v-innsmute-ru) | low |
| innsmouth-terror-en | `kb/books/innsmouth-terror-en/creatures/deep-one.json` | creature «deep one» (en) в 2 книгах: innsmouth-terror-en/creature/deep-one (innsmouth-terror-en); time-to-harvest-3-en/creature/deep-one (time-to-harvest-3-en) | medium |
| kanikuly-v-innsmute-ru | `kb/books/kanikuly-v-innsmute-ru/characters/uilyam.json` | character «уильям» (ru) в 2 книгах: kanikuly-v-innsmute-ru/character/uilyam (kanikuly-v-innsmute-ru); lechebnitsa-ru/character/uilyam (lechebnitsa-ru) | low |
| keepers-companion-en | `kb/books/keepers-companion-en/locations/puzzler-dooley-house.json` | location «дом дули» (ru) в 2 книгах: keepers-companion-en/location/puzzler-dooley-house (keepers-companion-en); new-tales-miskatonic-valley-2e-en/location/dooley-house (new-tales-miskatonic-valley-2e-en) | medium |
| kogda-zazhigayutsya-kostry-ru | `kb/books/kogda-zazhigayutsya-kostry-ru/handouts/vvodnaya-dlya-igrokov.json` | handout «вводная для игроков» (ru) в 2 книгах: kogda-zazhigayutsya-kostry-ru/handout/vvodnaya-dlya-igrokov (kogda-zazhigayutsya-kostry-ru); pod-zemlyoy-i-nad-zemlyoy-ru/handout/vvodnaya-dlya-igrokov (pod-zemlyoy-i-nad-zemlyoy-ru) | low |
| lightless-beacon-ru | `kb/books/lightless-beacon-ru/characters/artist.json` | character «эдмунд хейл» (ru) в 2 книгах: lightless-beacon-ru/character/artist (lightless-beacon-ru); pax-cthuliana-ru/character/edmund-kheyl (pax-cthuliana-ru) | medium |
| lokhmotya-korolya-ru | `kb/books/lokhmotya-korolya-ru/characters/drakmar-porters.json` | character «носильщики» (ru) в 2 книгах: lokhmotya-korolya-ru/character/drakmar-porters (lokhmotya-korolya-ru); pogonya-v-poezde-ru/character/nosilshchiki (pogonya-v-poezde-ru) | low |
| odno-nebolshoe-deltse-ru | `kb/books/odno-nebolshoe-deltse-ru/characters/boston-police.json` | character «полицейские» (ru) в 2 книгах: odno-nebolshoe-deltse-ru/character/boston-police (odno-nebolshoe-deltse-ru); zabyvayushchiysya-ru/character/politseyskie (zabyvayushchiysya-ru) | low |
| pobeg-iz-innsmuta-ru | `kb/books/pobeg-iz-innsmuta-ru/characters/tomas-martin.json` | character «томас мартин» (ru) в 2 книгах: pobeg-iz-innsmuta-ru/character/tomas-martin (pobeg-iz-innsmuta-ru); starfall-en/character/thomas-martin (starfall-en) | medium |
| shadows-of-leningrad-en | `kb/books/shadows-of-leningrad-en/handouts/handout-a-arkham-advertiser.json` | handout «player handout a» (en) в 2 книгах: shadows-of-leningrad-en/handout/handout-a-arkham-advertiser (shadows-of-leningrad-en); sny-o-yaponii-ru/handout/japan-handout-a-invitation (sny-o-yaponii-ru) | low |
| shadows-of-leningrad-en | `kb/books/shadows-of-leningrad-en/handouts/handout-b-kamzanov-telegram.json` | handout «player handout b» (en) в 2 книгах: shadows-of-leningrad-en/handout/handout-b-kamzanov-telegram (shadows-of-leningrad-en); sny-o-yaponii-ru/handout/japan-handout-b-library (sny-o-yaponii-ru) | low |
| shadows-of-leningrad-en | `kb/books/shadows-of-leningrad-en/handouts/handout-c-police-notes.json` | handout «player handout c» (en) в 2 книгах: shadows-of-leningrad-en/handout/handout-c-police-notes (shadows-of-leningrad-en); sny-o-yaponii-ru/handout/japan-handout-c-veronica-room (sny-o-yaponii-ru) | low |
| shadows-of-leningrad-en | `kb/books/shadows-of-leningrad-en/handouts/handout-d-one-happy-family.json` | handout «player handout d» (en) в 2 книгах: shadows-of-leningrad-en/handout/handout-d-one-happy-family (shadows-of-leningrad-en); sny-o-yaponii-ru/handout/japan-handout-d-fuji (sny-o-yaponii-ru) | low |
| shadows-of-leningrad-en | `kb/books/shadows-of-leningrad-en/handouts/handout-e-they-live.json` | handout «player handout e» (en) в 2 книгах: shadows-of-leningrad-en/handout/handout-e-they-live (shadows-of-leningrad-en); sny-o-yaponii-ru/handout/japan-handout-e-naushua (sny-o-yaponii-ru) | low |
| shadows-of-leningrad-en | `kb/books/shadows-of-leningrad-en/handouts/handout-f-temple-map.json` | handout «player handout f» (en) в 2 книгах: shadows-of-leningrad-en/handout/handout-f-temple-map (shadows-of-leningrad-en); sny-o-yaponii-ru/handout/japan-handout-f-forest-sign (sny-o-yaponii-ru) | low |
| shadows-of-leningrad-en | `kb/books/shadows-of-leningrad-en/handouts/handout-g-mikhail-note.json` | handout «player handout g» (en) в 2 книгах: shadows-of-leningrad-en/handout/handout-g-mikhail-note (shadows-of-leningrad-en); sny-o-yaponii-ru/handout/japan-handout-g-dead-investigators (sny-o-yaponii-ru) | low |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/handouts/handout-2-postcard.json` | handout «handout #2» (en) в 2 книгах: star-on-the-shore-en/handout/handout-2-postcard (star-on-the-shore-en); starfall-en/handout/handout-2-dreaming-disease-outbreak (starfall-en) | low |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/items/sigillum-tempus-incense.json` | item «incense» (en) в 2 книгах: star-on-the-shore-en/item/sigillum-tempus-incense (star-on-the-shore-en); vernissage-en/item/incense (vernissage-en) | low |
| time-to-harvest-1-en | `kb/books/time-to-harvest-1-en/creatures/mi-go-scientist.json` | creature «mi-go scientist» (en) в 2 книгах: time-to-harvest-1-en/creature/mi-go-scientist (time-to-harvest-1-en); time-to-harvest-4-en/creature/mi-go-scientist-ep4 (time-to-harvest-4-en) | medium |
| time-to-harvest-1-en | `kb/books/time-to-harvest-1-en/creatures/mi-go-soldier.json` | creature «mi-go soldier» (en) в 2 книгах: time-to-harvest-1-en/creature/mi-go-soldier (time-to-harvest-1-en); time-to-harvest-4-en/creature/mi-go-soldier-ep4 (time-to-harvest-4-en) | medium |
| time-to-harvest-2-en | `kb/books/time-to-harvest-2-en/handouts/harvest-papers-10.json` | handout «harvest papers 10» (en) в 2 книгах: time-to-harvest-2-en/handout/harvest-papers-10 (time-to-harvest-2-en); time-to-harvest-3-en/handout/harvest-papers-10-mi-go-sketch (time-to-harvest-3-en) | low |
| time-to-harvest-2-en | `kb/books/time-to-harvest-2-en/handouts/harvest-papers-11.json` | handout «harvest papers 11» (en) в 2 книгах: time-to-harvest-2-en/handout/harvest-papers-11 (time-to-harvest-2-en); time-to-harvest-3-en/handout/harvest-papers-11-interview-transcript (time-to-harvest-3-en) | low |
| time-to-harvest-2-en | `kb/books/time-to-harvest-2-en/handouts/harvest-papers-12.json` | handout «harvest papers 12» (en) в 2 книгах: time-to-harvest-2-en/handout/harvest-papers-12 (time-to-harvest-2-en); time-to-harvest-3-en/handout/harvest-papers-12-dubois-notebook (time-to-harvest-3-en) | low |
| wwc-cold-war-en | `kb/books/wwc-cold-war-en/rules/africa.json` | rule «africa» (en) в 2 книгах: wwc-cold-war-en/rule/africa (wwc-cold-war-en); wwc-our-american-cousins-en/rule/africa (wwc-our-american-cousins-en) | medium |
| wwc-cold-war-en | `kb/books/wwc-cold-war-en/rules/disguises-and-cover-identities.json` | rule «маскировка и легенды» (ru) в 2 книгах: wwc-cold-war-en/rule/disguises-and-cover-identities (wwc-cold-war-en); wwc-section-46-en/rule/disguises-and-cover-identities (wwc-section-46-en) | medium |
| wwc-cold-war-en | `kb/books/wwc-cold-war-en/rules/quick-fire-method-of-investigator-creation.json` | rule «quick-fire method of investigator creation» (en) в 2 книгах: wwc-cold-war-en/rule/quick-fire-method-of-investigator-creation (wwc-cold-war-en); wwc-london-en/rule/quick-fire-method-of-investigator-creation (wwc-london-en) | medium |
| wwc-cold-war-en | `kb/books/wwc-cold-war-en/rules/step-four-identity-and-name.json` | rule «step four: identity and name» (en) в 2 книгах: wwc-cold-war-en/rule/step-four-identity-and-name (wwc-cold-war-en); wwc-london-en/rule/step-four-identity-and-name (wwc-london-en) | medium |
| wwc-cold-war-en | `kb/books/wwc-cold-war-en/rules/step-three-other-attributes.json` | rule «step three: other attributes» (en) в 2 книгах: wwc-cold-war-en/rule/step-three-other-attributes (wwc-cold-war-en); wwc-london-en/rule/step-three-other-attributes (wwc-london-en) | medium |
| wwc-cold-war-en | `kb/books/wwc-cold-war-en/rules/adapting-call-of-cthulhu-investigators.json` | rule «adapting call of cthulhu investigators» (en) в 2 книгах: wwc-cold-war-en/rule/adapting-call-of-cthulhu-investigators (wwc-cold-war-en); wwc-london-en/rule/adapting-call-of-cthulhu-investigators (wwc-london-en); уже связаны: refs | low |
| wwc-cold-war-en | `kb/books/wwc-cold-war-en/rules/angola.json` | rule «angola» (en) в 2 книгах: wwc-cold-war-en/rule/angola (wwc-cold-war-en); wwc-our-american-cousins-en/rule/angola (wwc-our-american-cousins-en); уже связаны: refs | low |
| wwc-cold-war-en | `kb/books/wwc-cold-war-en/rules/beyond-top-secret.json` | rule «beyond top secret» (en) в 2 книгах: wwc-cold-war-en/rule/beyond-top-secret (wwc-cold-war-en); wwc-our-american-cousins-en/rule/beyond-top-secret-usa (wwc-our-american-cousins-en); уже связаны: refs | low |
| wwc-cold-war-en | `kb/books/wwc-cold-war-en/rules/colours-out-of-space.json` | rule «colours out of space» (en) в 2 книгах: wwc-cold-war-en/rule/colours-out-of-space (wwc-cold-war-en); wwc-our-american-cousins-en/rule/colours-out-of-space-usa (wwc-our-american-cousins-en); уже связаны: refs | low |
| wwc-cold-war-en | `kb/books/wwc-cold-war-en/rules/indonesia.json` | rule «indonesia» (en) в 2 книгах: wwc-cold-war-en/rule/indonesia (wwc-cold-war-en); wwc-our-american-cousins-en/rule/indonesia (wwc-our-american-cousins-en); уже связаны: refs | low |
| … | | ещё 4 — в `findings.json` | |

### Записи одного вида с одинаковым названием внутри одной книги — 28

Проверка `twins.same_book`; решения: Р-154. Исправление: чтение: слить или переименовать.

По книгам: _общие — 7, cursed-idol-of-manco-capac-en — 1, fears-sharp-little-needles-en — 6, gothic-by-gaslight-en — 1, griby-s-yuggota-ru — 1, hotoe-book-3-en — 1, hotoe-book-4-en — 2, mts-kharkov-37-ru — 4, petersens-abominations-en — 1, pulp-cthulhu-en — 1, tri-koshmarnykh-vechera-ru — 1, viral-en — 1, wwc-london-en — 1

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| _общие | `kb/locations/arkham-137-newsstand.json` | location «newsstand» (en) ×2: coc:location:arkham-137-newsstand; coc:location:arkham-437-a-newsstand | low |
| _общие | `kb/occupations/convicts-marine.json` | occupation «marine» (en) ×2: coc:occupation:convicts-marine; coc:occupation:regency-navy-marine | low |
| _общие | `kb/occupations/convicts-merchant.json` | occupation «merchant» (en) ×2: coc:occupation:convicts-merchant; coc:occupation:kupets | low |
| _общие | `kb/rules/dark-ages-setting-a-z-oral-tradition.json` | rule «oral tradition» (en) ×2: coc:rule:dark-ages-setting-a-z-oral-tradition; coc:rule:dark-ages-system-oral-tradition | low |
| _общие | `kb/rules/dark-ages-system-optional-combat-rules.json` | rule «optional rules» (en) ×2: coc:rule:dark-ages-system-optional-combat-rules; coc:rule:dark-ages-system-optional-sanity-rules | low |
| _общие | `kb/rules/malleus-deity-entries.json` | rule «the entries» (en) ×2: coc:rule:malleus-deity-entries; coc:rule:malleus-the-entries | low |
| _общие | `kb/rules/malleus-playing-monsters-effectively.json` | rule «playing monsters effectively» (en) ×2: coc:rule:malleus-playing-monsters-effectively; coc:rule:playing-monsters-effectively | low |
| cursed-idol-of-manco-capac-en | `kb/books/cursed-idol-of-manco-capac-en/scenes/race-travel.json` | scene «scene 1: travel» (en) ×2: cursed-idol-of-manco-capac-en/scene/race-travel; cursed-idol-of-manco-capac-en/scene/travel | medium |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/items/bone-deep-security-footage.json` | item «security camera footage» (en) ×2: fears-sharp-little-needles-en/item/bone-deep-security-footage; fears-sharp-little-needles-en/item/phlebotomy-qwiklab-camera-footage | medium |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/scenes/dissociation-interlude-one.json` | scene «dreamscape interlude» (en) ×2: fears-sharp-little-needles-en/scene/dissociation-interlude-one; fears-sharp-little-needles-en/scene/dissociation-interlude-two | medium |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/scenes/dissociation-investigation-one.json` | scene «investigation» (en) ×2: fears-sharp-little-needles-en/scene/dissociation-investigation-one; fears-sharp-little-needles-en/scene/dissociation-investigation-three | medium |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/scenes/fuel-arrival.json` | scene «setting up the investigator» (en) ×2: fears-sharp-little-needles-en/scene/fuel-arrival; fears-sharp-little-needles-en/scene/fuel-recruiter-suspicions | medium |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/scenes/phlebotomy-jess-bell-clinic.json` | scene «interview, jess bell» (en) ×2: fears-sharp-little-needles-en/scene/phlebotomy-jess-bell-clinic; fears-sharp-little-needles-en/scene/phlebotomy-jess-bell-interview | medium |
| fears-sharp-little-needles-en | `kb/books/fears-sharp-little-needles-en/scenes/poetry-night-return.json` | scene «returning to earth» (en) ×2: fears-sharp-little-needles-en/scene/poetry-night-return; fears-sharp-little-needles-en/scene/poetry-night-returning-to-earth-steps | medium |
| gothic-by-gaslight-en | `kb/books/gothic-by-gaslight-en/handouts/handout-1-hydes-revenge.json` | handout «handout #1» (en) ×2: gothic-by-gaslight-en/handout/handout-1-hydes-revenge; gothic-by-gaslight-en/handout/handout-1-londinium-press | low |
| griby-s-yuggota-ru | `kb/books/griby-s-yuggota-ru/items/bay-call-beast-parchment.json` | item «пергамент с заклинанием призвать/отпустить зверя» (ru) ×2: griby-s-yuggota-ru/item/bay-call-beast-parchment; griby-s-yuggota-ru/item/castle-beast-vellum | medium |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/characters/blackshirt-thugs.json` | character «six blackshirt thugs» (en) ×2: hotoe-book-3-en/character/blackshirt-thugs; hotoe-book-3-en/character/blackshirt-thugs-trieste | medium |
| hotoe-book-4-en | `kb/books/hotoe-book-4-en/characters/brothers-of-the-skin-across-europe.json` | character «brothers of the skin, 12 madman cultists» (en) ×2: hotoe-book-4-en/character/brothers-of-the-skin-across-europe; hotoe-book-4-en/character/brothers-of-the-skin-constantinople | medium |
| hotoe-book-4-en | `kb/books/hotoe-book-4-en/creatures/bluetrain-flesh-creeper.json` | creature «ползучая плоть» (ru) ×2: hotoe-book-4-en/creature/bluetrain-flesh-creeper; hotoe-book-4-en/creature/constantinople-flesh-creeper | medium |
| mts-kharkov-37-ru | `kb/books/mts-kharkov-37-ru/locations/baylenkhov-1a-kladbishche.json` | location «кладбище» (ru) ×2: mts-kharkov-37-ru/location/baylenkhov-1a-kladbishche; mts-kharkov-37-ru/location/chechenka-2-kladbishche | low |
| mts-kharkov-37-ru | `kb/books/mts-kharkov-37-ru/locations/baylenkhov-2-obshchina.json` | location «община» (ru) ×2: mts-kharkov-37-ru/location/baylenkhov-2-obshchina; mts-kharkov-37-ru/location/chechenka-4-obshchina | low |
| mts-kharkov-37-ru | `kb/books/mts-kharkov-37-ru/locations/baylenkhov-4-ambary.json` | location «амбары» (ru) ×2: mts-kharkov-37-ru/location/baylenkhov-4-ambary; mts-kharkov-37-ru/location/yurenkovo-3-ambary | low |
| mts-kharkov-37-ru | `kb/books/mts-kharkov-37-ru/locations/baylenkhov-5-kuznitsa.json` | location «кузница» (ru) ×2: mts-kharkov-37-ru/location/baylenkhov-5-kuznitsa; mts-kharkov-37-ru/location/chechenka-6-kuznitsa | low |
| petersens-abominations-en | `kb/books/petersens-abominations-en/locations/zymedbio-31-staff-lounge-front.json` | location «staff lounge» (en) ×2: petersens-abominations-en/location/zymedbio-31-staff-lounge-front; petersens-abominations-en/location/zymedbio-54-staff-lounge-rear | low |
| pulp-cthulhu-en | `kb/books/pulp-cthulhu-en/scenes/hurricane-aftermath.json` | scene «aftermath» (en) ×2: pulp-cthulhu-en/scene/hurricane-aftermath; pulp-cthulhu-en/scene/hurricane-hotel-aftermath | medium |
| tri-koshmarnykh-vechera-ru | `kb/books/tri-koshmarnykh-vechera-ru/locations/pieces-apartamenty-2-ofis.json` | location «офис» (ru) ×2: tri-koshmarnykh-vechera-ru/location/pieces-apartamenty-2-ofis; tri-koshmarnykh-vechera-ru/location/pieces-morg-4-ofis | low |
| viral-en | `kb/books/viral-en/locations/1e-operating-room.json` | location «operating room» (en) ×2: viral-en/location/1e-operating-room; viral-en/location/1u-operating-room | low |
| wwc-london-en | `kb/books/wwc-london-en/scenes/ca-st-jamess-hall-echo.json` | scene «st jamess hall» (en) ×2: wwc-london-en/scene/ca-st-jamess-hall-echo; wwc-london-en/scene/ca-st-jamess-hall-research | medium |

## Сироты

### Сюжетная запись книги, на которую никто не ссылается и которая сама никуда не ссылается — 4

Проверка `orphans.isolated`; решения: Р-128, Р-132. Исправление: чтение: привязать к сцене/месту или убрать.

По книгам: children-of-fear-en — 1, convicts-cthulhu-en — 1, wwc-covert-actions-en — 2

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| children-of-fear-en | `kb/books/children-of-fear-en/locations/spirits-patna-kumrahar.json` | место в «Патна»: ни входящих, ни исходящих ссылок | low |
| convicts-cthulhu-en | `kb/books/convicts-cthulhu-en/locations/aboriginal-settlements-near-coal-river.json` | место в «Коул-Ривер»: ни входящих, ни исходящих ссылок | low |
| wwc-covert-actions-en | `kb/books/wwc-covert-actions-en/locations/unclean-lubyanka.json` | место в «Москва»: ни входящих, ни исходящих ссылок | low |
| wwc-covert-actions-en | `kb/books/wwc-covert-actions-en/locations/unclean-uk-embassy.json` | место в «Москва»: ни входящих, ни исходящих ссылок | low |

### Документ, предмет или организация книги, на которые никто не ссылается (сами ссылаются только на место или людей) — 8

Проверка `orphans.unused`; решения: Р-128, Р-133. Исправление: чтение: найти сцену или шаг сценария, где его дают, и сослаться оттуда.

По книгам: investigator-handbook-ru — 8

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| investigator-handbook-ru | `kb/books/investigator-handbook-ru/organizations/13th-south.json` | organization: ни сцена, ни сценарий, ни другая запись на него не ссылаются; сам ведёт на 6 записей (coc:location:lower-manhattan, coc:occupation:brodyaga, coc:occupation:detektiv-politsii…) | low |
| investigator-handbook-ru | `kb/books/investigator-handbook-ru/organizations/novem-angeli.json` | organization: ни сцена, ни сценарий, ни другая запись на него не ссылаются; сам ведёт на 2 записей (investigator-handbook-ru/character/daniel-skomorovsky, investigator-handbook-ru/character/svainung-svei) | low |
| investigator-handbook-ru | `kb/books/investigator-handbook-ru/organizations/ratcheds-children.json` | organization: ни сцена, ни сценарий, ни другая запись на него не ссылаются; сам ведёт на 4 записей (coc:location:arkham-sanitarium, coc:rule:ih-experienced-investigators, investigator-handbook-ru/character/douglas-lee-hakston…) | low |
| investigator-handbook-ru | `kb/books/investigator-handbook-ru/organizations/resurrectionists.json` | organization: ни сцена, ни сценарий, ни другая запись на него не ссылаются; сам ведёт на 19 записей (coc:occupation:bibliotekar, coc:occupation:butleger-golovorez, coc:occupation:chastnyy-syshchik…) | low |
| investigator-handbook-ru | `kb/books/investigator-handbook-ru/organizations/skt-research-division.json` | organization: ни сцена, ни сценарий, ни другая запись на него не ссылаются; сам ведёт на 15 записей (coc:occupation:dikar-chlen-plemeni, coc:occupation:fermer, coc:occupation:foto-ili-kinoreporter…) | low |
| investigator-handbook-ru | `kb/books/investigator-handbook-ru/organizations/strange-but-true.json` | organization: ни сцена, ни сценарий, ни другая запись на него не ссылаются; сам ведёт на 9 записей (coc:occupation:chastnyy-syshchik, coc:occupation:fotograf, coc:occupation:parapsikholog…) | low |
| investigator-handbook-ru | `kb/books/investigator-handbook-ru/organizations/wraths-circus-of-wonders.json` | organization: ни сцена, ни сценарий, ни другая запись на него не ссылаются; сам ведёт на 10 записей (coc:occupation:artist, coc:occupation:bokser-borets, coc:occupation:brodyaga…) | low |
| investigator-handbook-ru | `kb/books/investigator-handbook-ru/organizations/ypres-sweepers.json` | organization: ни сцена, ни сценарий, ни другая запись на него не ссылаются; сам ведёт на 7 записей (coc:occupation:brodyaga, coc:occupation:inzhener, coc:occupation:soldat…) | low |

## Номера мест в тексте без ссылки

### В описании места или сцены назван номер места того же города, а ссылки на это место нет — 52

Проверка `text_refs.number`; решения: Р-30, Р-78. Исправление: полуавто: добавить id в `refs` по номеру (числа из 3+ цифр почти всегда верны).

По книгам: _общие — 1, children-of-fear-en — 9, griby-s-yuggota-ru — 1, highway-of-blood-en — 5, hotoe-book-3-en — 6, hotoe-book-4-en — 1, howl-of-the-chimeras-en — 2, lark-in-a-cage-en — 1, london-3-mythos-london-en — 7, masks-of-nyarlathotep-en — 13, star-on-the-shore-en — 6

| Книга | Файл | Суть | Ув. |
|---|---|---|---|
| _общие | `kb/locations/arkham-104-renforth-residence.json` | «…оме (498, прежде 493, Уэст-Кёрвен-стрит; у Hort — место 103) живёт не Джудит Ренфорт, а з…» → «Дом Эппли» (coc:location:arkham-103-appley-residence) | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/song-peshawar-museum-10-exterior-balcony-door.json` | «…Дверь с внешнего балкона (14) над главным входом внутрь вто…» → «Внешний балкон» (children-of-fear-en/location/song-peshawar-museum-14-exterior-balcony) | medium |
| children-of-fear-en | `kb/books/children-of-fear-en/locations/spirits-patna-agam-kuan.json` | «…ри». Под колодцем — зал с прудом-колодцем пишачей (11), куда ведут девять ходов.…» → «Султанский дворец» (children-of-fear-en/location/spirits-patna-sultan-palace) | low |
| children-of-fear-en | `kb/books/children-of-fear-en/scenes/song-houses-of-wonder.json` | «…охладная гавань: из высокого белого главного зала (18) видны галереи второго этажа (…» → «Главный зал (второй этаж)» (children-of-fear-en/location/song-peshawar-museum-18-main-hall-upper); «Старый город» (children-of-fear-en/location/song-peshawar-old-city) | low |
| children-of-fear-en | `kb/books/children-of-fear-en/scenes/song-houses-of-wonder.json` | «…го главного зала (18) видны галереи второго этажа (17) и боковые галереи первого (4)…» → «Канал реки Кабул» (children-of-fear-en/location/song-peshawar-17-kabul-river-canal); «Верхняя галерея» (children-of-fear-en/location/song-peshawar-museum-17-upstairs-gallery) | low |
| children-of-fear-en | `kb/books/children-of-fear-en/scenes/song-houses-of-wonder.json` | «…ереи второго этажа (17) и боковые галереи первого (4); среди экспонатов бродят неск…» → «Вокзал» (children-of-fear-en/location/song-peshawar-4-railway-station); «Боковые галереи» (children-of-fear-en/location/song-peshawar-museum-4-side-galleries) | low |
| children-of-fear-en | `kb/books/children-of-fear-en/scenes/song-houses-of-wonder.json` | «…ителя. Спросив об «RFM» у молодого клерка у входа (1), сыщики попадают в кабинет (A…» → «Дом губернатора» (children-of-fear-en/location/song-peshawar-1-governor-house); «Вход» (children-of-fear-en/location/song-peshawar-museum-1-entrance) | low |
| children-of-fear-en | `kb/books/children-of-fear-en/scenes/spirits-the-five-fold-tether.json` | «…г которого собирается большинство пишачей Прасада (11). Сыщики, надо надеяться, захо…» → «Сокровище Ашоки (зал под Агам-Куаном)» (children-of-fear-en/location/spirits-mandir-11-ashokas-treasure) | low |
| children-of-fear-en | `kb/books/children-of-fear-en/scenes/spirits-the-five-fold-tether.json` | «…оводить Динеша обратно в штаб фракции Шиталы Деви (4, 5, 6) и присоединиться к поисковому…» → «Баррикады» (children-of-fear-en/location/spirits-mandir-4-barriers) | low |
| children-of-fear-en | `kb/books/children-of-fear-en/scenes/spirits-the-five-fold-tether.json` | «…оводить Динеша обратно в штаб фракции Шиталы Деви (4, 5, 6) и присоединиться к поисковому…» → «Занятые комнаты» (children-of-fear-en/location/spirits-mandir-6-occupied-rooms) | low |
| griby-s-yuggota-ru | `kb/books/griby-s-yuggota-ru/scenes/bay-night-trap.json` | «…копическими руками-клешнями и излучателем; Клешни (4) 25%, 1d6 (схватив, наносит ур…» → «Модель небосвода» (griby-s-yuggota-ru/location/bay-nw-4-heavens-model) | medium |
| highway-of-blood-en | `kb/books/highway-of-blood-en/locations/mines-new-mine-entrance.json` | «…, видимо, хранили снаряжение, остались лишь каски (3), кирки (2) и мешковатые комби…» → «Рудообогатительная фабрика» (highway-of-blood-en/location/mines-ore-processing) | medium |
| highway-of-blood-en | `kb/books/highway-of-blood-en/locations/mines-new-mine-entrance.json` | «…ранили снаряжение, остались лишь каски (3), кирки (2) и мешковатые комбинезоны (5).…» → «Инструментальная будка» (highway-of-blood-en/location/mines-tool-shack) | medium |
| highway-of-blood-en | `kb/books/highway-of-blood-en/locations/mines-tunnel-intersect.json` | «…ся ещё метров на сто и выходит в Змеиные пещеры в месте 3 («Пересечение с шахтой „Уэйле…» → «Рудообогатительная фабрика» (highway-of-blood-en/location/mines-ore-processing) | medium |
| highway-of-blood-en | `kb/books/highway-of-blood-en/locations/caves-conversion-hall.json` | «…Зеркальное отражение Жилища тейхиихан (15b), только без шатров из плоти и…» → «Жилище тейхиихан» (highway-of-blood-en/location/caves-teihiihan-dwelling) | low |
| highway-of-blood-en | `kb/books/highway-of-blood-en/scenes/audience-with-alissya.json` | «…обращения (15c) или во внешнем храмовом комплексе (15e). Приведённые силой. Аль’исса…» → «Храмовый комплекс» (highway-of-blood-en/location/caves-temple-complex) | low |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/locations/zagreb-10-weeping-woman.json` | «…— tide — это связанная, tied, женщина у Мадонны, место 12.)…» → «Мадонна» (hotoe-book-3-en/location/zagreb-12-madonna) | medium |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/locations/zagreb-11-silver-ring.json` | «…невшего серебра. Кольцо нужно ползущему человеку (место 4).…» → «Ползущий человек» (hotoe-book-3-en/location/zagreb-4-crawling-man) | medium |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/locations/zagreb-12-madonna.json` | «…ed — tide, прилив! Это о ней говорила безумная из места 10. Если сыщики спросят о «Том,…» → «Плачущая женщина» (hotoe-book-3-en/location/zagreb-10-weeping-woman) | medium |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/locations/zagreb-4-crawling-man.json` | «…ть здесь». Если показать ему серебряное кольцо из места 11, его глаза наполняются вождел…» → «Серебряное кольцо» (hotoe-book-3-en/location/zagreb-11-silver-ring) | medium |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/locations/zagreb-fortress.json` | «…ста, лишь когда загадка разгадана (см. «Мадонна», место 12), и ведёт их внутрь: двери, р…» → «Мадонна» (hotoe-book-3-en/location/zagreb-12-madonna) | medium |
| hotoe-book-3-en | `kb/books/hotoe-book-3-en/locations/zagreb-the-river.json` | «…я. По реке на льдине уплывает «ползущий человек» (место 4), получив своё кольцо.…» → «Ползущий человек» (hotoe-book-3-en/location/zagreb-4-crawling-man) | medium |
| hotoe-book-4-en | `kb/books/hotoe-book-4-en/scenes/bluetrain-investigator-actions.json` | «…умывальной. Ночью проводник сидит в конце вагона (17), видя все двери. Вагон-рестор…» → «Вагон Кале: место проводника» (hotoe-book-4-en/location/bluetrain-calais-coach-conducteur-seat) | medium |
| howl-of-the-chimeras-en | `kb/books/howl-of-the-chimeras-en/locations/dewar-castle.json` | «…и. Этажи: первый этаж (15 помещений), второй этаж (10), третий этаж (7), подвал (7)…» → «Тропа над обрывом» (howl-of-the-chimeras-en/location/cliff-path) | medium |
| howl-of-the-chimeras-en | `kb/books/howl-of-the-chimeras-en/locations/dewar-castle.json` | «…таж (15 помещений), второй этаж (10), третий этаж (7), подвал (7) и катакомбы под н…» → «Крабовый мыс» (howl-of-the-chimeras-en/location/crab-point) | medium |
| lark-in-a-cage-en | `kb/books/lark-in-a-cage-en/locations/cahill-home.json` | «…регори. На карте Хранителя — «Porter Family Home» (1).…» → «Имперский институт» (hotoe-book-2-en/location/london-imperial-institute); «Канал Гранд-Юнион» (masks-of-nyarlathotep-en/location/england-grand-union-canal) | low |
| london-3-mythos-london-en | `kb/books/london-3-mythos-london-en/scenes/poor-souls-crespo-house.json` | «…рковь Святого Петра на Клеркенуэлл-роуд. Джованни (37) — стройный, темноволосый, вос…» → «Станция «Ватерлоо»» (coc:location:waterloo-station) | low |
| london-3-mythos-london-en | `kb/books/london-3-mythos-london-en/scenes/poor-souls-crespo-house.json` | «…ный, всегда готов распить бутылку вина. Габриэлла (33) — серьёзная, гордится хозяйст…» → «Лондонская библиотека» (masks-of-nyarlathotep-en/location/england-london-library) | low |
| london-3-mythos-london-en | `kb/books/london-3-mythos-london-en/scenes/poor-souls-crespo-house.json` | «…шалившихся детей усмиряет взглядом. Дети — Чезаре (1), Доменико (3), Эрменеджильдо…» → «Имперский институт» (hotoe-book-2-en/location/london-imperial-institute); «Канал Гранд-Юнион» (masks-of-nyarlathotep-en/location/england-grand-union-canal) | low |
| london-3-mythos-london-en | `kb/books/london-3-mythos-london-en/scenes/poor-souls-crespo-house.json` | «…ей усмиряет взглядом. Дети — Чезаре (1), Доменико (3), Эрменеджильдо (4), Ренато (7…» → «Британский музей» (coc:location:british-museum); «Дом Парламента» (coc:location:houses-of-parliament); «Станция «Сент-Панкрас»» (coc:location:st-pancras-station) | low |
| london-3-mythos-london-en | `kb/books/london-3-mythos-london-en/scenes/poor-souls-crespo-house.json` | «…м. Дети — Чезаре (1), Доменико (3), Эрменеджильдо (4), Ренато (7) и Антонио (9) — п…» → «Британский музей» (coc:location:british-museum); «Станция «Юстон»» (coc:location:euston-station); «Новый Скотланд-Ярд» (coc:location:new-scotland-yard); «Отель «Челси Армс»» (hotoe-book-2-en/location/london-chelsea-arms-hotel) | low |
| london-3-mythos-london-en | `kb/books/london-3-mythos-london-en/scenes/poor-souls-crespo-house.json` | «…заре (1), Доменико (3), Эрменеджильдо (4), Ренато (7) и Антонио (9) — постоянно шум…» → «Британский музей» (coc:location:british-museum); «Лондонский университет» (hotoe-book-2-en/location/london-university-of-london) | low |
| london-3-mythos-london-en | `kb/books/london-3-mythos-london-en/scenes/poor-souls-crespo-house.json` | «…нико (3), Эрменеджильдо (4), Ренато (7) и Антонио (9) — постоянно шумят и суетятся.…» → «Квартира Бентли Бернема» (hotoe-book-2-en/location/fez-burnhams-rooms); «Посольство Турции» (hotoe-book-2-en/location/london-turkish-embassy); «Здание Фонда Пэнхью» (masks-of-nyarlathotep-en/location/england-penhew-foundation) | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/locations/america-prospero-house.json` | «…секретаря Кенсингтона — письмо Элиаса из Найроби (№ 11), его найробийские заметки (№…» → «Отель «Таймс-сквер»» (masks-of-nyarlathotep-en/location/america-times-square-hotel) | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/locations/america-prospero-house.json` | «…лиаса из Найроби (№ 11), его найробийские заметки (№ 12) и последние заметки (№ 13).…» → «Нью-Йоркская публичная библиотека» (coc:location:new-york-public-library) | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/locations/america-prospero-house.json` | «…о найробийские заметки (№ 12) и последние заметки (№ 13).…» → «Отель «Мюррей-Хилл»» (masks-of-nyarlathotep-en/location/america-murray-hill-hotel) | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/scenes/america-information-in-room-410.json` | «…убийц): письмо Роджеру Карлайлу от Варена Безара (№ 1); визитная карточка Эдварда Га…» → «Нью-Йоркский университет (кампус Юниверсити-Хайтс)» (masks-of-nyarlathotep-en/location/america-nyu-university-heights) | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/scenes/america-information-in-room-410.json` | «…Безара (№ 1); визитная карточка Эдварда Гавигана (№ 2); пустой коробок спичек из бар…» → «Бронксский зоопарк» (masks-of-nyarlathotep-en/location/america-bronx-zoo) | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/scenes/america-information-in-room-410.json` | «…устой коробок спичек из бара «Спотыкающийся тигр» (№ 3); размытая фотография яхты (№…» → «Стадион «Янки»» (masks-of-nyarlathotep-en/location/america-yankee-stadium) | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/scenes/america-information-in-room-410.json` | «…отыкающийся тигр» (№ 3); размытая фотография яхты (№ 4); визитная карточка «Эмерсон-и…» → «Центральный парк» (coc:location:central-park) | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/scenes/america-information-in-room-410.json` | «…сон-импортс» с именем «Сайлас Н’Кване» на обороте (№ 5); письмо Мириам Атрайт, библио…» → «Медицинский совет штата Нью-Йорк» (masks-of-nyarlathotep-en/location/america-medical-affairs-board) | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/scenes/america-information-in-room-410.json` | «…№ 5); письмо Мириам Атрайт, библиотекаря Гарварда (№ 6); афиша лекции профессора Каул…» → «Редакция La Prensa» (masks-of-nyarlathotep-en/location/america-la-prensa) | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/scenes/america-information-in-room-410.json` | «…еологией в христианском мире» Эндрю Диксона Уайта (№ 7). Последняя улика — знак, выре…» → «Отель «Плаза»» (masks-of-nyarlathotep-en/location/america-plaza-hotel) | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/scenes/america-information-in-room-410.json` | «…Последняя улика — знак, вырезанный на лбу Элиаса (№ 8), — доступна, только если сыщи…» → «Редакция New York Times» (masks-of-nyarlathotep-en/location/america-new-york-times) | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/scenes/america-prospero-house-visit.json` | «…Кении. Вскоре Кенсингтон получил обещанные записи (№ 12). Потом Элиас телеграфировал и…» → «Нью-Йоркская публичная библиотека» (coc:location:new-york-public-library) | low |
| masks-of-nyarlathotep-en | `kb/books/masks-of-nyarlathotep-en/scenes/america-prospero-house-visit.json` | «…дней назад, Элиас оставил Кенсингтону ещё записи (№ 13). Они так путаны и отрывочны,…» → «Отель «Мюррей-Хилл»» (masks-of-nyarlathotep-en/location/america-murray-hill-hotel) | low |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/loc-10-quarry-3.json` | «…даст те же сведения, что и в Гранитной компании (место 7), — пока их не заметит бригад…» → «Гранитная компания Рокпорта» (star-on-the-shore-en/location/loc-7-rockport-granite-company) | medium |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/loc-11-granite-pharmacy.json` | «…громили аптеку. Сюда доставляют «Рокпорт рипорт» (место 39) в те утра, когда она выходит…» → «Редакция «Рокпорт рипорт»» (star-on-the-shore-en/location/loc-39-rockport-report) | medium |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/loc-24-rockport-library.json` | «…мам ничего нет. Сюда доставляют «Рокпорт рипорт» (место 39) в те утра, когда она выходит…» → «Редакция «Рокпорт рипорт»» (star-on-the-shore-en/location/loc-39-rockport-report) | medium |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/loc-5-the-woods-house.json` | «…исьменный стол. Сюда доставляют «Рокпорт рипорт» (место 39) в те утра, когда она выходит…» → «Редакция «Рокпорт рипорт»» (star-on-the-shore-en/location/loc-39-rockport-report) | medium |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/locations/loc-9-quarry-2.json` | «…даст те же сведения, что и в Гранитной компании (место 7), — пока их не заметит бригад…» → «Гранитная компания Рокпорта» (star-on-the-shore-en/location/loc-7-rockport-granite-company) | medium |
| star-on-the-shore-en | `kb/books/star-on-the-shore-en/scenes/star-city-of-rockport.json` | «…том, их избегают — кроме полковника Скотта Холла (место 23). В туннелях пусто, если не с…» → «Мемориальный зал Рокпорта» (star-on-the-shore-en/location/loc-23-rockport-memorial-hall) | medium |
