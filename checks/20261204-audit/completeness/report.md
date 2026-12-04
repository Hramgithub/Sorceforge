# Полнота перенесённых книг — 2026-12-04

Создано `python tools/completeness.py`; база не менялась. Пороги: страница с текстом — от 120 слов; картинка — от 250×250, повторённые на 3+ страницах не считаются.

## Итог по проверкам

| Проверка | Что ищется | Находок |
|---|---|---|
| `text.gap` | Страницы с текстом, которые не цитирует ни одна запись | 153 |
| `art.uncovered` | Картинки книги на странице, где ни одна запись не несёт картинку | 918 |
| `art.record_without` | Страница с картинкой, которую не несёт ни одна запись, а персонаж, существо, раздатка, предмет или книга этой страницы — без `images` | 479 |
| `links.character_unused` | Персонаж без связей: ни сцена, ни сценарий, ни другая запись на него не ссылаются, своих связей нет | 0 |
| `links.scene_no_place` | Сцена без места (`where`) | 72 |
| `links.unused` | Раздатка или предмет, которые не использует ни сцена, ни сценарий | 0 |
| `context.no_description` | Запись без описания | 21 |
| `context.handout_empty` | Раздатка без текста и без картинки | 0 |
| `context.scenario_thin` | Сценарий без краткого содержания (`summary`) или сведений для хранителя (`keeper_info`/`steps`) | 0 |
| `context.incomplete` | Запись помечена `incomplete` | 226 |

## Книги

| Книга | Язык | Текст | Стр. | Записей | Цитир. стр. | Стр. без записей (слов) | Стр. с картинками | без записи | Находок |
|---|---|---|---|---|---|---|---|---|---|
| Escape from Innsmouth (англ.) (`escape-from-innsmouth-en`) | en | текст | 163 | 2 | 2 | 146 (76733) | 162 | 162 | 166 |
| Keeper Rulebook (англ.) (`keeper-rulebook-en`) | en | текст | 439 | 604 | 258 | 125 (69667) | 326 | 0 | 16 |
| Cthulhu Dark Ages (7e, предварительная версия — не изданная книга) (`cthulhu-dark-ages-en`) | en | текст | 215 | 291 | 77 | 123 (62842) | 97 | 0 | 14 |
| Malleus Monstrorum, т. II (`malleus-monstrorum-2-en`) | en | текст | 267 | 165 | 212 | 32 (15398) | 82 | 0 | 39 |
| Книга хранителя (`keeper-rulebook-ru`) | ru | текст | 400 | 1097 | 356 | 25 (9022) | 17 | 0 | 29 |
| Pulp Cthulhu (`pulp-cthulhu-en`) | en | текст | 275 | 875 | 241 | 16 (5046) | 113 | 14 | 20 |
| Arkham (Chaosium, 2023) (`arkham-en`) | en | текст | 275 | 1027 | 233 | 12 (4536) | 188 | 0 | 19 |
| Horror on the Orient Express, Book IV: Constantinople & Consequences (англ., 7e) (`hotoe-book-4-en`) | en | текст | 197 | 540 | 176 | 8 (4523) | 124 | 61 | 64 |
| Malleus Monstrorum, т. I (`malleus-monstrorum-1-en`) | en | текст | 219 | 311 | 186 | 13 (4116) | 83 | 0 | 13 |
| Adventures in Mythos London (London 3) (`london-3-mythos-london-en`) | en | текст | 97 | 353 | 80 | 13 (3765) | 62 | 4 | 9 |
| World War Cthulhu - Cold War (`wwc-cold-war-en`) | en | текст | 241 | 566 | 231 | 6 (3679) | 151 | 77 | 79 |
| Ктулху: Тёмные века (фанатский перевод 2-го издания 7e) (`temnye-veka-tri-stsenariya-ru`) | ru | текст | 275 | 676 | 232 | 12 (2894) | 132 | 12 | 15 |
| Grand Grimoire of Cthulhu Mythos Magic (`grand-grimoire-en`) | en | текст | 203 | 588 | 167 | 10 (2493) | 38 | 0 | 3 |
| Keeper's Companion (англ., 7e) (`keepers-companion-en`) | en | текст | 227 | 529 | 200 | 11 (2462) | 105 | 8 | 21 |
| Horror on the Orient Express, Book III: Italy & Beyond (англ., 7e) (`hotoe-book-3-en`) | en | текст | 275 | 1013 | 259 | 6 (2432) | 173 | 51 | 54 |
| The Children of Fear: A 1920s Campaign Across Asia (англ., 7e) (`children-of-fear-en`) | en | текст | 419 | 1386 | 387 | 10 (2360) | 222 | 41 | 51 |
| Horror on the Orient Express, Book II: Through the Alps (англ., 7e) (`hotoe-book-2-en`) | en | текст | 269 | 968 | 251 | 6 (2304) | 167 | 64 | 68 |
| World War Cthulhu - London (`wwc-london-en`) | en | текст | 193 | 500 | 186 | 5 (2253) | 127 | 85 | 93 |
| Маски Ньярлатхотепа (англ., 7e, т. I–II) (`masks-of-nyarlathotep-en`) | en | текст | 670 | 1573 | 629 | 12 (2207) | 330 | 66 | 70 |
| Horror on the Orient Express, Book I: Campaign Book (англ., 7e) (`hotoe-book-1-en`) | en | текст | 79 | 197 | 68 | 3 (1490) | 59 | 4 | 6 |
| Особняки безумия. За закрытыми дверями (`osobnyaki-bezumiya-ru`) | ru | OCR | 226 | 488 | 211 | 7 (1465) | 0 | 0 | 8 |
| New Tales of the Miskatonic Valley (2nd edition) (`new-tales-miskatonic-valley-2e-en`) | en | текст | 241 | 1288 | 222 | 3 (1397) | 175 | 40 | 41 |
| Convicts & Cthulhu (`convicts-cthulhu-en`) | en | текст | 99 | 337 | 90 | 4 (1394) | 47 | 0 | 1 |
| Convicts & Cthulhu — Players Version (`convicts-cthulhu-players-en`) | en | текст | 58 | 180 | 52 | 4 (1309) | 33 | 7 | 8 |
| Nameless Horrors (`nameless-horrors-en`) | en | текст | 229 | 621 | 219 | 4 (1173) | 49 | 0 | 3 |
| World War Cthulhu - Cold War - Section 46 Operations Manual (`wwc-section-46-en`) | en | текст | 128 | 181 | 115 | 4 (1070) | 89 | 84 | 86 |
| Dead Light and Other Dark Turns (`dead-light-en`) | en | текст | 91 | 142 | 78 | 5 (1068) | 74 | 10 | 12 |
| Petersen's Abominations (`petersens-abominations-en`) | en | текст | 203 | 532 | 186 | 7 (1013) | 104 | 9 | 16 |
| Malleus Keeper Deck (`malleus-keeper-deck-en`) | en | текст | 72 | 66 | 65 | 4 (1004) | 70 | 69 | 72 |
| Миры Говарда Филлипса Лавкрафта: артефакты и легендарные… (`miry-lavkrafta-artefakty-ru`) | ru | текст | 125 | 48 | 90 | 6 (977) | 5 | 5 | 9 |
| World War Cthulhu - Cold War - Our American Cousins (`wwc-our-american-cousins-en`) | en | текст | 127 | 262 | 121 | 4 (932) | 89 | 47 | 49 |
| World War Cthulhu - Cold War - Covert Actions (`wwc-covert-actions-en`) | en | текст | 176 | 487 | 172 | 3 (870) | 133 | 55 | 63 |
| Pax Cthuliana (`pax-cthuliana-ru`) | ru | текст | 73 | 86 | 67 | 1 (795) | 71 | 0 | 3 |
| Fear's Sharp Little Needles (`fears-sharp-little-needles-en`) | en | текст | 201 | 957 | 184 | 2 (719) | 119 | 10 | 42 |
| Путеводитель по Аркхэму (Hort, по Arkham Unveiled) (`arkham-guide-hort-ru`) | ru | текст | 112 | 398 | 105 | 5 (704) | 14 | 0 | 1 |
| Beyond the Edge of Darkness (`beyond-the-edge-of-darkness-en`) | en | текст | 38 | 72 | 31 | 2 (617) | 28 | 0 | 6 |
| Три кошмарных вечера (No Time to Scream) (`tri-koshmarnykh-vechera-ru`) | ru | текст | 106 | 159 | 98 | 2 (578) | 88 | 0 | 2 |
| Women of the French Revolution (`reign-of-terror-women-en`) | en | текст | 12 | 24 | 8 | 2 (577) | 8 | 0 | 1 |
| Царство Террора (`tsarstvo-terrora-ru`) | ru | текст | 126 | 294 | 110 | 1 (472) | 75 | 7 | 13 |
| Наедине с приливом: правила (`naedine-s-prilivom-rules-ru`) | ru | текст | 10 | 1 | 7 | 1 (393) | 5 | 5 | 6 |
| Ведомо ли любви прощение Ктулху (`vedomo-li-lyubvi-ru`) | ru | текст | 62 | 90 | 51 | 2 (368) | 35 | 11 | 13 |
| The Year of the Goat (Miskatonic Repository anthology) (`year-of-the-goat-en`) | en | текст | 229 | 1218 | 224 | 2 (344) | 129 | 0 | 3 |
| Мифы Хастура. Том 1: Путь в Каркозу (`mify-hastura-ru`) | ru | OCR | 46 | 55 | 39 | 2 (326) | 0 | 0 | 8 |
| Curious Characters Deck (`curious-characters-deck-en`) | en | текст | 31 | 48 | 24 | 2 (309) | 25 | 1 | 3 |
| Lock in Five in a Bunker (`lock-in-five-en`) | en | текст | 30 | 63 | 27 | 1 (264) | 8 | 0 | 1 |
| Погасший маяк (`lightless-beacon-ru`) | ru | текст | 44 | 78 | 38 | 1 (241) | 37 | 3 | 4 |
| The Cursed Idol of Manco Capác (`cursed-idol-of-manco-capac-en`) | en | текст | 53 | 138 | 43 | 1 (232) | 48 | 2 | 3 |
| Побег из Иннсмута (`pobeg-iz-innsmuta-ru`) | ru | текст | 188 | 580 | 182 | 1 (190) | 56 | 4 | 13 |
| The Innsmouth Terror (`innsmouth-terror-en`) | en | текст | 47 | 85 | 41 | 1 (164) | 36 | 2 | 3 |
| Месяц Ночи (`mesyats-nochi-ru`) | ru | текст | 47 | 94 | 41 | 1 (162) | 29 | 0 | 1 |
| Новая жизнь (`novaya-zhizn-ru`) | ru | текст | 29 | 57 | 25 | 1 (151) | 21 | 1 | 5 |
| Двери во тьму: готовые персонажи (`dveri-vo-tmu-pregens-ru`) | ru | текст | 12 | 10 | 10 | 1 (127) | 1 | 1 | 2 |
| Horror on the Orient Express, Book VI: Handouts (англ., 7e) (`hotoe-book-6-handouts-en`) | en | текст | 197 | 136 | 93 | 1 (122) | 86 | 40 | 41 |
| Кошмарный прилив: готовые персонажи (`koshmarnyy-priliv-pregens-ru`) | ru | текст | 7 | 2 | 4 | 1 (122) | 2 | 0 | 1 |
| Наедине с тьмой: готовые персонажи (`naedine-s-tmoy-pregens-ru`) | ru | текст | 7 | 4 | 4 | 1 (122) | 6 | 2 | 3 |
| Стартовый набор: готовые персонажи (`startovyy-nabor-pregens-ru`) | ru | текст | 13 | 5 | 10 | 1 (122) | 0 | 0 | 1 |
| Слабо (Монстры Эдны) (`slabo-ru`) | ru | текст | 77 | 148 | 72 | 1 (120) | 26 | 14 | 15 |
| Arkham: Arkham Advertiser insert (`arkham-advertiser-en`) | en | скан | 4 | 4 | 4 | 0 (0) | 4 | 0 | 0 |
| Arkham: insert maps (`arkham-insert-maps-en`) | en | скан | 4 | 3 | 3 | 0 (0) | 4 | 1 | 1 |
| Arkham: floorplans (Keeper) (`arkham-maps-en`) | en | текст | 34 | 38 | 29 | 0 (0) | 33 | 0 | 0 |
| Аукцион (`auktsion-ru`) | ru | текст | 49 | 93 | 48 | 0 (0) | 20 | 0 | 1 |
| Аутофагия (`autofagiya-ru`) | ru | текст | 37 | 61 | 33 | 0 (0) | 24 | 0 | 0 |
| Безымянный туман (`bezymyannyy-tuman-ru`) | ru | текст | 8 | 71 | 7 | 0 (0) | 7 | 3 | 5 |
| Bless the Beast and Children (перевод владельца) (`bless-the-beast-and-children-ru`) | ru | скан | 15 | 92 | 15 | 0 (0) | 7 | 0 | 1 |
| Черная кассета (`chernaya-kasseta-ru`) | ru | текст | 17 | 38 | 16 | 0 (0) | 16 | 0 | 1 |
| Черноводный ручей (`chernovodnyy-ruchey-ru`) | ru | скан | 99 | 196 | 94 | 0 (0) | 0 | 0 | 0 |
| Чулки возле печки (`chulki-vozle-pechki-ru`) | ru | текст | 18 | 70 | 16 | 0 (0) | 1 | 0 | 1 |
| Реестр терминов владельца (`coc-terminology`) | ru | скан | 0 | 811 | 0 | 0 (0) | 0 | 0 | 0 |
| Convicts & Cthulhu — Ticket of Leave #1 - Night Terrors (`convicts-tol-01-en`) | en | текст | 5 | 23 | 4 | 0 (0) | 2 | 0 | 0 |
| Convicts & Cthulhu — Ticket of Leave #2 - Tricolour Terror (`convicts-tol-02-en`) | en | текст | 7 | 39 | 6 | 0 (0) | 3 | 0 | 0 |
| Convicts & Cthulhu — Ticket of Leave #3 - Criminal Enterprise (`convicts-tol-03-en`) | en | текст | 9 | 36 | 8 | 0 (0) | 3 | 0 | 0 |
| Convicts & Cthulhu — Ticket of Leave #4 - The Vanishing Ensign (`convicts-tol-04-en`) | en | текст | 15 | 43 | 14 | 0 (0) | 7 | 0 | 0 |
| Convicts & Cthulhu — Ticket of Leave #5 - The Damned & The Degenerate (`convicts-tol-05-en`) | en | текст | 25 | 93 | 24 | 0 (0) | 15 | 6 | 6 |
| Convicts & Cthulhu — Ticket of Leave #6 - Night of the Convict Dead (`convicts-tol-06-en`) | en | текст | 16 | 58 | 15 | 0 (0) | 8 | 3 | 3 |
| Convicts & Cthulhu — Ticket of Leave #7 - Seams of Peril (`convicts-tol-07-en`) | en | текст | 15 | 38 | 14 | 0 (0) | 8 | 4 | 4 |
| Convicts & Cthulhu — Ticket of Leave #08 - Gentlemen Convicts (`convicts-tol-08-en`) | en | текст | 21 | 77 | 20 | 0 (0) | 11 | 7 | 8 |
| Convicts & Cthulhu — Ticket of Leave #09 - Orphan School Horror (`convicts-tol-09-en`) | en | текст | 24 | 65 | 23 | 0 (0) | 13 | 7 | 8 |
| Convicts & Cthulhu — Ticket of Leave #10 - The Doom That Came To Five Dock (`convicts-tol-10-en`) | en | текст | 18 | 38 | 17 | 0 (0) | 11 | 8 | 8 |
| Convicts & Cthulhu — Ticket of Leave #11 - The Dispensatory of Doctor Macdead (`convicts-tol-11-en`) | en | текст | 26 | 66 | 25 | 0 (0) | 12 | 7 | 8 |
| Convicts & Cthulhu — Ticket of Leave #12 - Fallen Stars (`convicts-tol-12-en`) | en | текст | 23 | 44 | 22 | 0 (0) | 13 | 9 | 9 |
| Convicts & Cthulhu — Ticket of Leave #15 -The Death Knells (`convicts-tol-15-en`) | en | текст | 27 | 47 | 26 | 0 (0) | 16 | 10 | 18 |
| Dead Boarder (`dead-boarder-en`) | en | текст | 33 | 62 | 32 | 0 (0) | 3 | 0 | 0 |
| Кошмары цифровой эпохи: материалы игроков (`digital-nightmares-handouts-ru`) | ru | текст | 10 | 11 | 8 | 0 (0) | 8 | 6 | 6 |
| Кошмары цифровой эпохи: готовые персонажи (`digital-nightmares-pregens-ru`) | ru | текст | 37 | 31 | 31 | 0 (0) | 9 | 0 | 0 |
| Двери во тьму (`dveri-vo-tmu-ru`) | ru | скан | 142 | 322 | 111 | 0 (0) | 0 | 0 | 1 |
| Джонни бой (`dzhonni-boy-ru`) | ru | текст | 9 | 34 | 8 | 0 (0) | 3 | 0 | 0 |
| Экспонат новая жизнь (`eksponat-novaya-zhizn-ru`) | ru | текст | 21 | 35 | 18 | 0 (0) | 15 | 2 | 2 |
| Эликсир жизни (`eliksir-zhizni-ru`) | ru | скан | 12 | 79 | 12 | 0 (0) | 12 | 4 | 7 |
| The Transmigration of the Emerald Lama (`emerald-lama-en`) | en | текст | 15 | 101 | 14 | 0 (0) | 3 | 0 | 2 |
| Eyes Like Red Balls of Flame (`eyes-like-red-balls-en`) | en | текст | 16 | 68 | 14 | 0 (0) | 14 | 0 | 0 |
| Fogbound (`fogbound-en`) | en | текст | 36 | 160 | 35 | 0 (0) | 20 | 0 | 0 |
| Gallilee Springs (`gallilee-springs-en`) | en | текст | 9 | 38 | 8 | 0 (0) | 1 | 0 | 0 |
| Gothic by Gaslight (`gothic-by-gaslight-en`) | en | текст | 83 | 319 | 82 | 0 (0) | 53 | 0 | 3 |
| Грибы с Юггота (`griby-s-yuggota-ru`) | ru | текст | 101 | 442 | 98 | 0 (0) | 50 | 0 | 19 |
| The Haunted Clubhouse (`haunted-clubhouse-en`) | en | текст | 23 | 66 | 19 | 0 (0) | 16 | 16 | 16 |
| Хэллоуин в Данвиче (`hellouin-v-danviche-ru`) | ru | текст | 19 | 66 | 17 | 0 (0) | 2 | 0 | 1 |
| The Highway of Blood (`highway-of-blood-en`) | en | текст | 131 | 307 | 126 | 0 (0) | 114 | 69 | 71 |
| Horror on the Orient Express: Air Routes in 1923 (англ., 7e) (`hotoe-air-routes-en`) | en | скан | 1 | 1 | 1 | 0 (0) | 1 | 0 | 0 |
| Horror on the Orient Express, Book V: Strangers on the Train (англ., 7e) (`hotoe-book-5-en`) | en | текст | 95 | 169 | 79 | 0 (0) | 53 | 6 | 6 |
| Horror on the Orient Express: 1923 Calendar (англ., 7e) (`hotoe-calendar-1923-en`) | en | скан | 4 | 1 | 4 | 0 (0) | 4 | 4 | 4 |
| Horror on the Orient Express: Keeper Maps (англ., 7e) (`hotoe-keeper-maps-en`) | en | скан | 18 | 193 | 18 | 0 (0) | 18 | 0 | 0 |
| Horror on the Orient Express: Player Maps (англ., 7e) (`hotoe-player-maps-en`) | en | скан | 13 | 40 | 13 | 0 (0) | 13 | 0 | 0 |
| Horror on the Orient Express: European Route Map (англ., 7e) (`hotoe-route-map-en`) | en | скан | 1 | 1 | 1 | 0 (0) | 1 | 0 | 0 |
| Horror on the Orient Express: Scroll of the Head (англ., 7e) (`hotoe-scroll-of-the-head-en`) | en | скан | 1 | 3 | 1 | 0 (0) | 1 | 1 | 1 |
| Horror on the Orient Express: Sticker, Postcard & Simulacrum Pack (англ., 7e) (`hotoe-sticker-pack-en`) | en | скан | 10 | 4 | 10 | 0 (0) | 10 | 10 | 10 |
| Horror on the Orient Express: Train Car Plans (англ., 7e) (`hotoe-train-car-plans-en`) | en | скан | 5 | 12 | 5 | 0 (0) | 0 | 0 | 0 |
| Horror on the Orient Express: Traveler's Companion (англ., 7e) (`hotoe-travelers-companion-en`) | en | текст | 53 | 172 | 48 | 0 (0) | 23 | 9 | 9 |
| Horror on the Orient Express: US Passport (англ., 7e) (`hotoe-us-passport-en`) | en | скан | 2 | 1 | 2 | 0 (0) | 2 | 2 | 2 |
| Домашние правила (`house-rules`) | ru | скан | 0 | 5 | 0 | 0 (0) | 0 | 0 | 0 |
| The Howl of the Chimeras — NPC cards (`howl-chimeras-cards-en`) | en | скан | 6 | 26 | 3 | 0 (0) | 3 | 0 | 0 |
| The Howl of the Chimeras — game handouts (`howl-chimeras-handouts-en`) | en | текст | 10 | 10 | 9 | 0 (0) | 9 | 0 | 0 |
| The Howl of the Chimeras — maps (`howl-chimeras-maps-en`) | en | текст | 3 | 4 | 2 | 0 (0) | 2 | 0 | 0 |
| The Howl of the Chimeras — character sheets (`howl-chimeras-sheets-en`) | en | текст | 13 | 3 | 12 | 0 (0) | 11 | 8 | 8 |
| The Howl of the Chimeras (`howl-of-the-chimeras-en`) | en | текст | 221 | 235 | 215 | 0 (0) | 119 | 3 | 4 |
| Hung by the Chimney with Care (`hung-by-the-chimney-en`) | en | текст | 13 | 67 | 12 | 0 (0) | 7 | 0 | 0 |
| Идол Тота (`idol-tota-ru`) | ru | скан | 24 | 65 | 21 | 0 (0) | 0 | 0 | 0 |
| In Strange Seas: Horror in the Royal Navy for Regency Cthulhu (`in-strange-seas-en`) | en | текст | 32 | 164 | 29 | 0 (0) | 13 | 0 | 0 |
| Книга сыщика (`investigator-handbook-ru`) | ru | скан | 269 | 242 | 78 | 0 (0) | 0 | 0 | 0 |
| Cthulhu Invictus — The Assignment (`invictus-assignment-en`) | en | текст | 11 | 48 | 10 | 0 (0) | 4 | 0 | 0 |
| Каникулы в Иннсмуте (`kanikuly-v-innsmute-ru`) | ru | текст | 9 | 50 | 8 | 0 (0) | 4 | 0 | 1 |
| Карнавал безумия (`karnaval-bezumiya-ru`) | ru | текст | 98 | 212 | 95 | 0 (0) | 44 | 5 | 9 |
| Холодный урожай: готовые персонажи (`kholodnyy-urozhay-pregens-ru`) | ru | скан | 16 | 10 | 16 | 0 (0) | 1 | 0 | 0 |
| Холодный урожай (`kholodnyy-urozhay-ru`) | ru | текст | 64 | 111 | 62 | 0 (0) | 10 | 0 | 0 |
| Когда зажигаются костры (`kogda-zazhigayutsya-kostry-ru`) | ru | текст | 25 | 51 | 24 | 0 (0) | 14 | 0 | 0 |
| Когда зло побеждает (`kogda-zlo-pobezhdaet-ru`) | ru | текст | 15 | 41 | 10 | 0 (0) | 6 | 4 | 6 |
| Лагерь Санни (`lager-sanni-ru`) | ru | текст | 29 | 67 | 28 | 0 (0) | 2 | 1 | 1 |
| A Lark in a Cage (`lark-in-a-cage-en`) | en | текст | 59 | 145 | 57 | 0 (0) | 24 | 0 | 0 |
| Лечебница (`lechebnitsa-ru`) | ru | текст | 32 | 117 | 31 | 0 (0) | 3 | 0 | 2 |
| Лес Вендиго: готовые персонажи (`les-vendigo-pregens-ru`) | ru | текст | 11 | 5 | 10 | 0 (0) | 4 | 0 | 0 |
| Little Torches (`little-torches-en`) | en | текст | 61 | 140 | 60 | 0 (0) | 32 | 0 | 0 |
| Лохмотья Короля (`lokhmotya-korolya-ru`) | ru | текст | 360 | 455 | 355 | 0 (0) | 83 | 6 | 13 |
| Маленький клуб ужасов (`malenkiy-klub-uzhasov-ru`) | ru | текст | 21 | 66 | 19 | 0 (0) | 15 | 6 | 6 |
| Маски Ньярлатхотепа, т. II (рус.) (`masks-of-nyarlathotep-ru-2`) | 2 | скан | 235 | 4 | 2 | 0 (0) | 0 | 0 | 0 |
| Маски Ньярлатхотепа: материалы для игроков (рус.) (`masks-of-nyarlathotep-ru-players`) | players | текст | 98 | 131 | 60 | 0 (0) | 40 | 1 | 1 |
| Мертвенный свет: готовые персонажи (`mertvennyy-svet-pregens-ru`) | ru | скан | 18 | 6 | 18 | 0 (0) | 0 | 0 | 0 |
| Mothers Love — готовые сыщики (Character Folio) (`mothers-love-pregens-en`) | en | скан | 36 | 7 | 30 | 0 (0) | 0 | 0 | 0 |
| Mothers Love (перевод владельца) (`mothers-love-ru`) | ru | скан | 15 | 130 | 15 | 0 (0) | 8 | 0 | 0 |
| Моя маленькая сестра (`moya-malenkaya-sestra-ru`) | ru | текст | 35 | 70 | 34 | 0 (0) | 17 | 0 | 0 |
| МТС Харьков 37 (`mts-kharkov-37-ru`) | ru | текст | 94 | 145 | 91 | 0 (0) | 16 | 0 | 5 |
| Набор хранителя: готовые персонажи (`nabor-khranitelya-pregens-ru`) | ru | скан | 0 | 12 | 0 | 0 (0) | 0 | 0 | 0 |
| Наедине с Хэллоуином: шкала времени и карта (`naedine-s-hellouinom-map-ru`) | ru | скан | 1 | 1 | 1 | 0 (0) | 1 | 0 | 0 |
| Наедине с Хэллоуином (Alone on Halloween) (`naedine-s-hellouinom-ru`) | ru | текст | 255 | 109 | 253 | 0 (0) | 42 | 0 | 4 |
| Стартовый набор: Наедине с пламенем (простая версия) (`naedine-s-plamenem-ru`) | ru | текст | 72 | 38 | 72 | 0 (0) | 1 | 0 | 2 |
| Наедине с помехами: журнал (`naedine-s-pomekhami-journal-ru`) | ru | текст | 2 | 1 | 1 | 0 (0) | 0 | 0 | 0 |
| Наедине с помехами: Чарли (лист персонажа) (`naedine-s-pomekhami-pregens-2-ru`) | ru | текст | 4 | 1 | 2 | 0 (0) | 2 | 2 | 2 |
| Наедине с помехами: Алекс (лист персонажа) (`naedine-s-pomekhami-pregens-ru`) | ru | текст | 4 | 2 | 2 | 0 (0) | 2 | 0 | 0 |
| Наедине с помехами (`naedine-s-pomekhami-ru`) | ru | текст | 192 | 34 | 192 | 0 (0) | 46 | 10 | 10 |
| Наедине с приливом (Alone Against the Tide) (`naedine-s-prilivom-ru`) | ru | текст | 91 | 37 | 91 | 0 (0) | 37 | 2 | 4 |
| Наедине с тьмой: список адресов (`naedine-s-tmoy-addresses-ru`) | ru | текст | 3 | 49 | 2 | 0 (0) | 2 | 0 | 0 |
| Наедине с тьмой: календарь (`naedine-s-tmoy-calendar-ru`) | ru | скан | 2 | 1 | 2 | 0 (0) | 2 | 2 | 2 |
| Наедине с тьмой: раздатка (`naedine-s-tmoy-handouts-ru`) | ru | скан | 3 | 1 | 2 | 0 (0) | 3 | 3 | 3 |
| Наедине с тьмой (Alone Against the Dark) (`naedine-s-tmoy-ru`) | ru | OCR | 104 | 113 | 102 | 0 (0) | 0 | 0 | 0 |
| Не забывай меня (`ne-zabyvay-menya-ru`) | ru | текст | 29 | 92 | 28 | 0 (0) | 13 | 0 | 2 |
| Necropolis (англ.) (`necropolis-en`) | en | текст | 23 | 43 | 21 | 0 (0) | 13 | 2 | 2 |
| Ничего кроме ветра (`nichego-krome-vetra-ru`) | ru | текст | 18 | 30 | 15 | 0 (0) | 3 | 2 | 2 |
| Number 7 Dream (`number-7-dream-en`) | en | текст | 27 | 100 | 26 | 0 (0) | 15 | 0 | 1 |
| Одно небольшое дельце... (`odno-nebolshoe-deltse-ru`) | ru | текст | 13 | 48 | 11 | 0 (0) | 2 | 0 | 0 |
| Ограбление по-Аркхэмски (`ograblenie-po-arkhemski-ru`) | ru | текст | 15 | 61 | 14 | 0 (0) | 1 | 0 | 2 |
| Омерзительная пятёрка (`omerzitelnaya-pyaterka-ru`) | ru | текст | 12 | 39 | 11 | 0 (0) | 3 | 0 | 1 |
| Остров лучезарной надежды (`ostrov-luchezarnoy-nadezhdy-ru`) | ru | скан | 20 | 38 | 20 | 0 (0) | 2 | 0 | 0 |
| Отель Скайлайн (`otel-skaylayn-ru`) | ru | скан | 31 | 92 | 31 | 0 (0) | 0 | 0 | 0 |
| Парк развлечений (`park-razvlecheniy-ru`) | ru | текст | 33 | 108 | 27 | 0 (0) | 14 | 0 | 7 |
| Petersen's Abominations — handouts and maps (`petersens-abominations-handouts-en`) | en | текст | 10 | 12 | 8 | 0 (0) | 9 | 7 | 7 |
| Petersen's Abominations — pre-generated investigators (`petersens-abominations-pregens-en`) | en | текст | 33 | 39 | 31 | 0 (0) | 2 | 2 | 2 |
| Pickman's Legacy (`pickmans-legacy-en`) | en | текст | 12 | 70 | 11 | 0 (0) | 1 | 0 | 1 |
| Под землёй и над землёй (`pod-zemlyoy-i-nad-zemlyoy-ru`) | ru | текст | 23 | 114 | 22 | 0 (0) | 17 | 0 | 0 |
| Подземка (`podzemka-ru`) | ru | текст | 13 | 60 | 12 | 0 (0) | 5 | 0 | 0 |
| Погоня в Поезде (`pogonya-v-poezde-ru`) | ru | скан | 22 | 80 | 20 | 0 (0) | 0 | 0 | 0 |
| Попались (`popalis-ru`) | ru | текст | 3 | 28 | 2 | 0 (0) | 2 | 0 | 2 |
| Поселок Березовый (`poselok-berezovyy-ru`) | ru | текст | 13 | 49 | 12 | 0 (0) | 3 | 0 | 0 |
| Призрак (`prizrak-ru`) | ru | текст | 18 | 87 | 17 | 0 (0) | 0 | 0 | 1 |
| Проклятие Ганеши (`proklyatie-ganeshi-ru`) | ru | текст | 36 | 57 | 35 | 0 (0) | 24 | 0 | 0 |
| Пустые страницы (`pustye-stranitsy-ru`) | ru | текст | 16 | 46 | 15 | 0 (0) | 1 | 0 | 1 |
| Рождественская вечеринка (`rozhdestvenskaya-vecherinka-ru`) | ru | текст | 21 | 81 | 20 | 0 (0) | 15 | 4 | 5 |
| Scritch Scratch (`scritch-scratch-en`) | en | текст | 43 | 91 | 39 | 0 (0) | 36 | 13 | 13 |
| The Second Amphora (`second-amphora-en`) | en | текст | 33 | 69 | 32 | 0 (0) | 18 | 0 | 0 |
| Secrets of the Kremlin, 1931 (`secrets-of-the-kremlin-en`) | en | текст | 22 | 141 | 20 | 0 (0) | 4 | 0 | 1 |
| Shadows of Leningrad (`shadows-of-leningrad-en`) | en | текст | 50 | 138 | 48 | 0 (0) | 14 | 0 | 0 |
| Shadows of the Old Subway (`shadows-old-subway-en`) | en | текст | 32 | 72 | 32 | 0 (0) | 19 | 0 | 0 |
| Шанс на чудо (`shans-na-chudo-ru`) | ru | текст | 10 | 24 | 9 | 0 (0) | 6 | 0 | 0 |
| Shimmering Sea (`shimmering-sea-en`) | en | текст | 12 | 97 | 11 | 0 (0) | 10 | 0 | 6 |
| Сны о Японии (Эра Ктулху 6) (`sny-o-yaponii-ru`) | ru | текст | 49 | 137 | 47 | 0 (0) | 18 | 0 | 4 |
| Spark of Life (`spark-of-life-en`) | en | текст | 25 | 92 | 23 | 0 (0) | 15 | 3 | 5 |
| Stage Fright at the Playhouse (`stage-fright-en`) | en | текст | 40 | 78 | 37 | 0 (0) | 33 | 0 | 0 |
| The Star on the Shore (`star-on-the-shore-en`) | en | текст | 99 | 256 | 91 | 0 (0) | 0 | 0 | 1 |
| Starfall (`starfall-en`) | en | текст | 19 | 122 | 18 | 0 (0) | 4 | 0 | 0 |
| Стартовый набор: Мертвецкий стомп (`starter-dead-mans-stomp-ru`) | ru | скан | 28 | 105 | 27 | 0 (0) | 0 | 0 | 0 |
| Стартовый набор: Грань тьмы (`starter-edge-of-darkness-ru`) | ru | скан | 31 | 119 | 31 | 0 (0) | 0 | 0 | 0 |
| Стартовый набор: Бумажный след (`starter-paper-chase-ru`) | ru | скан | 12 | 43 | 12 | 0 (0) | 0 | 0 | 0 |
| Судьба братьев Вашингтон (`sudba-bratev-vashington-ru`) | ru | текст | 10 | 40 | 7 | 0 (0) | 3 | 0 | 0 |
| Taming the Waterwolf (`taming-the-waterwolf-en`) | en | текст | 45 | 184 | 42 | 0 (0) | 31 | 0 | 0 |
| Тайник Бутлегеров — раздаточные материалы (`taynik-butlegerov-handouts-ru`) | ru | скан | 7 | 3 | 3 | 0 (0) | 2 | 1 | 1 |
| Тайник Бутлегеров (`taynik-butlegerov-ru`) | ru | скан | 20 | 90 | 19 | 0 (0) | 3 | 0 | 1 |
| Тень над Провиденсом (`ten-nad-providensom-ru`) | ru | текст | 39 | 66 | 37 | 0 (0) | 10 | 5 | 5 |
| Террор (`terror-ru`) | ru | текст | 31 | 81 | 28 | 0 (0) | 16 | 6 | 9 |
| The Dare (`the-dare-en`) | en | текст | 71 | 148 | 66 | 0 (0) | 53 | 0 | 0 |
| The Derelict (`the-derelict-en`) | en | текст | 51 | 111 | 50 | 0 (0) | 35 | 0 | 0 |
| Thing Torments Poet, Daimyo Calls on Greatest Help, Will the Players Fail (`thing-torments-poet-en`) | en | текст | 32 | 134 | 32 | 0 (0) | 0 | 0 | 0 |
| A Time to Harvest — Month 1 (`time-to-harvest-1-en`) | en | текст | 72 | 209 | 70 | 0 (0) | 13 | 3 | 3 |
| A Time to Harvest — Month 2 (`time-to-harvest-2-en`) | en | текст | 50 | 111 | 49 | 0 (0) | 18 | 5 | 5 |
| A Time to Harvest — Month 3 (`time-to-harvest-3-en`) | en | текст | 35 | 107 | 34 | 0 (0) | 7 | 0 | 0 |
| A Time to Harvest — Month 4 (`time-to-harvest-4-en`) | en | текст | 29 | 86 | 28 | 0 (0) | 5 | 1 | 1 |
| A Time to Harvest — Month 5 (`time-to-harvest-5-en`) | en | текст | 19 | 64 | 18 | 0 (0) | 2 | 0 | 0 |
| A Time to Harvest — Month 6 (`time-to-harvest-6-en`) | en | текст | 20 | 53 | 19 | 0 (0) | 2 | 0 | 0 |
| A Time to Harvest — pregen anthropology (`time-to-harvest-pregen-anthropology-en`) | en | текст | 2 | 1 | 1 | 0 (0) | 0 | 0 | 0 |
| A Time to Harvest — pregen archaeology (`time-to-harvest-pregen-archaeology-en`) | en | текст | 2 | 1 | 1 | 0 (0) | 0 | 0 | 0 |
| A Time to Harvest — pregen classics (`time-to-harvest-pregen-classics-en`) | en | текст | 2 | 1 | 1 | 0 (0) | 0 | 0 | 0 |
| A Time to Harvest — pregen english (`time-to-harvest-pregen-english-en`) | en | текст | 2 | 1 | 1 | 0 (0) | 0 | 0 | 0 |
| A Time to Harvest — pregen geology (`time-to-harvest-pregen-geology-en`) | en | текст | 2 | 1 | 1 | 0 (0) | 0 | 0 | 0 |
| A Time to Harvest — pregen languages (`time-to-harvest-pregen-languages-en`) | en | текст | 2 | 1 | 1 | 0 (0) | 0 | 0 | 0 |
| A Time to Harvest — pregen metallurgy (`time-to-harvest-pregen-metallurgy-en`) | en | текст | 2 | 1 | 1 | 0 (0) | 0 | 0 | 0 |
| A Time to Harvest — pregen paleontology (`time-to-harvest-pregen-paleontology-en`) | en | текст | 2 | 1 | 1 | 0 (0) | 0 | 0 | 0 |
| A Time to Harvest — pregen physics (`time-to-harvest-pregen-physics-en`) | en | текст | 2 | 1 | 1 | 0 (0) | 0 | 0 | 0 |
| A Time to Harvest — pregen using-the-pre-generated-investigators (`time-to-harvest-pregen-using-the-pre-generated-investigators-en`) | en | текст | 2 | 10 | 1 | 0 (0) | 0 | 0 | 0 |
| Treasure for the Watcher (`treasure-for-the-watcher-en`) | en | текст | 15 | 137 | 14 | 0 (0) | 10 | 0 | 4 |
| Туманы острова Сан-Кристобаль (`tumany-san-kristobal-ru`) | ru | текст | 25 | 55 | 25 | 0 (0) | 15 | 6 | 7 |
| Vernissage (`vernissage-en`) | en | текст | 32 | 96 | 31 | 0 (0) | 1 | 0 | 3 |
| Viral (`viral-en`) | en | текст | 125 | 174 | 120 | 0 (0) | 85 | 10 | 10 |
| Вне власти времени (`vne-vlasti-vremeni-ru`) | ru | текст | 14 | 38 | 13 | 0 (0) | 8 | 1 | 1 |
| We Are All Savages (`we-are-all-savages-en`) | en | текст | 38 | 93 | 33 | 0 (0) | 9 | 1 | 1 |
| We Dream of Flying (`we-dream-of-flying-en`) | en | текст | 31 | 54 | 30 | 0 (0) | 12 | 0 | 0 |
| каталог оружия 1920-х (пользовательский, не книга) (`weapons-catalog-1920s`) | ru | скан | 0 | 9 | 0 | 0 (0) | 0 | 0 | 0 |
| веб-помощник (`web-helper-coc`) | ru | скан | 0 | 16 | 0 | 0 (0) | 0 | 0 | 16 |
| What's in the Cellar? (`whats-in-the-cellar-en`) | en | текст | 19 | 44 | 17 | 0 (0) | 8 | 0 | 0 |
| За закрытыми дверьми: готовые персонажи (`za-zakrytymi-dveryami-pregens-ru`) | ru | текст | 19 | 6 | 18 | 0 (0) | 6 | 0 | 0 |
| Забывающийся (`zabyvayushchiysya-ru`) | ru | текст | 17 | 42 | 16 | 0 (0) | 6 | 0 | 0 |
| Жертвы северных ветров (`zhertvy-severnykh-vetrov-ru`) | ru | текст | 21 | 73 | 20 | 0 (0) | 6 | 0 | 0 |

## Находки по книгам

### Escape from Innsmouth (англ.) (`escape-from-innsmouth-en`) — 166

**Тексты** (4)

- [high] с. 3 (физ. 5) — с. 14 (физ. 16): 12 стр., 6797 слов не цитирует ни одна запись; headings: Dedication; This book is respectfully dedicated to; ISBN 0-933635-65-6; NNSMOUTH; near: Глубоководные (Иннсмут)
- [high] с. 16 (физ. 18) — с. 17 (физ. 19): 2 стр., 1584 слов не цитирует ни одна запись; headings: Welcome To Innsmouth; The Three Oaths of Dagon; Deep ones practice only temporary monogamy, and; HERE ARE NUMEROUS places; near: Глубоководные (Иннсмут); Сила Знака Древних
- [medium] с. 19 (физ. 21) — с. 20 (физ. 22): 2 стр., 940 слов не цитирует ни одна запись; headings: Northern Shoreward Slums; The Dweller in the House on Fish; Church Street Green, Revolutionary; War Memorial; near: Сила Знака Древних
- [low] с. 23 (физ. 25) — с. 159 (физ. 161): 130 стр., 67412 слов не цитирует ни одна запись; headings: Additional information, including typical house and; Neighborhood I; A Guidebook to Innsmouth & Environs; The Dweller in the

**Картинки** (162)

- [medium] с. -1 (физ. 1): 1 карт. (2453×3218); страницу не цитирует никто
- [medium] с. 0 (физ. 2): 1 карт. (2466×3227); страницу не цитирует никто
- [medium] с. 1 (физ. 3): 1 карт. (2453×3218); страницу не цитирует никто
- [medium] с. 2 (физ. 4): 1 карт. (2453×3218); страницу не цитирует никто
- [medium] с. 3 (физ. 5): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 4 (физ. 6): 1 карт. (2453×3218); страницу не цитирует никто
- [medium] с. 5 (физ. 7): 1 карт. (2459×3223); страницу не цитирует никто
- [medium] с. 6 (физ. 8): 1 карт. (2472×3232); страницу не цитирует никто
- [medium] с. 7 (физ. 9): 1 карт. (2459×3223); страницу не цитирует никто
- [medium] с. 8 (физ. 10): 1 карт. (2453×3218); страницу не цитирует никто
- [medium] с. 9 (физ. 11): 1 карт. (2453×3218); страницу не цитирует никто
- [medium] с. 10 (физ. 12): 1 карт. (2466×3227); страницу не цитирует никто
- [medium] с. 11 (физ. 13): 1 карт. (2453×3218); страницу не цитирует никто
- [medium] с. 12 (физ. 14): 1 карт. (2459×3222); страницу не цитирует никто
- [medium] с. 13 (физ. 15): 1 карт. (2459×3222); страницу не цитирует никто
- [medium] с. 14 (физ. 16): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 15 (физ. 17): 1 карт. (2452×3218); на странице: Глубоководные (Иннсмут)
- [medium] с. 16 (физ. 18): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 17 (физ. 19): 1 карт. (2465×3227); страницу не цитирует никто
- [medium] с. 18 (физ. 20): 1 карт. (2452×3218); на странице: Сила Знака Древних
- [medium] с. 19 (физ. 21): 1 карт. (2459×3222); страницу не цитирует никто
- [medium] с. 20 (физ. 22): 1 карт. (2459×3222); страницу не цитирует никто
- [medium] с. 21 (физ. 23): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 22 (физ. 24): 1 карт. (2459×3222); страницу не цитирует никто
- [medium] с. 23 (физ. 25): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 24 (физ. 26): 1 карт. (2465×3227); страницу не цитирует никто
- [medium] с. 25 (физ. 27): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 26 (физ. 28): 1 карт. (2459×3222); страницу не цитирует никто
- [medium] с. 27 (физ. 29): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 28 (физ. 30): 1 карт. (2465×3227); страницу не цитирует никто
- [medium] с. 29 (физ. 31): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 30 (физ. 32): 1 карт. (2465×3227); страницу не цитирует никто
- [medium] с. 31 (физ. 33): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 32 (физ. 34): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 33 (физ. 35): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 34 (физ. 36): 1 карт. (2459×3222); страницу не цитирует никто
- [medium] с. 35 (физ. 37): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 36 (физ. 38): 1 карт. (2465×3227); страницу не цитирует никто
- [medium] с. 37 (физ. 39): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 38 (физ. 40): 1 карт. (2465×3227); страницу не цитирует никто
- [medium] с. 39 (физ. 41): 1 карт. (2465×3227); страницу не цитирует никто
- [medium] с. 40 (физ. 42): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 41 (физ. 43): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 42 (физ. 44): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 43 (физ. 45): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 44 (физ. 46): 1 карт. (2465×3227); страницу не цитирует никто
- [medium] с. 45 (физ. 47): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 46 (физ. 48): 1 карт. (2459×3222); страницу не цитирует никто
- [medium] с. 47 (физ. 49): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 48 (физ. 50): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 49 (физ. 51): 1 карт. (2459×3222); страницу не цитирует никто
- [medium] с. 50 (физ. 52): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 51 (физ. 53): 1 карт. (2471×3232); страницу не цитирует никто
- [medium] с. 52 (физ. 54): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 53 (физ. 55): 1 карт. (2459×3222); страницу не цитирует никто
- [medium] с. 54 (физ. 56): 1 карт. (2458×3223); страницу не цитирует никто
- [medium] с. 55 (физ. 57): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 56 (физ. 58): 1 карт. (2452×3218); страницу не цитирует никто
- [medium] с. 57 (физ. 59): 1 карт. (2459×3222); страницу не цитирует никто
- [medium] с. 58 (физ. 60): 1 карт. (2459×3222); страницу не цитирует никто
- … ещё 102 (все — в findings.json)

### World War Cthulhu - London (`wwc-london-en`) — 93

**Тексты** (2)

- [low] с. 2 — с. 3: 2 стр., 974 слов не цитирует ни одна запись; headings: Bombs and Targets; The Harvesters; The Temple of R’lyeh Risen; The Sea of Minds; near: Введение в World War Cthulhu: London
- [low] с. 190 — с. 192: 3 стр., 1279 слов не цитирует ни одна запись; headings: Adapting Call of Cthulhu Investigators  35; Advancement; Age; Air Raids; near: Джим Такер; Странное и необъяснимое: фортеанские события в Лондоне военных лет

**Картинки** (85)

- [high] с. 7: 2 карт. (2855×2014, 1391×1800); без картинки: Дэвид Рейнольдс (character)
- [high] с. 24: 2 карт. (2634×916, 883×2121); без картинки: Чарли Хиллиер (character)
- [high] с. 26: 1 карт. (2038×916); без картинки: Джоан Хёрли (character)
- [high] с. 28: 1 карт. (1875×923); без картинки: Уильям Криббинс (character)
- [high] с. 37: 1 карт. (1875×1684); без картинки: Микки (банда Брэдли) (character), Том Кендал (character), Томми Брэдли (character)
- [high] с. 49: 1 карт. (1875×1408); без картинки: Патрик Харрисон (character)
- [high] с. 67: 1 карт. (1809×907); без картинки: Билли Хилл (character)
- [high] с. 80: 1 карт. (2588×1251); без картинки: Эрнест Гловер (character), Мазь истинного зрения (item)
- [high] с. 81: 1 карт. (1812×1941); без картинки: Эрнест Гловер (character), Мазь истинного зрения (item)
- [high] с. 88: 1 карт. (1812×1903); без картинки: Преображённые культисты Ктулху (character)
- [high] с. 104: 1 карт. (1875×1222); без картинки: Альберт Пенни (character)
- [high] с. 109: 1 карт. (1812×2615); без картинки: Мраморная треугольная плита (item)
- [high] с. 114: 1 карт. (1812×1312); без картинки: Льюис Хьюз (character), Рейчел Хьюз (character)
- [high] с. 118: 1 карт. (902×1139); без картинки: Энтони Моррис (character), Гарольд Нортон (character), Иэн Бейкер (character), Льюис Хьюз (character)
- [high] с. 119: 1 карт. (1812×1008); без картинки: Энтони Моррис (character), Иэн Бейкер (character), Мисс Дэвис (character), Папка бывших клиентов Данбара (item)
- [high] с. 121: 2 карт. (883×1518, 902×1243); без картинки: Доктор Пол Чемберлен (character), Папка бывших клиентов Данбара (item)
- [high] с. 122: 1 карт. (673×1896); без картинки: Энтони Моррис (character), Доктор Пол Чемберлен (character), Раздатка 1 «Полуночного восхода»: «Ивнинг стандард» о поджоге дома доктора (handout)
- [high] с. 123: 1 карт. (878×659); без картинки: Миссис Янг (character), Доктор Пол Чемберлен (character), Раздатка 2 «Полуночного восхода»: записка в папке Уильямс (handout), Медицинская карта Уильямс у Чемберлена (item)
- [high] с. 126: 1 карт. (898×2084); без картинки: Джойс Доббс (character), Раздатка 3 «Полуночного восхода»: «Таймс» о мировом соглашении Уильямс и Уитакера (handout), Папка бывших клиентов Данбара (item)
- [high] с. 128: 1 карт. (883×2024); без картинки: Марта Робертс (character), Поддельные полицейские удостоверения (item)
- [high] с. 129: 2 карт. (884×1980, 906×697); без картинки: Раздатка 4 «Полуночного восхода»: страница дневника Уильямс (handout), Раздатка 5 «Полуночного восхода»: Фомальгаут (handout), Раздатка 6 «Полуночного восхода»: запись в дневнике Уильямс (handout), Свечи для Свечной связи (item), Книга всех запретных искусств (tome)
- [high] с. 130: 1 карт. (902×1819); без картинки: Раздатка 6 «Полуночного восхода»: запись в дневнике Уильямс (handout), Книга всех запретных искусств (tome)
- [high] с. 132: 1 карт. (1812×1135); без картинки: Пожарный катер у пристани Юнион (item)
- [high] с. 134: 1 карт. (2604×973); без картинки: Фтаггуа («Лондон») (creature), Пожарный катер у пристани Юнион (item)
- [high] с. 135: 1 карт. (883×772); без картинки: Дин Хендерсон (character), Сет Пейдж (character), Саймон Фэрфакс (character)
- [high] с. 136: 1 карт. (1828×819); без картинки: Констанс Паркер (character), Дин Хендерсон (character), Мартин Джейкобс (character), Рональд Брукс (character), Саймон Фэрфакс (character)
- [high] с. 142: 1 карт. (1827×2615); без картинки: Жертвенный клинок Грейвса (item)
- [high] с. 146: 1 карт. (875×675); без картинки: Эдвард Бриджес (character), Раздатка 1 «Пленённой публики»: приглашение на ужин (handout)
- [high] с. 147: 1 карт. (875×874); без картинки: Раздатка 2 «Пленённой публики»: приглашение мистеру Дину Хендерсону (handout)
- [high] с. 149: 1 карт. (883×883); без картинки: Мэри Беккет (character), Раздатка 2 «Пленённой публики»: приглашение мистеру Дину Хендерсону (handout), Жертвенный клинок Грейвса (item)
- [high] с. 151: 4 карт. (882×1100, 875×925, 884×1025, 884×995); без картинки: Эдвард Бриджес (character), Мартин Джейкобс (character), Милдред Дэвис (character), Сет Пейдж (character), Раздатка 3 «Пленённой публики»: «Убийство в метро» (8 февраля 1941) (handout)
- [high] с. 152: 1 карт. (1217×884); без картинки: Дин Хендерсон (character), Милдред Дэвис (character), Рональд Брукс (character), Раздатка 7 «Пленённой публики»: некролог Дина Хендерсона (13 февраля 1905) (handout)
- [high] с. 153: 1 карт. (2588×1251); без картинки: Констанс Паркер (character), Раздатка 8 «Пленённой публики»: «Король в жёлтом» (handout), Фотография Франклина (item), Вещи Констанс Паркер (item), Машинописные копии «Короля в жёлтом» (item)
- [high] с. 159: 2 карт. (875×573, 902×1139); без картинки: Рональд Брукс (character), Раздатка 12 «Пленённой публики»: визитная карточка Грейвса (handout), Семейная фотография Нэша (item), Формы персонала отеля «Пикадилли» (item)
- [high] с. 164: 1 карт. (1827×908); без картинки: Рабочие Хаббарда (character)
- [high] с. 167: 1 карт. (1827×2117); без картинки: Жертвенный клинок Грейвса (item)
- [high] с. 168: 1 карт. (1827×2140); без картинки: Молли Локк (character)
- [high] с. 170: 1 карт. (2604×1251); без картинки: Мистер Блэк (character)
- [high] с. 173: 1 карт. (902×1139); без картинки: Барри «Топор» Коннелл (character), Мазь истинного зрения (item)
- [high] с. 177: 1 карт. (883×1625); без картинки: Эрнест Гловер (character), Саймон Даггет (character), Оружейный шкаф Даггет (item), Мазь истинного зрения (item), Картина Пикмана «Упырь у колыбели» (item)
- [high] с. 189: 1 карт. (1875×1455); без картинки: Джим Такер (character)
- [medium] с. 1: 3 карт. (2548×3197, 2400×3040, 1505×480); страницу не цитирует никто
- [medium] с. 9: 1 карт. (2604×1251); на странице: Вспомогательные агенты Сети N (organization)
- [medium] с. 10: 1 карт. (1809×806); на странице: Создание вспомогательных агентов Сети N
- [medium] с. 14: 1 карт. (664×1431); на странице: Университетский профессор, Университетский профессор, Шаг пятый: довоенные профессии и навыки
- [medium] с. 17: 1 карт. (1078×1957); на странице: Спекулянт (спив), Спекулянт (спив), Шаг пятый: довоенные профессии и навыки
- [medium] с. 20: 1 карт. (1809×1272); на странице: Шаг шестой: военный опыт
- [medium] с. 22: 1 карт. (883×1672); на странице: Шаг шестой: военный опыт
- [medium] с. 23: 2 карт. (883×1391, 2604×1251); на странице: Шаг шестой: военный опыт
- [medium] с. 25: 1 карт. (1812×1462); на странице: Шаг шестой: военный опыт
- [medium] с. 29: 1 карт. (902×1134); на странице: Шаг восьмой: предыстория
- [medium] с. 34: 1 карт. (902×1139); на странице: Радиодело, Шпионское ремесло, Радиодело
- [medium] с. 38: 1 карт. (2604×1251); на странице: Лондон, Лондон военного времени
- [medium] с. 39: 1 карт. (883×1934); на странице: Лондонские доки (location)
- [medium] с. 40: 1 карт. (883×1184); на странице: Лондон, Бомбы и цели
- [medium] с. 41: 1 карт. (883×1411); на странице: Лондон, Бомбы и цели, Угроза изнутри
- [medium] с. 43: 1 карт. (883×1113); на странице: Лондон, Внутренняя гвардия, Добровольцы местной обороны
- [medium] с. 44: 2 карт. (883×2153, 883×1846); на странице: Лондон, Военные в Лондоне
- [medium] с. 45: 1 карт. (2588×1251); на странице: Лондон, Жужелица, Под налётом на открытом месте
- [medium] с. 47: 2 карт. (883×2328, 883×1895); на странице: Лондон, Убежище Андерсона, Убежище Моррисона
- … ещё 25 (все — в findings.json)

**Связи** (6)

- [low] `wwc-london-en/scene/ca-newspaper-articles` Газетные заметки и события прошлого — сцена без места; сценарий wwc-london-en/scenario/captive-audience
- [low] `wwc-london-en/scene/ca-researching-graves` Поиски сведений о Грейвсе — сцена без места; сценарий wwc-london-en/scenario/captive-audience
- [low] `wwc-london-en/scene/ca-researching-henderson-brooks-franklin` Поиски сведений о Хендерсоне, Бруксе и Франклине — сцена без места; сценарий wwc-london-en/scenario/captive-audience
- [low] `wwc-london-en/scene/ms-researching-williams` Сведения об Уильямс — сцена без места; сценарий wwc-london-en/scenario/midnight-sunrise
- [low] `wwc-london-en/scene/mt-aftermath` Последствия «Мясной торговли» — сцена без места; сценарий wwc-london-en/scenario/the-meat-trade
- [low] `wwc-london-en/scene/mt-wrapping-things-up` Подведение итогов — сцена без места; сценарий wwc-london-en/scenario/the-meat-trade

### World War Cthulhu - Cold War - Section 46 Operations Manual (`wwc-section-46-en`) — 86

**Тексты** (2)

- [low] с. 2 — с. 3: 2 стр., 515 слов не цитирует ни одна запись; headings: Published by Cubicle 7 Entertainment Ltd; Disclaimer; INTRODUCTION; Additional Considerations; near: Введение: «Добро пожаловать в Секцию 46»; Наш Другой Враг
- [low] с. 126 — с. 127: 2 стр., 555 слов не цитирует ни одна запись; headings: Additional Considerations; Analysing Information; Approach; APS Underwater Rifle; near: Дон Гисберс; Развалины бывшего посольства США в Восточном Берлине; Элеонора Гисберс

**Картинки** (84)

- [high] с. 10: 1 карт. (911×1054); без картинки: Миллер (character)
- [high] с. 12: 1 карт. (1384×1744); без картинки: Родригес (character), Штойбен (character)
- [high] с. 13: 1 карт. (1863×974); без картинки: Штойбен (character)
- [high] с. 16: 1 карт. (1863×1894); без картинки: Штойбен (character)
- [high] с. 19: 1 карт. (2604×1251); без картинки: Штойбен (character)
- [high] с. 24: 1 карт. (2604×1251); без картинки: Штойбен (character)
- [high] с. 29: 1 карт. (2604×1251); без картинки: Штойбен (character)
- [high] с. 31: 1 карт. (1863×1146); без картинки: Родригес (character)
- [high] с. 38: 1 карт. (1384×1744); без картинки: Штойбен (character)
- [high] с. 44: 1 карт. (1863×1761); без картинки: Стэнтон (character), Штойбен (character), Записки Стэнтона (handout)
- [high] с. 46: 1 карт. (2604×1251); без картинки: Родригес (character)
- [high] с. 51: 1 карт. (1384×1744); без картинки: Миллер (character), Родригес (character)
- [high] с. 64: 1 карт. (911×765); без картинки: Миллер (character)
- [high] с. 66: 1 карт. (911×487); без картинки: Родригес (character)
- [high] с. 67: 1 карт. (1863×758); без картинки: Миллер (character), Родригес (character)
- [high] с. 68: 1 карт. (1384×1744); без картинки: Стэнтон (character), Записки Стэнтона (handout)
- [high] с. 71: 1 карт. (2604×1251); без картинки: Родригес (character)
- [high] с. 77: 1 карт. (911×2006); без картинки: Миллер (character)
- [high] с. 78: 3 карт. (911×743, 911×650, 1384×1744); без картинки: Миллер (character)
- [high] с. 86: 1 карт. (911×805); без картинки: Родригес (character)
- [high] с. 87: 1 карт. (2604×1251); без картинки: Миллер (character)
- [high] с. 88: 1 карт. (1887×1122); без картинки: Стэнтон (character), Записки Стэнтона (handout)
- [high] с. 92: 1 карт. (911×863); без картинки: Миллер (character)
- [high] с. 94: 2 карт. (911×1904, 1384×1744); без картинки: Родригес (character)
- [high] с. 102: 2 карт. (911×749, 911×1311); без картинки: Родригес (character)
- [high] с. 103: 2 карт. (911×1090, 1384×1744); без картинки: Родригес (character)
- [high] с. 104: 1 карт. (911×1090); без картинки: Стэнтон (character), Записки Стэнтона (handout)
- [high] с. 116: 1 карт. (2637×3291); без картинки: Майкл Браунлоу (character), Ричард Сент-Джон (character)
- [high] с. 119: 1 карт. (2637×3291); без картинки: Кларенс Даунс (character)
- [high] с. 122: 1 карт. (2637×3291); без картинки: Билли (character)
- [high] с. 125: 1 карт. (2637×3291); без картинки: Дон Гисберс (character)
- [medium] с. 1: 2 карт. (2941×3943, 2081×344); страницу не цитирует никто
- [medium] с. 4: 1 карт. (2855×2014); на странице: Наш Другой Враг, Введение: «Добро пожаловать в Секцию 46»
- [medium] с. 5: 1 карт. (2604×1650); на странице: Введение: «Добро пожаловать в Секцию 46»
- [medium] с. 6: 1 карт. (2548×3291); страницу не цитирует никто
- [medium] с. 7: 1 карт. (2604×1251); на странице: Глава 1. Связь и обман
- [medium] с. 15: 1 карт. (1384×1744); на странице: Проверка, допрос и пытки
- [medium] с. 17: 1 карт. (1863×2438); на странице: Как отбиться от активного допроса, Проверка, допрос и пытки
- [medium] с. 23: 1 карт. (911×2090); на странице: Коды и шифры: правила, Сигналы, коды и шифры
- [medium] с. 27: 1 карт. (2543×3291); страницу не цитирует никто
- [medium] с. 33: 1 карт. (1384×1744); на странице: Вербовка активов
- [medium] с. 34: 1 карт. (911×1458); на странице: Инициативник, Оценка инициативников, Вербовка активов
- [medium] с. 36: 1 карт. (1863×1311); на странице: Добывание и содействие: правила, Личные встречи, Добывание и содействие
- [medium] с. 37: 1 карт. (911×264); без картинки: Миллер (character)
- [medium] с. 39: 1 карт. (911×915); на странице: Оценка ненадёжных агентов, Осведомители и двойные агенты, Планирование операций и оперативные приказы
- [medium] с. 40: 3 карт. (911×804, 911×755, 930×1141); на странице: Содействие: правила, Разведка: правила, Планирование операций и оперативные приказы
- [medium] с. 43: 1 карт. (1384×1744); на странице: Последнее убежище, Конспиративная квартира, Оперативные приказы
- [medium] с. 45: 1 карт. (2543×3291); страницу не цитирует никто
- [medium] с. 47: 2 карт. (911×1410, 911×610); на странице: Ориентирование в сельской местности, Работа в сельской местности, Понять местных
- [medium] с. 49: 1 карт. (911×957); на странице: Вывод, Передвижение, проникновение и вывод, Ориентирование в городе
- [medium] с. 50: 1 карт. (911×1872); на странице: Проверки во время операций, Передвижение, проникновение и вывод
- [medium] с. 52: 1 карт. (911×921); на странице: Снайперское переползание, Передвижение вблизи противника, Особые способы передвижения
- [medium] с. 53: 1 карт. (1863×2642); на странице: Особые способы передвижения, Упрощённые правила прыжков с парашютом, Упрощённые правила спуска по тросу
- [medium] с. 54: 1 карт. (911×1001); на странице: Ключ пожарного, Взлом и проникновение, Особые способы передвижения
- [medium] с. 55: 1 карт. (1384×1744); на странице: Взлом и проникновение
- [medium] с. 57: 1 карт. (2543×3291); страницу не цитирует никто
- [medium] с. 59: 1 карт. (911×1358); на странице: Сбор сведений: правила, Слежка
- [medium] с. 60: 2 карт. (911×611, 1384×1744); на странице: Выбор точки наблюдения, Слежка
- [medium] с. 61: 1 карт. (911×811); на странице: Засада-наблюдение, Бдительность в долгом наблюдении, Слежка
- [medium] с. 62: 1 карт. (911×1205); на странице: Подвижная слежка: правила, Слежка
- … ещё 24 (все — в findings.json)

### World War Cthulhu - Cold War (`wwc-cold-war-en`) — 79

**Тексты** (2)

- [high] с. 235 — с. 238: 4 стр., 2740 слов не цитирует ни одна запись; headings: COLD WAR BACKER NAMES; A vlasov; Achab; Adam Brazier; near: Использование прежних изданий «Зова Ктулху»; Лист сыщика «World War Cthulhu: Cold War»
- [low] с. 2 — с. 3: 2 стр., 939 слов не цитирует ни одна запись; headings: Communications and Cryptography; Counterintelligence; The Grand Order of Obviators; Hastur

**Картинки** (77)

- [high] с. 15: 1 карт. (940×450); без картинки: Ким Филби (character)
- [high] с. 17: 1 карт. (456×891); без картинки: Джеймс Джизес Энглтон (character), Ким Филби (character)
- [high] с. 19: 2 карт. (456×808, 456×775); без картинки: Маркус Вольф (character)
- [high] с. 35: 2 карт. (456×809, 476×623); без картинки: H (character), N (character)
- [high] с. 209: 1 карт. (932×428); без картинки: «Жучки» «Серхан Леттинг» (item)
- [medium] с. 1: 2 карт. (1274×1598, 1164×270); страницу не цитирует никто
- [medium] с. 4: 1 карт. (1274×1599); страницу не цитирует никто
- [medium] с. 10: 1 карт. (456×634); без картинки: Ким Филби (character)
- [medium] с. 14: 1 карт. (789×1863); на странице: Главное разведывательное управление (ГРУ) (organization)
- [medium] с. 24: 1 карт. (1274×1599); страницу не цитирует никто
- [medium] с. 31: 1 карт. (1312×1863); на странице: Шаг шестой. Подготовка в разведке
- [medium] с. 37: 1 карт. (932×1134); на странице: Быстрый способ создания сыщика, Шаг девятый. Вербовка
- [medium] с. 40: 1 карт. (476×612); без картинки: Файза Сукайна Канаан (character)
- [medium] с. 63: 1 карт. (1274×1598); на странице: Хранитель тайных брифингов
- [medium] с. 74: 1 карт. (1011×1863); на странице: Построение миссии, Ведение миссий
- [medium] с. 111: 1 карт. (840×1863); на странице: Братство голодных волн (organization)
- [medium] с. 116: 1 карт. (932×941); на странице: Братья Жёлтого знака (1970-е) (organization), Хор Б'Мота, Пожирателя (organization)
- [medium] с. 117: 1 карт. (456×552); без картинки: Грэм Хит (character)
- [medium] с. 124: 1 карт. (476×617); без картинки: Пауль Шефер (character)
- [medium] с. 125: 1 карт. (931×738); на странице: Ночной клуб «Откровения» (location), Сыны Рук, что питают (organization)
- [medium] с. 134: 1 карт. (1105×1863); на странице: Щипки и захваты
- [medium] с. 135: 2 карт. (456×575, 827×1863); на странице: Убийство, Щипки и захваты
- [medium] с. 137: 2 карт. (932×779, 442×573); на странице: Убийство
- [medium] с. 139: 2 карт. (839×1863, 456×411); на странице: Безоружный и рукопашный бой
- [medium] с. 146: 1 карт. (932×724); на странице: Санированное оружие, Подавитель, Оружие
- [medium] с. 166: 1 карт. (1274×1598); на странице: Перекрёстки
- [medium] с. 193: 1 карт. (476×613); без картинки: Муса Альбаф (character), Пентакль планов Дегирменджи (item)
- [medium] с. 216: 1 карт. (476×625); без картинки: Хуршит Йылмаз (character), Визитки Мерьем Коч (item), Запись разговора на террасе (item)
- [medium] с. 227: 1 карт. (1274×1599); на странице: Приложения
- [low] с. 6: 1 карт. (956×472); на странице: Введение: World War Cthulhu: Cold War
- [low] с. 9: 2 карт. (456×507, 476×592); на странице: От Кореи до Кубы (1950–1962)
- [low] с. 11: 1 карт. (456×693); на странице: От Кореи до Кубы (1950–1962), От «горячей линии» к разрядке (1963–1972)
- [low] с. 12: 2 карт. (456×326, 456×542); на странице: Центральное разведывательное управление (ЦРУ), От «горячей линии» к разрядке (1963–1972)
- [low] с. 13: 1 карт. (476×612); на странице: Вторая холодная война (1973–1980)
- [low] с. 21: 1 карт. (456×775); на странице: Центральный следственный отдел КНР (CID) (organization), Национальное разведывательное управление Чили (DINA) (organization), Межведомственная разведка Пакистана (ISI) (organization), Разведывательное бюро Индии (IB) (organization), Министерство общественной безопасности КНР (organization)
- [low] с. 30: 1 карт. (476×612); на странице: Офицер разведки (World War Cthulhu), Вне подозрений, Оперативник тайных операций
- [low] с. 38: 1 карт. (476×616); на странице: Шаг девятый. Вербовка, Шаг десятый. Снаряжение сыщика
- [low] с. 44: 1 карт. (476×612); на странице: Знание организаций, Связь, Шпионское ремесло
- [low] с. 47: 1 карт. (476×616); на странице: Подрыв Доверия, Обычный источник, Сильный источник
- [low] с. 51: 2 карт. (456×603, 940×450); на странице: Серый человек, Нелегал, Легал
- [low] с. 53: 1 карт. (456×789); на странице: Маскировка и легенды
- [low] с. 55: 1 карт. (956×462); на странице: Куратор, Поиск и ведение агентуры, Наружное наблюдение и контрнаблюдение
- [low] с. 59: 1 карт. (476×616); на странице: Информационный шум, Контрразведка, Обман и дезинформация
- [low] с. 66: 1 карт. (476×616); на странице: Секция 46 в игре
- [low] с. 69: 1 карт. (476×594); на странице: Построение миссии
- [low] с. 72: 1 карт. (456×748); на странице: Построение миссии
- [low] с. 73: 1 карт. (956×462); на странице: Построение миссии, Ведение миссий
- [low] с. 75: 1 карт. (456×691); на странице: Разбор операции, Разбор операции
- [low] с. 77: 1 карт. (476×594); на странице: Берлин, Восточная Германия, Театры разведки
- [low] с. 85: 1 карт. (456×484); на странице: Восточный блок (театры разведки), Театры разведки, Португалия
- [low] с. 86: 1 карт. (440×485); на странице: Чехословакия, Театры разведки, РСФСР
- [low] с. 90: 1 карт. (567×690); на странице: Театры разведки, Ближний Восток, Турция
- [low] с. 91: 1 карт. (493×551); на странице: Организация «Чёрный сентябрь» (organization)
- [low] с. 93: 1 карт. (456×830); на странице: Египет, Театры разведки, Израиль
- [low] с. 114: 1 карт. (956×462); на странице: Выше грифа «Совершенно секретно», Выше грифа «Совершенно секретно»
- [low] с. 133: 1 карт. (956×462); на странице: Щипок, Захват, Щипки и захваты
- [low] с. 138: 1 карт. (456×579); на странице: Огонь на подавление, Убийство, Безоружный и рукопашный бой
- [low] с. 140: 1 карт. (956×473); на странице: Безоружный и рукопашный бой, Работа с транспортом
- [low] с. 141: 1 карт. (456×615); на странице: Работа с транспортом, Бой на транспорте в шпионских операциях
- [low] с. 142: 1 карт. (456×615); на странице: Диверсия, Бой на транспорте в шпионских операциях
- … ещё 17 (все — в findings.json)

### Malleus Keeper Deck (`malleus-keeper-deck-en`) — 72

**Тексты** (3)

- [low] с. 1 — с. 2: 2 стр., 723 слов не цитирует ни одна запись; headings: MALLEUS MONSTRORUM DECK; Concept Design and text by Mike Mason; Layout by Nick Nacario; CHA23171; near: Спектральный чёрный пёс
- [low] с. 66: 1 стр., 156 слов не цитирует ни одна запись; headings: WORM THAT WALKS; STR (4D6+2)5; CON (4D6+2)5; SIZ; near: Личинки Великих Древних; Шаггай, гибрид шана и человека; Шоггот-Твша
- [low] с. 71: 1 стр., 125 слов не цитирует ни одна запись; headings: MALLEUS MONSTRORUM DECK; Concept Design and text by Mike Mason; Layout by Nick Nacario; CHA23171

**Картинки** (69)

- [medium] с. 1: 3 карт. (4261×2958, 763×293, 429×705); страницу не цитирует никто
- [medium] с. 71: 3 карт. (4261×2958, 763×293, 429×705); страницу не цитирует никто
- [low] с. 2: 2 карт. (520×844, 519×844); страницу не цитирует никто
- [low] с. 3: 5 карт. (732×431, 294×1004, 732×432, 294×574…); на странице: Спектральный чёрный пёс
- [low] с. 4: 4 карт. (732×437, 294×1017, 294×581, 732×292); на странице: Бьякхи
- [low] с. 5: 4 карт. (729×432, 293×1006, 293×575, 729×288); на странице: Чакота
- [low] с. 6: 3 карт. (699×437, 281×1016, 699×436); на странице: Дитя Сфинкса
- [low] с. 7: 4 карт. (586×438, 440×584, 440×438, 586×293); на странице: Хладный
- [low] с. 8: 4 карт. (727×421, 292×980, 292×561, 727×281); на странице: Придворный Короля в Жёлтом
- [low] с. 9: 4 карт. (586×437, 440×582, 440×437, 586×292); на странице: Ползучая тварь
- [low] с. 10: 5 карт. (699×450, 281×1046, 699×449, 281×599…); на странице: Звёздное отродье Ктулху
- [low] с. 11: 4 карт. (732×437, 294×1017, 294×582, 732×292); на странице: Раб Ктулху
- [low] с. 12: 4 карт. (732×429, 294×1000, 732×430, 294×429); на странице: Дочь Атлач-Нача
- [low] с. 13: 3 карт. (516×595, 388×743, 516×298); на странице: Гибрид глубоководного
- [low] с. 14: 3 карт. (586×438, 439×583, 439×292); на странице: Глубоководный
- [low] с. 15: 3 карт. (732×428, 293×996, 293×428); на странице: Дьявольское растение
- [low] с. 16: 2 карт. (726×434, 291×1010); на странице: Обитатель глубин
- [low] с. 17: 5 карт. (585×445, 439×593, 585×446, 439×445…); на странице: Старец
- [low] с. 18: 4 карт. (731×437, 293×1017, 293×582, 731×292); на странице: Огненный вампир
- [low] с. 19: 5 карт. (731×437, 293×1016, 731×436, 293×581…); на странице: Рыбак Извне
- [low] с. 20: 4 карт. (699×443, 281×1031, 281×590, 699×296); на странице: Летучий полип
- [low] с. 21: 4 карт. (731×424, 293×988, 293×565, 731×283); на странице: Бесформенное отродье
- [low] с. 22: 5 карт. (586×438, 440×584, 586×439, 440×438…); на странице: Упырь
- [low] с. 23: 4 карт. (732×424, 294×988, 294×565, 732×283); на странице: Гноф-Кех
- [low] с. 24: 5 карт. (699×450, 281×1046, 699×449, 281×599…); на странице: Великая Раса с планеты Йит (форма роя жуков)
- [low] с. 25: 2 карт. (420×449, 699×300); на странице: Великая Раса с планеты Йит (форма конусовидного тела)
- [low] с. 26: 5 карт. (731×428, 293×995, 731×427, 293×570…); на странице: Порождение Хастура
- [low] с. 27: 5 карт. (732×419, 294×977, 732×420, 294×559…); на странице: Порождение Итакуа (человеческая форма)
- [low] с. 28: 5 карт. (731×435, 293×1014, 731×436, 293×580…); на странице: Плотоядное растение
- [low] с. 29: 5 карт. (731×434, 293×1010, 731×433, 293×577…); на странице: Мартенс-кин
- [low] с. 30: 3 карт. (536×579, 402×723, 402×579); на странице: Ми-го (учёный)
- [low] с. 31: 2 карт. (699×443, 280×1031); на странице: Ми-го (солдат)
- [low] с. 32: 5 карт. (294×991, 294×568, 723×432, 723×431…); на странице: Ми-го (шпион)
- [low] с. 33: 3 карт. (731×421, 293×979, 293×700); на странице: Ми-го
- [low] с. 34: 6 карт. (585×438, 439×583, 585×437, 439×582…); на странице: Мистер Шайни
- [low] с. 35: 4 карт. (568×543, 426×678, 568×542, 426×543); на странице: Ночной призрак
- [low] с. 36: 4 карт. (731×437, 293×1017, 293×582, 731×292); на странице: Ниот-Коргай
- [low] с. 37: 5 карт. (731×424, 293×986, 731×423, 293×564…); на странице: Порождение Ниогта (форма монстра)
- [low] с. 38: 5 карт. (1024×285, 732×413, 294×963, 732×414…); на странице: Крысиная тварь, Крысиная тварь
- [low] с. 39: 5 карт. (582×447, 437×596, 582×448, 437×447…); на странице: Реанимированный
- [low] с. 40: 1 карт. (729×426); на странице: Обитатель песков
- [low] с. 41: 2 карт. (737×413, 737×276); на странице: Меньший сатир / Гоф'нн Хупадгх
- [low] с. 42: 3 карт. (586×437, 440×582, 440×292); на странице: Пугало
- [low] с. 44: 3 карт. (559×414, 420×552, 559×415); на странице: Шоггот
- [low] с. 45: 3 карт. (731×432, 293×1005, 293×432); на странице: Тёмная молодь Шуб-Ниггурат
- [low] с. 46: 5 карт. (729×438, 292×1021, 729×439, 292×584…); на странице: Порождение Абхота
- [low] с. 47: 4 карт. (732×435, 294×1013, 294×579, 732×291); на странице: Спектральный охотник
- [low] с. 48: 5 карт. (731×421, 293×981, 731×422, 293×561…); на странице: Звёздный вампир
- [low] с. 49: 4 карт. (585×438, 439×584, 585×439, 439×293); на странице: Ужасы извне
- [low] с. 50: 3 карт. (420×449, 420×450, 699×300); на странице: Гончая Тиндала
- [low] с. 51: 4 карт. (727×437, 292×1017, 292×582, 727×292); на странице: Порождение Уббо-Сатла
- [low] с. 52: 4 карт. (721×437, 290×1017, 290×582, 721×292); на странице: Вурмис
- [low] с. 53: 4 карт. (731×437, 293×1017, 293×581, 731×292); на странице: Вервольф
- [low] с. 54: 4 карт. (878×285, 732×425, 293×989, 293×425); на странице: Червь, который ходит
- [low] с. 55: 7 карт. (732×425, 294×991, 732×426, 585×546…); на странице: Лозы смерти Ксиклотля
- [low] с. 56: 5 карт. (586×438, 440×584, 440×583, 440×438…); на странице: Слуга Й'голонака
- [low] с. 57: 4 карт. (731×434, 293×1010, 731×433, 293×434); на странице: Порождение Йог-Сотота (монстр)
- [low] с. 58: 5 карт. (732×422, 293×981, 732×421, 293×561…); на странице: Югг
- [low] с. 59: 3 карт. (578×445, 434×592, 578×444); на странице: Зомби
- [low] с. 61: 5 карт. (699×441, 281×1028, 699×442, 281×588…); на странице: Сестра Агата Вейл
- … ещё 9 (все — в findings.json)

### The Highway of Blood (`highway-of-blood-en`) — 71

**Картинки** (69)

- [high] с. 7: 1 карт. (1260×866); без картинки: Койот Майк (character)
- [high] с. 15: 6 карт. (814×1532, 688×296, 688×864, 688×320…); без картинки: Койот Майк (character)
- [high] с. 16: 3 карт. (688×400, 688×688, 1023×797); без картинки: Нейт Паттерсон (character), Рэндалл Уильямс (character)
- [high] с. 19: 3 карт. (688×412, 688×436, 1026×654); без картинки: Нейт Паттерсон (character), Стив Браун (character)
- [high] с. 27: 1 карт. (688×740); без картинки: Сэмюэл Мэй (character), Номерные знаки пропавших (item)
- [high] с. 28: 3 карт. (688×344, 688×672, 1034×779); без картинки: Брайан Уэстбрук (character), Гарольд Келли (character)
- [high] с. 29: 3 карт. (688×500, 688×1076, 688×272); без картинки: Обереги из кости и сухожилий (item)
- [high] с. 30: 2 карт. (688×672, 688×436); без картинки: Стив Браун (character)
- [high] с. 31: 2 карт. (2555×1428, 688×532); без картинки: Обереги из кости и сухожилий (item), Обрез «Праведная ярость» (item)
- [high] с. 32: 4 карт. (688×340, 688×328, 688×1460, 688×504); без картинки: Иезекииль Холгейт (character)
- [high] с. 33: 1 карт. (688×496); без картинки: Малкольм Феррелл (character), Вэнс Кеннет (character)
- [high] с. 34: 1 карт. (688×632); без картинки: Дэвид Бенсон (character), Питер Бенсон (character), Питер Бенсон-младший (character), Роберт Бенсон (character)
- [high] с. 35: 4 карт. (688×768, 688×364, 701×810, 1025×1200); без картинки: «Полароиды» Джеральда (item)
- [high] с. 36: 5 карт. (688×372, 688×312, 688×492, 1480×964…); без картинки: Хэнк Девитт (character)
- [high] с. 37: 2 карт. (688×1424, 688×364); без картинки: Элис Девитт (character), Антон Вассер (character), Бенджамин Питерсон (character), Уильям Мика (character), Брайан Уэстбрук (character)
- [high] с. 38: 4 карт. (688×584, 688×816, 708×408, 1023×566); без картинки: Брайан Уэстбрук (character), Эдвард Бейли (character), Джейкоб Томсон (character), Лоуренс Белл (character), Мэтью Саттон (character)
- [high] с. 43: 1 карт. (688×492); без картинки: Дети Йига («Шоссе крови») (creature), Жертвенный кинжал (item)
- [high] с. 44: 2 карт. (688×532, 688×1280); без картинки: Вырезки Остина (item), Евангелие Остина (tome)
- [high] с. 45: 1 карт. (688×496); без картинки: Обрез Остина (item)
- [high] с. 46: 3 карт. (688×768, 688×300, 688×368); без картинки: Келли Миллер (character), Пленницы Красного дома (character)
- [high] с. 49: 2 карт. (688×1036, 688×436); без картинки: Амфетамины («спиды») (item)
- [high] с. 51: 1 карт. (688×636); без картинки: Клочок обёрточной бумаги (item)
- [high] с. 52: 2 карт. (1609×1270, 2588×2016); без картинки: Кутер (character)
- [high] с. 54: 1 карт. (688×532); без картинки: Амфетамины («спиды») (item), Страховые документы шахты (item)
- [high] с. 55: 2 карт. (688×632, 688×1728); без картинки: Обереги из кости и сухожилий (item), Коллекция вырезок Грейди (item)
- [high] с. 66: 4 карт. (688×704, 688×508, 688×336, 688×400); без картинки: Иезекииль Холгейт (character)
- [high] с. 67: 3 карт. (688×368, 688×372, 688×924); без картинки: Джеймс Миллер (character), Ребекка Миллер (character)
- [high] с. 68: 3 карт. (688×1036, 688×476, 1035×852); без картинки: Жетоны рядового Маккиннона (item)
- [high] с. 75: 1 карт. (2185×330); без картинки: Ружьё «бинбэг» (item), Гарпунный самострел (item)
- [medium] с. 1: 1 карт. (2555×3309); на странице: Шоссе крови
- [medium] с. 2: 8 карт. (2555×3309, 684×720, 1200×1268, 1368×992…); на странице: Шоссе крови
- [medium] с. 3: 1 карт. (900×1636); на странице: Шоссе крови
- [medium] с. 4: 1 карт. (2555×3309); на странице: Шоссе крови
- [medium] с. 6: 4 карт. (1117×841, 1599×1170, 1266×845, 2100×1322); на странице: Абаттуар (location)
- [medium] с. 8: 2 карт. (708×772, 1025×1125); на странице: Пятидесятническая церковь «Кровь Агнца» (location), Хребет Дьявола (location), Сувениры «Громовая птица» (location), Дастбилли (культ Йига преподобного Остина) (organization), Отмечены для Охоты (scene)
- [medium] с. 12: 1 карт. (2555×2372); на странице: Хребет Дьявола (location)
- [medium] с. 13: 1 карт. (2555×1755); на странице: Абаттуар (location), Ссора в «Последней остановке» (scene)
- [medium] с. 39: 2 карт. (724×1176, 1116×1862); на странице: Дёрт-роуд (location), Истридж-роуд (location), Запретные земли (location), Галли-роуд (location), Майнерс-роуд (location)
- [medium] с. 40: 3 карт. (2555×2174, 688×468, 688×668); на странице: Усадьба дастбилли (location), Дастбилли (культ Йига преподобного Остина) (organization)
- [medium] с. 41: 1 карт. (688×268); без картинки: Эйбл (character), Кеб (character)
- [medium] с. 47: 3 карт. (696×1312, 696×512, 696×280); на странице: Дом размножения (location), Красный дом (location)
- [medium] с. 53: 1 карт. (2555×2222); на странице: Контора компании «Уэйленд» (посёлок) (location), Старый шахтёрский посёлок (location)
- [medium] с. 57: 2 карт. (2555×1996, 688×808); на странице: Шахты «Уэйленд» (location), Горнодобывающая компания «Уэйленд» (organization)
- [medium] с. 61: 2 карт. (2555×3309, 688×340); на странице: Последняя выработка (location), Второй вход в шахту (штольня C) (location)
- [medium] с. 62: 3 карт. (688×268, 2555×1828, 688×336); на странице: Вход в пещеры (location), Пересечение с шахтой «Уэйленд» (location), Змеиное гнездо (location), Змеиные пещеры (location)
- [medium] с. 64: 4 карт. (688×760, 688×336, 688×468, 2555×1247); на странице: Норы хтонийцев (location), Перекрёсток (location), Грибной собор (location)
- [medium] с. 65: 4 карт. (688×940, 688×500, 688×308, 688×604); на странице: Неудавшиеся обращения (location), Испытание (location), Сток нечистот (location), Пруд наблюдателей (location)
- [medium] с. 70: 1 карт. (2555×3309); на странице: Шоссе крови
- [medium] с. 71: 2 карт. (688×252, 688×256); без картинки: Койот Майк (character)
- [medium] с. 76: 1 карт. (688×1164); на странице: Охота: правила погони
- [medium] с. 78: 7 карт. (976×672, 688×252, 688×1456, 688×404…); на странице: Гараж Усадьбы (location)
- [medium] с. 79: 8 карт. (1008×732, 1350×837, 976×672, 1008×728…); страницу не цитирует никто
- [medium] с. 80: 1 карт. (2555×3309); страницу не цитирует никто
- [medium] с. 81: 1 карт. (2287×330); на странице: Отчаяние, Чёт-нечет, Изнеможение
- [medium] с. 84: 2 карт. (696×500, 688×1808); на странице: Провалы и криты, Тепловое истощение, Тепловой удар
- [medium] с. 85: 4 карт. (688×832, 688×900, 688×276, 688×384); на странице: Условия пустыни
- [medium] с. 86: 3 карт. (688×1120, 688×1580, 1257×844); на странице: Условия пустыни
- [medium] с. 93: 4 карт. (688×1324, 688×388, 688×764, 688×732); на странице: Стая крыс-мутантов, Стая крыс-мутантов, Тейхиихан
- [medium] с. 115: 1 карт. (2559×3309); страницу не цитирует никто
- [medium] с. 120: 1 карт. (688×396); без картинки: Генри Миллер (character), Амфетамины («спиды») (item), ЛСД (кислота) (item)
- … ещё 9 (все — в findings.json)

**Контекст** (2)

- [low] `highway-of-blood-en/character/gerald-brewster` Джеральд Брюстер — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической; без номера — обложка, выходные данные, оглавление, эпиграф, полностраничны
- [low] `highway-of-blood-en/tome/osteen-gospel` Евангелие Остина — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической; без номера — обложка, выходные данные, оглавление, эпиграф, полностраничны

### Маски Ньярлатхотепа (англ., 7e, т. I–II) (`masks-of-nyarlathotep-en`) — 70

**Тексты** (2)

- [low] с. -2 (физ. 1) — с. 1 (физ. 4): 3 стр., 768 слов не цитирует ни одна запись; headings: CHA23153- V2; Masks of Nyarlathotep; Masks of; NYARLATHOTEP; near: Поиски древней пирамиды в Перу; Телеграмма Ларкина
- [low] с. 656 (физ. 659) — с. 666 (физ. 669): 9 стр., 1439 слов не цитирует ни одна запись; headings: INDEX; Characters and Monsters; America �����������������������������162; Bloody Tongue ������������������������ 10,

**Картинки** (66)

- [high] с. 223 (физ. 226): 1 карт. (978×483); без картинки: «Алтарь змея» (item)
- [high] с. 243 (физ. 246): 1 карт. (1288×1628); без картинки: Дневник Эдгара Вейна («История Вейнов») (item)
- [high] с. 253 (физ. 256): 1 карт. (1288×1628); без картинки: Вышибала клуба «Синяя пирамида» (character)
- [high] с. 255 (физ. 258): 1 карт. (705×480); без картинки: Бадру (character)
- [high] с. 277 (физ. 280): 1 карт. (754×480); без картинки: инспектор Грегори Манден (character), Флаконы с личинками туманного отродья (item), Удостоверение инспектора Мандена (item), Компоненты заклинаний (item), Странные растения Гавигана (item)
- [high] с. 444 (физ. 447): 1 карт. (786×480); без картинки: Подвеска М’Веру с кровью Ньярлатхотепа (item)
- [high] с. 504 (физ. 507): 1 карт. (832×960); без картинки: Пульт йитов (item)
- [high] с. 600 (физ. 603): 2 карт. (765×480, 383×480); без картинки: Боеголовка ракеты (радиевая бомба) (item)
- [high] с. 605 (физ. 608): 1 карт. (687×960); без картинки: Подлые прислужники мадам Линь (character), Бин (creature), Дуньдунь (creature)
- [high] с. 613 (физ. 616): 2 карт. (753×480, 1239×483); без картинки: Мутировавший глубоководный с крабьей клешнёй (creature), Шоггот, собравшийся воедино ужас (creature)
- [high] с. 647 (физ. 650): 1 карт. (709×480); без картинки: Текст Р’льеха (tome), Тайны и загадки Азии с примечаниями о «Гхорл Ниграл» (tome)
- [medium] с. 0 (физ. 3): 1 карт. (2592×3376); страницу не цитирует никто
- [medium] с. 2 (физ. 5): 1 карт. (1245×1621); на странице: Поиски древней пирамиды в Перу, Телеграмма Ларкина
- [medium] с. 3 (физ. 6): 1 карт. (1245×1621); на странице: Записи Тринидад Ризо о «Последней исповеди»
- [medium] с. 4 (физ. 7): 1 карт. (1245×1621); страницу не цитирует никто
- [medium] с. 64 (физ. 67): 1 карт. (474×480); без картинки: Педро де Веласко (character)
- [medium] с. 69 (физ. 72): 1 карт. (867×960); на странице: Больница (location), Отель «Эспанья» (location), После нападения: Ларкин в отеле (scene), Схватка с де Мендосой (scene), Кхарисири в Пуно (scene)
- [medium] с. 83 (физ. 86): 1 карт. (250×480); без картинки: Оживлённая мумия (creature), Сокровища кхарисири (item)
- [medium] с. 145 (физ. 148): 1 карт. (1288×1628); на странице: Гарлем (location), Редакция Amsterdam News (location), Редакция New York Times (location), 14-й полицейский участок (location), Редакция New York Times (scene)
- [medium] с. 160 (физ. 163): 1 карт. (471×480); без картинки: Киимба (creature), Запертая шкатулка с вещами жертв (item)
- [medium] с. 178 (физ. 181): 3 карт. (952×669, 1240×804, 1177×762); на странице: Фонд Пэнхью (organization)
- [medium] с. 179 (физ. 182): 1 карт. (1240×804); на странице: Прибытие в Англию (scene), Встреча с Эдвардом Гавиганом (scene)
- [medium] с. 224 (физ. 227): 1 карт. (1239×960); на странице: Пульп: картина в чулане (scene)
- [medium] с. 271 (физ. 274): 1 карт. (1288×1628); на странице: Станция «Ул. Ливерпуль» (location), Ворота в двухметровой стене (location), Башня Нейза (location), Нейз и Уолтон-на-Нейзе (location), Дорога в Миср-хаус (scene)
- [medium] с. 279 (физ. 282): 1 карт. (328×480); без картинки: Ритуальные дубинки Братства (item)
- [medium] с. 298 (физ. 301): 2 карт. (1240×804, 1177×762); на странице: Редакция «Каирского вестника» (location)
- [medium] с. 299 (физ. 302): 1 карт. (1240×804); на странице: Каир (location), Прибытие в Египет (scene)
- [medium] с. 316 (физ. 319): 1 карт. (441×480); без картинки: Убайд (character), Артефакты Тёмного фараона, проданные Карлайлу (item)
- [medium] с. 369 (физ. 372): 1 карт. (951×960); на странице: Пульп: дверь в прошлое (scene), Явление Ньярлатхотепа (scene)
- [medium] с. 436 (физ. 439): 1 карт. (445×480); без картинки: Отродье Ньярлатхотепа: облик матери (creature)
- [medium] с. 475 (физ. 478): 1 карт. (277×480); без картинки: Фрэнк Слаттери (character), Джако Слаттери (character), Верн Слаттери (character), Ботинки Билла Бакли (item), Губная гармошка Билла Бакли (item)
- [medium] с. 482 (физ. 485): 1 карт. (394×480); без картинки: Дубина культа Песчаной летучей мыши (item)
- [medium] с. 491 (физ. 494): 1 карт. (369×480); без картинки: Летучий полип («Маски») (creature)
- [medium] с. 500 (физ. 503): 1 карт. (393×480); без картинки: Боги реальности (tome), Чаша из «меди сверху» (item), Покоритель разума (item), Статуя Ньярлатхотепа и статуи-хранилища (item)
- [medium] с. 509 (физ. 512): 1 карт. (394×480); без картинки: Обычный культист Песчаной летучей мыши (character), Ложная кобра Гюнтера («Маски») (creature), Смертельная змея («Маски») (creature), Сновидческие динго (creature)
- [medium] с. 523 (физ. 526): 1 карт. (1240×804); на странице: Прибытие в Шанхай (scene)
- [medium] с. 555 (физ. 558): 1 карт. (284×480); без картинки: Ящики с пометкой «О. П.» (item), Облачение и принадлежности ордена Опухшей дамы (item), Артефакты особого хранилища (item)
- [medium] с. 567 (физ. 570): 1 карт. (309×480); без картинки: Чжан Нин (character), Господин Мао (character)
- [medium] с. 568 (физ. 571): 1 карт. (584×480); без картинки: Безумная команда «Тёмной госпожи» (creature)
- [medium] с. 570 (физ. 573): 1 карт. (296×480); без картинки: Собрание мадам Линь (item)
- [medium] с. 587 (физ. 590): 1 карт. (562×480); без картинки: Ужасные глубоководные с острова Серого дракона (creature), Стая крабов-кротов (creature), Потомки глубоководных из деревни на острове Серого дракона (creature)
- [medium] с. 588 (физ. 591): 1 карт. (418×480); без картинки: Рабы под властью твши (character), Ужасные глубоководные с острова Серого дракона (creature), Мутировавший глубоководный с крабьей клешнёй (creature), Статуя Опухшей дамы (остров Серого дракона) (item)
- [medium] с. 590 (физ. 593): 1 карт. (453×480); без картинки: Ужасные глубоководные с острова Серого дракона (creature), Стая крабов-кротов (creature), Шоггот, собравшийся воедино ужас (creature), Статуя Опухшей дамы (остров Серого дракона) (item), Саркофаг сэра Обри (item)
- [medium] с. 592 (физ. 595): 1 карт. (309×480); без картинки: Система наведения ракеты (item), Чертежи ракеты (item), Спусковой механизм ракеты (item), Боеголовка ракеты (радиевая бомба) (item)
- [medium] с. 651 (физ. 654): 1 карт. (285×480); без картинки: Зеркало Гала (item), Два скипетра (item)
- [medium] с. 652 (физ. 655): 1 карт. (406×480); без картинки: Египетская кобра («Маски») (creature), Амулет ночных тварей (item)
- [medium] с. 654 (физ. 657): 1 карт. (575×480); без картинки: Мухобойка Бундари (item)
- [low] с. 75 (физ. 78): 1 карт. (514×480); на странице: Озеро Титикака (location), Пуно (location), Кхарисири в Пуно (scene), Встреча с Найрой (scene)
- [low] с. 147 (физ. 150): 1 карт. (950×483); на странице: Театр «Лафайет» (location), Редакция New York Times (location), 14-й полицейский участок (location), Салун «У Тедди» (location), Встреча с Милли Адамс (scene)
- [low] с. 180 (физ. 183): 1 карт. (337×480); на странице: Челси (location), Сити (location), Гайд-парк (location), Ламбет (location), Мэйфэр (location)
- [low] с. 245 (физ. 248): 1 карт. (513×480); на странице: Элоиза сбегает (scene)
- [low] с. 260 (физ. 263): 1 карт. (370×480); на странице: Подвал клуба (location), Британская имперская выставка (location), Плен у Шафик (scene), Важная встреча (scene)
- [low] с. 280 (физ. 283): 1 карт. (754×480); на странице: Кульминация: проникновение на обряд (scene)
- [low] с. 330 (физ. 333): 1 карт. (538×480); на странице: Жрица Баст (scene)
- [low] с. 333 (физ. 336): 1 карт. (275×480); на странице: Храм Баст (location), Развязка «Чёрной кошки» (scene), Храм Баст (scene)
- [low] с. 361 (физ. 364): 1 карт. (441×480); на странице: Как сорвать воскрешение Нитокрис (scene)
- [low] с. 372 (физ. 375): 1 карт. (250×480); на странице: Заключение: бегство из Египта (scene), Нитокрис в Каире (scene)
- [low] с. 418 (физ. 421): 1 карт. (322×480); на странице: Решение проблемы (scene), События на вышке (scene)
- [low] с. 421 (физ. 424): 1 карт. (396×483); на странице: Хижина Бундари (location), Деревня Бундари (location), Окрестности Найроби (location), Суахили-таун (location), Сарай с жёлтыми дверями (location)
- [low] с. 506 (физ. 509): 1 карт. (278×480); на странице: Кункуджери (location), Порт-Хедленд (location), Какакатак (scene)
- … ещё 6 (все — в findings.json)

**Связи** (2)

- [low] `masks-of-nyarlathotep-en/scene/campaign-message-from-an-old-friend` Послание от старого друга — сцена без места; сценарий masks-of-nyarlathotep-en/scenario/campaign-beginning
- [low] `masks-of-nyarlathotep-en/scene/conclusion-the-eclipse` Полное солнечное затмение — сцена без места; сценарий masks-of-nyarlathotep-en/scenario/grand-conclusion

### Horror on the Orient Express, Book II: Through the Alps (англ., 7e) (`hotoe-book-2-en`) — 68

**Тексты** (2)

- [low] с. 2 (физ. 4) — с. 5 (физ. 7): 3 стр., 396 слов не цитирует ни одна запись; headings: Dedication; Scholar, Mentor, Friend; Follow Chaosium on Twitter @Chaosium_Inc; Follow Chaosium on
- [low] с. 262 (физ. 264) — с. 264 (физ. 266): 3 стр., 1908 слов не цитирует ни одна запись; headings: Index of Significant & Useful Entries; Baleful inﬂuence (See Sedefkar Simulacrum, baleful; Blackshirts (See Milan, Blackshirts); Father of Sorcerers (See Yog-Sothoth); near: «Ла Скала»: второй этаж; «Ла Скала»: костюмерная; «Ла Скала»: партер

**Картинки** (64)

- [high] с. 17 (физ. 19): 4 карт. (432×1308, 432×977, 292×1308, 285×975); без картинки: Чемоданчик с тысячей фунтов (item)
- [high] с. 43 (физ. 45): 2 карт. (449×856, 455×390); без картинки: Рэндольф Алексис (character)
- [high] с. 48 (физ. 50): 4 карт. (937×569, 937×565, 450×663, 450×659); без картинки: Нисра, Дочь Судьбы (character), Принц Рамазан (character), Кроваво-красная феска (item), Шепчущая феска (tome)
- [high] с. 55 (физ. 57): 2 карт. (937×598, 937×569); без картинки: Доктор Нильс Хоббс (character), Кроваво-красная феска (item)
- [high] с. 59 (физ. 61): 2 карт. (432×407, 451×667); без картинки: Бентли Бернем (character), Джошуа Девор (character), Гроссбух Девора (item), Письмо мистера Лидса Девору (item)
- [high] с. 61 (физ. 63): 2 карт. (936×552, 937×667); без картинки: Громилы Менкафа (character)
- [high] с. 67 (физ. 69): 2 карт. (936×464, 935×603); без картинки: Шепчущая феска (tome)
- [high] с. 68 (физ. 70): 2 карт. (432×928, 432×580); без картинки: Шепчущая феска (tome)
- [high] с. 74 (физ. 76): 3 карт. (937×621, 936×648, 935×668); без картинки: Турецкий полицейский (1893) (character)
- [high] с. 75 (физ. 77): 1 карт. (935×544); без картинки: Барлас (character), Рана (character), Селин Демир (character), Топрак (character), Записка похитителей (item)
- [high] с. 140 (физ. 142): 1 карт. (939×467); без картинки: Эйдолон Лати (creature)
- [high] с. 153 (физ. 155): 2 карт. (942×628, 936×720); без картинки: Король Куранес (character), Делегация Сарната (character), Существа Иба (делегация) (creature)
- [high] с. 202 (физ. 204): 3 карт. (451×747, 432×635, 432×643); без картинки: Толпа Лозанны снов (character), Поддельный свиток (item)
- [high] с. 203 (физ. 205): 1 карт. (615×508); без картинки: Толпа Лозанны снов (character), Свиток Головы (машинописный перевод) (tome)
- [high] с. 206 (физ. 208): 2 карт. (937×1016, 939×383); без картинки: Наркотик снов (item)
- [high] с. 212 (физ. 214): 3 карт. (559×553, 350×347, 432×554); без картинки: Артуро Тосканини (character)
- [high] с. 221 (физ. 223): 1 карт. (937×637); без картинки: Флавио Конти (character), Марко Бальдо (character)
- [high] с. 223 (физ. 225): 1 карт. (941×543); без картинки: Артуро Тосканини (character)
- [high] с. 228 (физ. 230): 1 карт. (455×676); без картинки: Братья кожи, миланская ячейка (character), Марко Бальдо (character)
- [medium] с. 16 (физ. 18): 1 карт. (369×347); без картинки: Чемоданчик с тысячей фунтов (item)
- [medium] с. 44 (физ. 46): 2 карт. (1045×1006, 761×1189); страницу не цитирует никто
- [medium] с. 57 (физ. 59): 2 карт. (432×480, 451×520); без картинки: Апокрифы фески (tome)
- [medium] с. 58 (физ. 60): 2 карт. (432×543, 432×415); без картинки: Джошуа Девор (character), Миссис Грим (character), Корешки паромных билетов (item), Блокнот с оттиском адреса (item), Смятые заметки перевода (item)
- [medium] с. 60 (физ. 62): 1 карт. (432×407); без картинки: Джосайя Григгс (character), Мэтью Пук (character)
- [medium] с. 63 (физ. 65): 2 карт. (451×304, 451×302); без картинки: Бентли Бернем (character), Анри Петерс (character)
- [medium] с. 93 (физ. 95): 1 карт. (451×354); без картинки: Бентли Бернем (character), Ильза фон Хофлер (character), Рабы фески Менкафа (character)
- [medium] с. 96 (физ. 98): 1 карт. (455×382); без картинки: Культисты — рабы фески (character), Нисра, Дочь Судьбы (character), Принц Рамазан (character), Турецкие моряки (1893) (character), Улуг (character)
- [medium] с. 105 (физ. 107): 4 карт. (432×612, 432×287, 432×428, 432×304); без картинки: Этьен Дельплас (character)
- [medium] с. 115 (физ. 117): 2 карт. (390×603, 386×603); без картинки: Этьен Дельплас (character), Мартен Гимар (character)
- [medium] с. 133 (физ. 135): 2 карт. (942×628, 936×771); на странице: Ултар (location), Река Скай (location), Посадка на Экспресс Страны грёз (scene)
- [medium] с. 135 (физ. 137): 1 карт. (432×616); без картинки: Анри Петерс (character), Звери поезда снов (creature)
- [medium] с. 149 (физ. 151): 1 карт. (451×556); без картинки: Альфред Нейлор (character), Дон Эстебан де Альмагро (character)
- [medium] с. 150 (физ. 152): 1 карт. (451×556); без картинки: Блэкджек (character), Звери поезда снов (creature)
- [medium] с. 166 (физ. 168): 2 карт. (432×412, 432×295); без картинки: Блэкджек (character), Король Куранес (character)
- [medium] с. 182 (физ. 184): 2 карт. (453×509, 453×636); без картинки: Жан-Клод (character)
- [medium] с. 185 (физ. 187): 1 карт. (446×610); без картинки: Рауль Малон (character), Уильям Веллингтон (character), Наркотик снов (item), Свиток Головы (машинописный перевод) (tome)
- [medium] с. 191 (физ. 193): 1 карт. (448×299); без картинки: Уильям Веллингтон (character), Наркотик снов (item), Поддельный свиток (item)
- [medium] с. 193 (физ. 195): 2 карт. (454×302, 432×456); без картинки: Наркотик снов (item), Свиток Головы (машинописный перевод) (tome)
- [medium] с. 197 (физ. 199): 1 карт. (1079×656); на странице: Улицы Лозанны снов (scene)
- [medium] с. 209 (физ. 211): 1 карт. (937×1083); на странице: Милан (location), Братья кожи (organization), Окрестности Милана (location), Миланская ячейка Братьев кожи (organization)
- [medium] с. 213 (физ. 215): 1 карт. (936×880); на странице: Милан (location), Миланский университет (location), Пьяцца дель Дуомо (location), Монастырь Санта-Мария-делле-Грацие (location), Прибытие в Милан (scene)
- [medium] с. 217 (физ. 219): 2 карт. (454×324, 432×415); без картинки: Отец Анджелико (character), Три старухи-костюмерши (character)
- [medium] с. 222 (физ. 224): 1 карт. (936×951); на странице: «Ла Скала»: служебный вход (location), Театр «Ла Скала» (location), Миланская ячейка Братьев кожи (organization), «Ла Скала»: закулисье (scene)
- [medium] с. 225 (физ. 227): 1 карт. (432×670); без картинки: Артуро Тосканини (character), Бенито Андриани (character), Луиза Висконти (character), Марко Бальдо (character), Паоло Рисконти (character)
- [medium] с. 227 (физ. 229): 1 карт. (448×293); без картинки: Бенито Андриани (character), Братья кожи, миланская ячейка (character)
- [medium] с. 265 (физ. 267): 1 карт. (1275×1650); страницу не цитирует никто
- [medium] с. 266 (физ. 268): 1 карт. (1225×1585); страницу не цитирует никто
- [low] с. 8 (физ. 10): 2 карт. (427×359, 427×620); на странице: Британский музей (location), Восточный клуб (location), Читальный зал Британского музея (location), Зал собрания Модсли (location), Дом профессора Смита (location)
- [low] с. 11 (физ. 13): 1 карт. (451×620); на странице: Челленджеровская лекция (scene), Отъезд из Англии (scene)
- [low] с. 25 (физ. 27): 1 карт. (936×476); на странице: Что Мехмет делает дальше (scene)
- [low] с. 26 (физ. 28): 1 карт. (936×476); на странице: Что Мехмет делает дальше (scene)
- [low] с. 28 (физ. 30): 1 карт. (470×271); на странице: Телеграмма 3, Телеграмма 4
- [low] с. 83 (физ. 85): 1 карт. (936×462); на странице: «Восточный экспресс» (1893) (location)
- [low] с. 94 (физ. 96): 2 карт. (451×495, 455×382); на странице: Пустота тени, Теневое отродье Кроваво-красной фески, Неупокоенный слуга Кроваво-красной фески
- [low] с. 127 (физ. 129): 1 карт. (451×315); на странице: Сон о поездах (scene), Все на борт (scene), Незабываемая ария (scene)
- [low] с. 128 (физ. 130): 3 карт. (424×352, 424×351, 565×282); на странице: Лионский вокзал (location), Северный вокзал (location), Сон о поездах (scene)
- [low] с. 130 (физ. 132): 1 карт. (864×646); на странице: Упырь, что был Гийомом (scene)
- [low] с. 139 (физ. 141): 2 карт. (940×466, 681×845); на странице: Баня (location), Мягкий отсек (location), Спальные вагоны (location)
- [low] с. 195 (физ. 197): 1 карт. (432×456); на странице: Мастерская Веллингтонов в Лозанне снов (location), Пустошь (location), Поезд сна и пустошь (scene)
- [low] с. 200 (физ. 202): 1 карт. (451×528); на странице: Суд (scene)
- … ещё 4 (все — в findings.json)

**Контекст** (2)

- [low] `hotoe-book-2-en/character/king-kuranes` Король Куранес — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 2). Статблока нет. Общей записи Куранеса в базе нет — кандидат в общую за
- [low] `hotoe-book-2-en/creature/dream-eidolon-lathi` Эйдолон Лати — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 2). Статблока нет; из характеристик дана только НАР 90.

### Horror on the Orient Express, Book IV: Constantinople & Consequences (англ., 7e) (`hotoe-book-4-en`) — 64

**Тексты** (3)

- [low] с. 2 (физ. 4): 1 стр., 131 слов не цитирует ни одна запись; headings: Dedication; Scholar, Mentor, Friend; Follow Chaosium on Twitter @Chaosium_Inc; Follow Chaosium on
- [low] с. 176 (физ. 178) — с. 179 (физ. 181): 4 стр., 2864 слов не цитирует ни одна запись; headings: Kickstarter Backers; Ingo Beyer; Ehren Bradbury; Cal Darley-Collis; near: Александровская больница; Археологический музей; Гостиница «У камина»
- [low] с. 190 (физ. 192) — с. 192 (физ. 194): 3 стр., 1528 слов не цитирует ни одна запись; headings: Index of Significant & Useful Entries; Baleful influence (See Sedefkar Simulacrum, baleful; Sophia (See Sophia); Grave thing (See Beylab-thing); near: Галатская башня; Константинополь; Стамбул сегодня (карта игроков)

**Картинки** (61)

- [high] с. 16 (физ. 18): 2 карт. (937×730, 939×492); без картинки: Иво Пенев (character), Идол Джуджета — свидетельство цивилизации старше человечества (tome)
- [high] с. 31 (физ. 33): 2 карт. (520×692, 523×680); без картинки: Гроб Феналика (item)
- [high] с. 36 (физ. 38): 1 карт. (937×986); без картинки: Елена Герова (character), Георги Луков (character), Катя Лукова (character), Кристалина Радонова (character), Мариус Луков (character)
- [high] с. 37 (физ. 39): 1 карт. (939×991); без картинки: Елена Герова (character), Георги Луков (character), Катя Лукова (character), Кристалина Радонова (character), Мариус Луков (character)
- [high] с. 38 (физ. 40): 1 карт. (939×991); без картинки: Свадебные гости и служащие отеля (character), Гроб Феналика (item)
- [high] с. 40 (физ. 42): 1 карт. (936×729); без картинки: Братья кожи, безумные культисты (Константинополь) (character), Фейяр (character), Селим Макрьят (character)
- [high] с. 48 (физ. 50): 1 карт. (450×801); без картинки: Бейлаб Потеющий (character), Джеймс Резерфорд (character)
- [high] с. 50 (физ. 52): 1 карт. (443×746); без картинки: Фейяр (character)
- [high] с. 62 (физ. 64): 1 карт. (937×1281); без картинки: Ползучая плоть (creature)
- [high] с. 63 (физ. 65): 2 карт. (936×953, 939×779); без картинки: Ползучая плоть (creature), Кожаный зверь (creature)
- [high] с. 64 (физ. 66): 2 карт. (937×953, 939×779); без картинки: Кожаный зверь (creature)
- [high] с. 65 (физ. 67): 1 карт. (940×625); без картинки: Погребальные свитки Братьев кожи (item), Бальзамирующие снадобья культа (item)
- [high] с. 71 (физ. 73): 1 карт. (936×1281); без картинки: Селим Макрьят (character)
- [high] с. 73 (физ. 75): 2 карт. (937×853, 939×279); без картинки: Джеймс Резерфорд (character)
- [high] с. 78 (физ. 80): 2 карт. (937×617, 588×363); без картинки: Хлопающий человек (creature)
- [high] с. 79 (физ. 81): 2 карт. (936×853, 936×579); без картинки: Абаза Ганем (character), Жемчужное ожерелье Эвелин Дрейк (item)
- [high] с. 80 (физ. 82): 2 карт. (417×792, 419×314); без картинки: Абаза Ганем (character), Полковник Бартоломью Фелпс (character), Лейтенант Дуглас Хеннесси (character), Морис Коттинг (character), Мустафа (character)
- [high] с. 86 (физ. 88): 2 карт. (451×929, 451×663); без картинки: Симулякр Седефкара (item)
- [high] с. 112 (физ. 114): 1 карт. (514×694); без картинки: Свиток Правой руки (tome)
- [high] с. 121 (физ. 123): 3 карт. (450×722, 453×648, 457×263); без картинки: Свиток Левой руки (tome), Артур Боумен (character)
- [high] с. 122 (физ. 124): 4 карт. (453×429, 453×489, 453×882, 457×493); без картинки: Свиток Левой руки (tome), Кожаный дьявол (бывший Беддоуз) (creature), Фальшивая транскрипция Ритуала очищения (item)
- [high] с. 129 (физ. 131): 1 карт. (935×730); без картинки: Джон Милтон (character)
- [high] с. 130 (физ. 132): 1 карт. (453×1352); без картинки: Джон Милтон (character), Дневник 1923 года (item)
- [high] с. 135 (физ. 137): 1 карт. (543×1352); без картинки: Джон Милтон (character)
- [high] с. 141 (физ. 143): 1 карт. (453×1104); без картинки: Фабиан Висс (character), Марк Уилсон (character), Рене Виолет (character), Багаж Марка Уилсона (item)
- [high] с. 150 (физ. 152): 1 карт. (523×1349); без картинки: Дидье Лагуа (character), Жак Кот (character), Рене Виолет (character)
- [high] с. 157 (физ. 159): 1 карт. (1358×2214); без картинки: Журнал Милтона (item)
- [high] с. 168 (физ. 170): 2 карт. (940×1258, 944×1145); без картинки: Принадлежности для заклинаний Милтона (item)
- [medium] с. 0 (физ. 2): 1 карт. (1275×1650); страницу не цитирует никто
- [medium] с. 9 (физ. 11): 1 карт. (936×987); на странице: София (location), Окрестности Софии (location), Высокий незнакомец (scene)
- [medium] с. 15 (физ. 17): 2 карт. (451×604, 453×392); без картинки: Опергруппа майора Христова (character), Васил Христова (character), Идол Джуджета — свидетельство цивилизации старше человечества (tome)
- [medium] с. 29 (физ. 31): 2 карт. (422×692, 426×680); без картинки: Гроб Феналика (item)
- [medium] с. 41 (физ. 43): 1 карт. (939×733); на странице: Константинополь 1923: Ипподром (location), Константинополь 1923: вокзал Сиркеджи (location), Константинополь 1923: музей Топкапы (location), Прибытие в Константинополь (scene)
- [medium] с. 44 (физ. 46): 2 карт. (451×631, 432×509); без картинки: Блатек Майвал (character), Братья кожи, безумные культисты (Константинополь) (character)
- [medium] с. 53 (физ. 55): 1 карт. (449×485); без картинки: Бейлаб Потеющий (character)
- [medium] с. 55 (физ. 57): 1 карт. (443×380); без картинки: Хаким Буйный (character), Тварь-Бейлаб (могильная тварь) (creature)
- [medium] с. 60 (физ. 62): 2 карт. (450×317, 451×631); без картинки: Фейяр (character)
- [medium] с. 72 (физ. 74): 1 карт. (937×1281); на странице: Отверженная мечеть: комнаты мёртвых частей (location), Ритуал завершения (scene)
- [medium] с. 101 (физ. 103): 1 карт. (452×405); без картинки: Братья кожи (через Европу) (character)
- [medium] с. 119 (физ. 121): 1 карт. (451×632); без картинки: Фальшивая транскрипция Ритуала очищения (item)
- [medium] с. 127 (физ. 129): 2 карт. (449×492, 451×408); без картинки: Джон Милтон (character)
- [medium] с. 133 (физ. 135): 2 карт. (936×644, 937×739); на странице: Современная раздатка 2: образец меню
- [medium] с. 137 (физ. 139): 1 карт. (454×622); без картинки: Антонио Абелла (character), Энцо Бануэлос (character), Фаустино Гонзага (character), Джон Уолтерс (character), Оскар Гриффин (character)
- [medium] с. 148 (физ. 150): 2 карт. (454×432, 458×432); без картинки: Шантель Антен (character), Анри Гийеметт (character), Марк Уилсон (character), Рисунки мелом под кроватями (item)
- [medium] с. 149 (физ. 151): 1 карт. (454×291); без картинки: Рисунки мелом под кроватями (item), Украденные рубашки и окровавленная рубашка (item)
- [medium] с. 156 (физ. 158): 2 карт. (457×359, 457×320); без картинки: Фабиан Висс (character), Украденные рубашки и окровавленная рубашка (item), Чемодан с частями тел (item), Дневник 1923 года (item)
- [medium] с. 159 (физ. 161): 2 карт. (454×628, 453×628); без картинки: Джон Милтон (character), Рисунки мелом под кроватями (item), Журнал Милтона (item), Принадлежности для заклинаний Милтона (item), Украденные рубашки и окровавленная рубашка (item)
- [medium] с. 164 (физ. 166): 1 карт. (454×421); без картинки: Энцо Бануэлос (character), Джузеппе Роти (character), Джон Уолтерс (character)
- [medium] с. 193 (физ. 195): 1 карт. (1275×1650); страницу не цитирует никто
- [medium] с. 194 (физ. 196): 1 карт. (1225×1585); страницу не цитирует никто
- [low] с. 35 (физ. 37): 1 карт. (432×576); на странице: Вампир загнан (scene)
- [low] с. 91 (физ. 93): 2 карт. (937×479, 939×468); на странице: Джек Гатлинг, Джек Гатлинг, Луиджи Мартинелли
- [low] с. 98 (физ. 100): 2 карт. (451×929, 451×663); на странице: Вагон Кале (location), Вагон Кале: место проводника (location), День первый: отправление (scene), Действия сыщиков: поиски Симулякра (scene)
- [low] с. 109 (физ. 111): 1 карт. (451×386); на странице: Вагон-собор и Лоскутный принц (scene)
- [low] с. 126 (физ. 128): 1 карт. (784×324); на странице: Братья кожи (organization)
- [low] с. 134 (физ. 136): 1 карт. (453×651); на странице: Багажный фургон (хвостовой) (location), Восточный экспресс (2013) (location), Салон-бар (вагон E) (location)
- [low] с. 169 (физ. 171): 2 карт. (453×648, 457×263); на странице: Перевод на ранние редакции, чрезвычайная сложность, Перевод на ранние редакции
- [low] с. 170 (физ. 172): 1 карт. (450×751); на странице: Перевод: навыки, Перевод: статистика
- [low] с. 171 (физ. 173): 2 карт. (450×751, 452×388); на странице: сила яда (POT), таблица сопротивления, Перевод: различия в правилах
- [low] с. 172 (физ. 174): 1 карт. (514×330); на странице: Перевод: различия в правилах
- … ещё 1 (все — в findings.json)

### World War Cthulhu - Cold War - Covert Actions (`wwc-covert-actions-en`) — 63

**Тексты** (1)

- [low] с. 173 — с. 175: 3 стр., 870 слов не цитирует ни одна запись; headings: INDEX; Adlet Shaman; Adlet Warrior; Arkhiv; near: Дмитрий Иванович Меркулов; Катя Стефановна Меркулова; Могила Неизвестного Солдата

**Картинки** (55)

- [high] с. 7: 1 карт. (2571×1145); без картинки: Леонард Фанмур (character), Клемент (creature), Нейронное семя (item)
- [high] с. 11: 1 карт. (2571×1145); без картинки: Кассета диктофона Фанмур (item)
- [high] с. 14: 2 карт. (911×564, 2571×1145); без картинки: Советская рация Ховенхэма (item)
- [high] с. 18: 1 карт. (2571×1145); без картинки: Слуги и охрана Дандэлион-хауса (character), Портфель Гуджона (item), Рация Гуджона на частоте 402 (item)
- [high] с. 22: 1 карт. (1338×1705); без картинки: Гас Кэмпбелл (character), Валери Браун (character)
- [high] с. 27: 1 карт. (1205×1247); без картинки: Эмили Макартур (character), Иголки Эпплби (item)
- [high] с. 35: 1 карт. (911×1614); без картинки: Иосиф Денисович Мамыкин (character), Станимир Павлович Тимошкин (character), Досье Ефимова о N и Секции 46 (item)
- [high] с. 36: 1 карт. (911×1358); без картинки: Станимир Павлович Тимошкин (character)
- [high] с. 39: 1 карт. (911×1804); без картинки: Лорен Уикс (character), «Опасные истины» (item)
- [high] с. 40: 1 карт. (2571×1145); без картинки: Лорен Уикс (character)
- [high] с. 49: 2 карт. (911×707, 911×1804); без картинки: Милослав Олегович Агапов (character)
- [high] с. 52: 2 карт. (911×1464, 753×546); без картинки: Обычный горожанин (character), «Опасные истины» (item)
- [high] с. 57: 1 карт. (1899×792); без картинки: «Опасные истины» (item)
- [high] с. 58: 1 карт. (911×1134); без картинки: Джонатан Кэрнс (character), «Опасные истины» (item)
- [high] с. 63: 1 карт. (2571×1145); без картинки: Компрометирующие снимки Масгрейва (item)
- [high] с. 64: 1 карт. (1899×792); без картинки: Мистер Сноу (character)
- [high] с. 66: 1 карт. (1899×1234); без картинки: Айдын Дикмен (character), Мистер Сноу (character), Компрометирующие снимки Масгрейва (item)
- [high] с. 67: 2 карт. (1899×1650, 1899×903); без картинки: Мистер Сноу (character)
- [high] с. 72: 1 карт. (911×1317); без картинки: Илиас Маринос (character)
- [high] с. 74: 1 карт. (911×723); без картинки: Айдын Дикмен (character), Илиас Маринос (character)
- [high] с. 75: 1 карт. (2571×1145); без картинки: Айдын Дикмен (character), Письма Дикмена к ван Рейну (item), Бумаги о фрахте гидросамолёта (item)
- [high] с. 76: 1 карт. (911×854); без картинки: Айдын Дикмен (character), Мистер Сноу (character), Фреска церкви Святого Евфимиана (item)
- [high] с. 89: 1 карт. (1899×1249); без картинки: Тру'нембра, Ангел музыки («Каденция») (creature)
- [high] с. 95: 1 карт. (2571×1145); без картинки: Бертран Мейсон (character), Чарльз Хендерсон (character), Флоренс Симпсон (character), Моррис Купер-Чеймберс (character), Томас Паркинсон (character)
- [high] с. 102: 1 карт. (2571×1145); без картинки: Солдаты и ополченцы ФРЕТИЛИН (character), Индонезийские солдаты (character), Список членов ФРЕТИЛИН (item), Подброшенные документы (item)
- [high] с. 104: 1 карт. (1899×1249); без картинки: Индонезийские солдаты (character), Дневник Америку (item), Список членов ФРЕТИЛИН (item)
- [high] с. 122: 1 карт. (2571×1145); без картинки: Рикинсон (character)
- [high] с. 126: 1 карт. (911×1295); без картинки: Абрам Хедстром (character), Ги Коте (character), Жозетта Доре (character), Голос из царства снов (handout), Конверт N: генеалогия Олсена (item)
- [high] с. 149: 1 карт. (2571×1145); без картинки: Антон Фёдорович Костин (character), Ботаник Икс (character), Пётр Иванович Кузнецов (character), Список западных агентов (item)
- [high] с. 150: 1 карт. (911×1467); без картинки: Антон Фёдорович Костин (character), Список западных агентов (item)
- [high] с. 159: 1 карт. (2571×1145); без картинки: Ордер на арест Абрамова (item), Фотографии Аганина (item)
- [high] с. 160: 1 карт. (1899×1197); без картинки: Блокнот Абрамова (item), Фотографии Аганина (item)
- [high] с. 162: 1 карт. (1899×1768); без картинки: Пётр Иванович Кузнецов (character)
- [high] с. 165: 2 карт. (1899×600, 903×1150); без картинки: Архив (character), Дмитрий Иванович Меркулов (character), Наталья Евгеньевна Меркулова (character), Список западных агентов (item)
- [medium] с. 1: 2 карт. (2549×3316, 2083×423); на странице: Операция «Лужа», Лужи становятся озёрами
- [medium] с. 8: 1 карт. (1863×788); на странице: Кладбище Боу (location), Станция Степни-Ист (location), Кладбище Боу: дополнение к инструктажу (scene), Инструктаж в Биллингсгейте (scene), Операция «Озеро» (scene)
- [medium] с. 34: 1 карт. (2571×1145); на странице: Рейкьявик (location), Издательство «Сияющее слово» (organization)
- [medium] с. 41: 2 карт. (1863×1311, 911×900); на странице: Рейкьявик (location), Инструктаж N (scene)
- [medium] с. 53: 1 карт. (1899×2633); на странице: Лаугардальсхёлль: матч века (scene)
- [medium] с. 55: 2 карт. (911×1119, 911×752); на странице: Логово Марквардта (scene)
- [medium] с. 59: 1 карт. (2571×1145); на странице: Как держать темп (scene), Вознесение Марквардта (scene)
- [medium] с. 62: 2 карт. (2548×3291, 648×386); на странице: Каденция
- [medium] с. 78: 1 карт. (1899×915); на странице: Ангары самолётов (Акротири) (location), Арсенал (Акротири) (location), Банк (Акротири) (location), Ангары бомбардировщиков (Акротири) (location), Книжный магазин (Акротири) (location)
- [medium] с. 86: 1 карт. (2571×1145); на странице: Ангары бомбардировщиков (Акротири) (location), Госпиталь принцессы Марии (location), Беженцы и нарастающие сбои (scene), Доклад Найту (scene)
- [medium] с. 91: 1 карт. (2571×1145); на странице: Изгнание Тру'нембры (scene), Двор Азатота (scene), Занять место Фредерикса (scene)
- [medium] с. 132: 2 карт. (1899×1620, 2571×1145); на странице: PIN-EB (location), PIN-EB: снаружи (scene), Белый медведь (scene)
- [medium] с. 145: 1 карт. (1899×2622); на странице: Генри Уинкл, Карл Сандерсон, Проклятие вендиго
- [medium] с. 148: 2 карт. (2548×3291, 745×433); на странице: Нечистая сила
- [medium] с. 156: 1 карт. (1899×1610); на странице: Павильон «Космос» (location), Засада у ракеты «Восток» (scene), Охота КГБ (scene)
- [medium] с. 157: 1 карт. (1899×2605); на странице: Нечистая сила
- [low] с. 5: 1 карт. (406×584); на странице: Лужи становятся озёрами
- [low] с. 33: 1 карт. (705×494); на странице: Форсирующий ход
- [low] с. 87: 1 карт. (911×502); на странице: Ангары самолётов (Акротири) (location), Встреча с Цанном (scene), Доклад Найту (scene)
- [low] с. 93: 1 карт. (746×322); на странице: Стражи леса
- [low] с. 121: 1 карт. (623×526); на странице: Операция «Хедер», Операция «Хедер»

**Связи** (6)

- [low] `wwc-covert-actions-en/scene/cadenza-court-of-azathoth` Двор Азатота — сцена без места; сценарий wwc-covert-actions-en/scenario/cadenza
- [low] `wwc-covert-actions-en/scene/header-debriefing` Отчёт — сцена без места; сценарий wwc-covert-actions-en/scenario/operation-header
- [low] `wwc-covert-actions-en/scene/header-h-mission` Миссия H — сцена без места; сценарий wwc-covert-actions-en/scenario/operation-header
- [low] `wwc-covert-actions-en/scene/header-n-mission` Миссия N: курьер «Хедер» — сцена без места; сценарий wwc-covert-actions-en/scenario/operation-header
- [low] `wwc-covert-actions-en/scene/header-official-briefing` Официальный брифинг в Лэнгли — сцена без места; сценарий wwc-covert-actions-en/scenario/operation-header
- [low] `wwc-covert-actions-en/scene/unclean-meeting-arkhiv` Встреча с Архивом — сцена без места; сценарий wwc-covert-actions-en/scenario/the-unclean

**Контекст** (1)

- [low] `wwc-covert-actions-en/character/mr-snow` Мистер Сноу — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Эпоха — 1970-е (1940s-1980s, Р-252). Статблока в книге нет; личность — на

### Horror on the Orient Express, Book III: Italy & Beyond (англ., 7e) (`hotoe-book-3-en`) — 54

**Тексты** (2)

- [low] с. 2 (физ. 4) — с. 4 (физ. 6): 2 стр., 275 слов не цитирует ни одна запись; headings: Dedication; Scholar, Mentor, Friend; Follow Chaosium on Twitter @Chaosium_Inc; Follow Chaosium on; near: Хлеб и камень
- [low] с. 268 (физ. 270) — с. 271 (физ. 273): 4 стр., 2157 слов не цитирует ни одна запись; headings: Index of Significant & Useful Entries; Adelsberg (ex-Austria, see Postumia); Aleksic, Dragan (historical Serb Dadaist painter) 146,; Antiquities Collector (See Baba Yaga, grandmother); near: Вурский храм; Вурский храм: внутреннее святилище; Вурский храм: вход

**Картинки** (51)

- [high] с. 9 (физ. 11): 1 карт. (936×996); без картинки: Джованни Стальяни (character)
- [high] с. 47 (физ. 49): 2 карт. (432×576, 455×728); без картинки: Маркиз Бонифаций Монферратский (character), Энрико Дандоло (character)
- [high] с. 50 (физ. 52): 2 карт. (451×648, 455×728); без картинки: Сэр Готмарис (character)
- [high] с. 75 (физ. 77): 1 карт. (455×725); без картинки: Бледик (character), Культист Освобождённой плоти (character), Седефкар (character), Франкский рыцарь (character), Франкский латник (character)
- [high] с. 91 (физ. 93): 4 карт. (384×792, 389×792, 384×609, 389×624); без картинки: Антони Термона (character), Франческо Арканджели (character)
- [high] с. 142 (физ. 144): 1 карт. (936×884); без картинки: Солдаты белградской армии (character), Радмило Бошкович (character)
- [high] с. 163 (физ. 165): 1 карт. (936×884); без картинки: Андро Турато (character), Боюн Касун (character), Якоб Турато (character), Йован Касун (character), Карел Жупан (character)
- [high] с. 172 (физ. 174): 1 карт. (453×751); без картинки: Курион Лонгин (character)
- [high] с. 204 (физ. 206): 2 карт. (939×921, 941×792); без картинки: Петар Ритихт (character)
- [high] с. 208 (физ. 210): 3 карт. (451×629, 453×495, 937×435); без картинки: Сербские драчуны (шестеро) (character), Мехмед Хасанович (character), Драган Илич (character), Турецкие драчуны (шестеро) (character)
- [high] с. 222 (физ. 224): 2 карт. (451×669, 453×293); без картинки: Кчерка (character), Тёмная молодь Шуб-Ниггурат («Избушка в лесу») (creature), Костяная дудка-свисток (item)
- [medium] с. -1 (физ. 1): 1 карт. (1224×1585); страницу не цитирует никто
- [medium] с. 0 (физ. 2): 1 карт. (1275×1650); страницу не цитирует никто
- [medium] с. 1 (физ. 3): 1 карт. (1297×1009); страницу не цитирует никто
- [medium] с. 3 (физ. 5): 1 карт. (1152×1512); страницу не цитирует никто
- [medium] с. 20 (физ. 22): 1 карт. (432×313); без картинки: Левая нога Симулякра Седефкара (item), Капитан Гийом Дюбуа (character), Жан Буше (character)
- [medium] с. 26 (физ. 28): 1 карт. (432×308); без картинки: Левая нога Симулякра Седефкара (item), Марко Гременчи (дед) (character)
- [medium] с. 31 (физ. 33): 1 карт. (432×305); без картинки: Левая нога Симулякра Седефкара (item), Антонио Гременчи (character), Марко Гременчи (дед) (character), Синьор Реццониани (character), Конторские книги Гременчи (item)
- [medium] с. 87 (физ. 89): 1 карт. (453×412); без картинки: Франческо Арканджели (character)
- [medium] с. 95 (физ. 97): 2 карт. (384×412, 389×404); без картинки: Братья кожи (Триест) (character), Чезаре Друни (character), Фахим Салле (character), Хельмут Гроссингер (character)
- [medium] с. 99 (физ. 101): 2 карт. (384×412, 389×404); без картинки: Фахим Салле (character)
- [medium] с. 133 (физ. 135): 1 карт. (453×370); без картинки: Андро Турато (character), Боюн Касун (character), Якоб Турато (character), Язмина Морич (character), Йован Касун (character)
- [medium] с. 143 (физ. 145): 2 карт. (449×542, 451×370); без картинки: Бранко Янкович (character), Камила Ханак (character), Михаэль Лончар (character), Ненад Жупан (character)
- [medium] с. 146 (физ. 148): 1 карт. (432×475); без картинки: Язмина Морич (character), Радмило Бошкович (character), Полицейские Винковци (character)
- [medium] с. 152 (физ. 154): 1 карт. (459×418); без картинки: Сэр Михо Дубровницкий (character), Падован (character), Ячейка 187: ящик доктора Морича (item), Ключ и квитанция ячейки 187 (item)
- [medium] с. 153 (физ. 155): 1 карт. (459×418); без картинки: Преграда святого Гавриила (item), Ячейка 187: ящик доктора Морича (item), Архив Ордена Благородного Щита (item), Тирский тетрадрахм (item), Записная книжка доктора Морича (tome)
- [medium] с. 155 (физ. 157): 1 карт. (936×884); на странице: Мимс Сахис (scene)
- [medium] с. 168 (физ. 170): 4 карт. (357×631, 380×649, 391×631, 391×649); без картинки: Евдокия (character)
- [medium] с. 173 (физ. 175): 1 карт. (455×361); без картинки: Евдокия (character), Лоренц (character), Набадиас (character)
- [medium] с. 176 (физ. 178): 1 карт. (455×630); без картинки: Курион Лонгин (character)
- [medium] с. 188 (физ. 190): 1 карт. (455×558); без картинки: Адосина (character), Культист Освежёванных (character), Рикимар (character)
- [medium] с. 193 (физ. 195): 2 карт. (451×396, 455×567); без картинки: Евдокия (character), Теодорих (character)
- [medium] с. 194 (физ. 196): 1 карт. (451×323); без картинки: Азиний Равила (character), Беласир из Тихамы (character), Даманаис из Саварии (character), Эмерик из свевов (character), Галерий Эводис (character)
- [medium] с. 211 (физ. 213): 2 карт. (451×641, 453×495); без картинки: Кристиян Филопович (character), Влея Ради (character), Разрешение на вывоз древностей (item)
- [medium] с. 213 (физ. 215): 2 карт. (432×514, 432×347); без картинки: Ана Филопович (character), Петар Ритихт (character)
- [medium] с. 272 (физ. 274): 1 карт. (1445×1116); страницу не цитирует никто
- [low] с. 2 (физ. 4): 1 карт. (487×540); страницу не цитирует никто
- [low] с. 7 (физ. 9): 2 карт. (451×564, 937×407); на странице: Поездка из Милана (scene)
- [low] с. 45 (физ. 47): 2 карт. (455×542, 432×302); на странице: «Дьявольское подобие»: вводная раздатка, «Дьявольское подобие»: итоговая раздатка, Тёмный крестоносец
- [low] с. 46 (физ. 48): 1 карт. (432×302); на странице: Золотой Рог (location)
- [low] с. 89 (физ. 91): 4 карт. (384×792, 389×792, 384×609, 389×624); на странице: Окрестности Триеста (location), Гротта-Гиганте (location), Отель «Ваноли» (location), Изыскания (scene)
- [low] с. 117 (физ. 119): 1 карт. (451×408); на странице: Загреб (location), Город колоколов (location), Подарок (scene)
- [low] с. 126 (физ. 128): 1 карт. (451×399); на странице: Загреб (location), Город колоколов (location), Конец (scene)
- [low] с. 131 (физ. 133): 1 карт. (451×740); на странице: Винковци (location)
- [low] с. 134 (физ. 136): 2 карт. (580×884, 584×888); на странице: Винковци (location), Окрестности Винковци (location), Прибытие в Винковци (scene)
- [low] с. 141 (физ. 143): 2 карт. (449×446, 449×359); на странице: Отель «Лернер» (location), Охотничья усадьба «Ловачки-Дворац» (location), Народная армия правосудия (organization), Отель «Лернер» (scene), Охотничья усадьба «Ловачки-Дворац» (scene)
- [low] с. 167 (физ. 169): 3 карт. (432×520, 451×743, 454×627); на странице: Фортес Фальконес (organization), Заключение: византийский вампир (scene)
- [low] с. 171 (физ. 173): 3 карт. (451×743, 454×627, 449×560); на странице: Константинополь 330: Курия (location), Встреча с магистром армии (scene), Курия (scene)
- [low] с. 175 (физ. 177): 1 карт. (449×588); на странице: Временный лагерь у форпоста Гилиан (location), Форпост Гилиан (location), Лидийская граница (330 год) (location), Кизик (scene), Форпост Гилиан: встреча с центенарием Лонгином (scene)
- [low] с. 186 (физ. 188): 2 карт. (451×473, 451×444); на странице: Вурский храм: горный проход (location), Вурский храм: плато стоячих камней (location), Вурский храм: шахта и чёрная завеса (location), Вурский храм (location), След, ущелье и плато (scene)
- [low] с. 191 (физ. 193): 2 карт. (451×465, 455×351); на странице: Константинополь 330: Ипподром (location), Снова Константинополь (scene), Праздник Великого открытия (scene), Внутреннее святилище: последняя битва (scene)

**Контекст** (1)

- [low] `hotoe-book-3-en/location/sanguis-acropolis` Константинополь 330: Акрополь — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по страницам книги (печатная страница = физическая − 2). Акрополь есть только в ключе карты; описания в тексте нет.

### The Children of Fear: A 1920s Campaign Across Asia (англ., 7e) (`children-of-fear-en`) — 51

**Тексты** (2)

- [low] с. 0 (физ. 1) — с. 6 (физ. 7): 6 стр., 1485 слов не цитирует ни одна запись; headings: T he C hildren of F ear; C hildren of F ear; Buddhist monk and explorer Hiuen-Tsiang—immortalized; Against weird cults, bizarre magic, and otherworldly; near: Агарта; Агарти; Акбар
- [low] с. 412 (физ. 413) — с. 417 (физ. 418): 4 стр., 875 слов не цитирует ни одна запись; headings: INDEX; SPELLS; PLAYER HANDOUTS; CONTRIBUTOR BIOGRAPHIES

**Картинки** (41)

- [high] с. 52 (физ. 53): 2 карт. (888×580, 829×541); без картинки: «Записки о Западном крае эпохи Великой Тан» (item)
- [high] с. 109 (физ. 110): 1 карт. (1193×1553); без картинки: Джеймс Страдвик (character), Мойра Абернети (character)
- [high] с. 114 (физ. 115): 2 карт. (1048×1324, 989×1288); без картинки: Хасина Моиз (character), Шри Бадат (character), Ятхини (character)
- [high] с. 128 (физ. 129): 1 карт. (868×566); без картинки: Семь ритуальных чаш Падмасамбхавы (item)
- [high] с. 130 (физ. 131): 2 карт. (708×560, 621×485); без картинки: Гарольд Харгривз (character), Семь ритуальных чаш Падмасамбхавы (item)
- [high] с. 133 (физ. 134): 1 карт. (868×566); без картинки: Платок с монограммой «RFM» (item)
- [high] с. 260 (физ. 261): 2 карт. (1200×784, 1140×743); без картинки: Молоко снежного льва (item)
- [high] с. 283 (физ. 284): 2 карт. (652×780, 557×713); без картинки: Гханта Ашоки (item), Ваджра Ашоки (item), Пять нектаров священной коровы (item)
- [high] с. 290 (физ. 291): 1 карт. (1252×1592); без картинки: Динеш (character), Сисирама (creature), Знак Сисирамы (item)
- [medium] с. 3 (физ. 4): 1 карт. (952×669); страницу не цитирует никто
- [medium] с. 29 (физ. 30): 1 карт. (1193×1553); на странице: Американская школа археологии (location), Пекин (location)
- [medium] с. 35 (физ. 36): 4 карт. (620×756, 553×708, 1200×680, 1107×577); на странице: Пекинский университет (location), Приглашение на лекцию (scene)
- [medium] с. 42 (физ. 43): 2 карт. (1084×1376, 1027×1339); на странице: Увядающее великолепие 3: заметки о Шёлковом пути
- [medium] с. 43 (физ. 44): 2 карт. (1128×752, 1035×675); на странице: Беседа за канапе (scene), Протест студентов (scene)
- [medium] с. 82 (физ. 83): 1 карт. (1193×1553); на странице: Келья Тензина Калсанга (location), Необычное приглашение (scene), Лицом к лицу: статуя, что ожила (scene)
- [medium] с. 83 (физ. 84): 3 карт. (1193×1553, 1004×1272, 949×1237); на странице: Врата 3: Шамбала по рассказу Тензина Калсанга, Век катастроф, Кали-юга
- [medium] с. 85 (физ. 86): 2 карт. (1028×1300, 964×1257); на странице: Врата 4: Падмасамбхава
- [medium] с. 164 (физ. 165): 2 карт. (1016×664, 954×623); на странице: Садху, вымазанный пеплом (scene), Начистоту (scene)
- [medium] с. 165 (физ. 166): 2 карт. (1016×664, 954×623); на странице: Садху, вымазанный пеплом (scene), Бенарес (location)
- [medium] с. 175 (физ. 176): 2 карт. (1160×756, 1098×716); на странице: Обряд, часть вторая: пляска смерти (scene)
- [medium] с. 207 (физ. 208): 2 карт. (1016×924, 954×884); на странице: Выгодный обмен (scene)
- [medium] с. 212 (физ. 213): 2 карт. (1016×924, 954×884); на странице: Сухая долина (круг пиршества) (location), Кам (location), Свиток готов (scene), Круг пиршества (scene), Чамдо (location)
- [medium] с. 213 (физ. 214): 2 карт. (1016×664, 952×621); на странице: Круг пиршества (scene)
- [medium] с. 228 (физ. 229): 2 карт. (1076×1360, 1013×1320); на странице: Освобождение 1: река Ярлунг-Цангпо, Брахмапутра, Дибанг
- [medium] с. 245 (физ. 246): 2 карт. (1004×1272, 949×1237); на странице: Освобождение 2: «Чтобы закрыть Врата», пять видов мяса, кьилкхор
- [medium] с. 261 (физ. 262): 2 карт. (1200×784, 1140×743); на странице: Обретённый рай? Шамбала (scene)
- [medium] с. 273 (физ. 274): 2 карт. (1036×1312, 974×1269); на странице: Дэниел Мортимер, Раздатка «Духи 1»: Прекрасная тюрьма, Прекрасная тюрьма
- [medium] с. 282 (физ. 283): 2 карт. (1104×1400, 1046×1363); на странице: Раздатка «Духи 2a»: Чтобы закрыть Врата, пять ядов
- [low] с. 78 (физ. 79): 1 карт. (912×475); на странице: Библиотечная пещера (location), Тайная пещера (передняя комната) (location), Нашедшему — своё: вскрытие тайника (scene)
- [low] с. 87 (физ. 88): 2 карт. (972×516, 913×476); на странице: Шаг за шагом: путь к Вратам Агарты (scene), Значит, мимо: отказ от приглашения (scene)
- [low] с. 98 (физ. 99): 1 карт. (868×566); на странице: Пустыня Такла-Макан (location), Таримская впадина (location)
- [low] с. 136 (физ. 137): 2 карт. (696×832, 595×762); на странице: Дом Муркрофта (location), Больница леди Рединг (location), Британский кантонмент (location), Улица сказителей (location), Возвращение чаш (scene)
- [low] с. 157 (физ. 158): 1 карт. (456×596); на странице: Демон-скорпион, Шри Читипати, Владыка и Владычица мест кремации, дхармапала
- [low] с. 162 (физ. 163): 1 карт. (868×566); на странице: Публичная библиотека Раджгира (location), Начистоту (scene), Раджгир (location)
- [low] с. 163 (физ. 164): 1 карт. (868×566); на странице: Начистоту (scene)
- [low] с. 183 (физ. 184): 2 карт. (432×637, 364×591); на странице: Агхор Калидасджи, Санджит Чопра, Глава 4. Старые кости
- [low] с. 346 (физ. 347): 1 карт. (510×410); на странице: Приложение B. Заклинания, Сиддхи меча, Телепатия
- [low] с. 399 (физ. 400): 1 карт. (336×404); на странице: Чан Мэй, Чарльз Локхарт, Эудора Локхарт
- [low] с. 413 (физ. 414): 1 карт. (429×612); страницу не цитирует никто
- [low] с. 414 (физ. 415): 2 карт. (429×592, 429×612); страницу не цитирует никто
- [low] с. 415 (физ. 416): 2 карт. (429×594, 429×612); страницу не цитирует никто

**Контекст** (8)

- [low] `children-of-fear-en/character/spirits-nalanda-laborers` Рабочие раскопок Наланды — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); печатная страница = физическая − 1. Глава 7 «Spirits of the Earth» (с. 269–302). Имена придуманы (Р-151), в книге — «half a dozen bur
- [low] `children-of-fear-en/character/spirits-priestesses-of-sitala-devi` Жрицы Шиталы Деви — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); печатная страница = физическая − 1. Глава 7 «Spirits of the Earth» (с. 269–302). Имена придуманы (Р-151), в книге — «a priestess of S
- [low] `children-of-fear-en/location/gates-pantukou` Пантукоу — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); печатная страница = физическая − 1. Номер ключа карты «The Kansu Corridor 1923».
- [low] `children-of-fear-en/location/gates-sian-small-goose-pagoda` Малая пагода диких гусей — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); печатная страница = физическая − 1.
- [low] `children-of-fear-en/location/gates-starry-valley` Звёздная долина — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); печатная страница = физическая − 1. Номер ключа карты «The Kansu Corridor 1923».
- [low] `children-of-fear-en/location/gates-tang-chin-gap` Проход Танцзинь — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); печатная страница = физическая − 1. Номер ключа карты «The Kansu Corridor 1923».
- [low] `children-of-fear-en/location/gates-tankar` Танкар — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); печатная страница = физическая − 1. Номер ключа карты «The Kansu Corridor 1923»; если глава 5 или 3 описывает это место подробнее, он
- [low] `children-of-fear-en/location/gates-yang-pass` Перевал Ян — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); печатная страница = физическая − 1. Номер ключа карты «The Kansu Corridor 1923».

### World War Cthulhu - Cold War - Our American Cousins (`wwc-our-american-cousins-en`) — 49

**Тексты** (2)

- [low] с. 2: 1 стр., 248 слов не цитирует ни одна запись; headings: OUR AMERICAN COUSINS; Published by Cubicle 7 Entertainment Ltd; Disclaimer; near: Брокенский призрак; Введение («Американские кузены»); Разведывательное сообщество США в 1970-е
- [low] с. 124 — с. 126: 3 стр., 684 слов не цитирует ни одна запись; headings: OUR AMERICAN COUSINS; Academic Investigation into the Mythos; Scenarios for American Investigators; Africa; near: Ким Сьонг

**Картинки** (47)

- [high] с. 20: 2 карт. (911×1678, 911×1371); без картинки: Дункан Кэмпбелл (character)
- [high] с. 59: 4 карт. (1882×687, 1631×472, 802×957, 890×538); без картинки: Чепмен Пинчер (character)
- [high] с. 60: 5 карт. (659×1272, 860×962, 1628×759, 1155×588…); без картинки: Дункан Кэмпбелл (character)
- [high] с. 61: 4 карт. (503×447, 1812×673, 1858×779, 1000×562); без картинки: Дункан Кэмпбелл (character)
- [high] с. 63: 4 карт. (1092×612, 1999×676, 608×857, 845×1097); без картинки: Марина Келлетт (character)
- [high] с. 73: 4 карт. (610×1174, 1797×794, 952×396, 1983×718); без картинки: Аугусто Пиночет (character)
- [high] с. 85: 1 карт. (1863×1016); без картинки: Мэй Сианук (character), Чернота (item)
- [high] с. 86: 2 карт. (951×1270, 1863×805); без картинки: Филип К. Дик (character)
- [high] с. 87: 1 карт. (1863×2309); без картинки: Филип К. Дик (character)
- [medium] с. 1: 2 карт. (2647×3504, 2082×564); страницу не цитирует никто
- [medium] с. 4: 1 карт. (2604×1182); на странице: Введение («Американские кузены»), Секция 46 и разведывательное сообщество США
- [medium] с. 5: 1 карт. (2604×1182); на странице: Секция 46 и разведывательное сообщество США, Расследования Мифов правительством США
- [medium] с. 6: 1 карт. (2604×1251); на странице: Расследования Мифов правительством США
- [medium] с. 8: 1 карт. (2604×1182); на странице: Адаптация сценариев World War Cthulhu: Cold War для американских сыщиков, Тон и содержание («Американские кузены»)
- [medium] с. 9: 2 карт. (1863×1847, 595×775); на странице: Ричард Никсон, «Фамильные драгоценности», «Фамильные драгоценности»
- [medium] с. 10: 2 карт. (1863×1532, 1337×1544); на странице: «Фамильные драгоценности», Упадок: Соединённые Штаты в 1970-е, Уотергейт
- [medium] с. 18: 2 карт. (1863×1824, 694×916); на странице: Дж. Эдгар Гувер, Федеральное бюро расследований в 1970-е
- [medium] с. 21: 1 карт. (911×2135); на странице: Разведывательное управление ВМС США (РУВМС) (organization), Секретная служба США (organization)
- [medium] с. 22: 1 карт. (1863×2645); на странице: Секция 46 и американские связи
- [medium] с. 23: 1 карт. (1863×1961); на странице: Заметка о гендере, Секция 46 и американские связи, Избранная библиография («Американские кузены»)
- [medium] с. 25: 1 карт. (2604×1182); на странице: Внутренние брифинги, Организованная преступность в США 1970-х
- [medium] с. 30: 1 карт. (891×1152); на странице: Симбионистская армия освобождения, Внутренние миссии
- [medium] с. 33: 1 карт. (2604×1182); на странице: Внутренние миссии
- [medium] с. 38: 1 карт. (1384×1744); на странице: Пешавар (location)
- [medium] с. 42: 1 карт. (1384×1744); на странице: Горы Эльбурс (location)
- [medium] с. 51: 2 карт. (911×1299, 1384×1744); на странице: Боливия («Американские кузены»), Центральная и Южная Америка («Американские кузены»), Радио «Свободная Европа» / Радио «Свобода»
- [medium] с. 56: 1 карт. (951×1264); на странице: Гаити («Американские кузены»)
- [medium] с. 57: 1 карт. (2604×1650); на странице: Досье Хранителя («Американские кузены»)
- [medium] с. 62: 3 карт. (1952×673, 1888×2883, 787×1160); на странице: Досье «Зима недовольства»
- [medium] с. 64: 5 карт. (1858×859, 1980×475, 1313×693, 1000×750…); на странице: Досье «Сеять хаос», COINTELPRO (контрразведывательная программа ФБР), Операция MHCHAOS
- [medium] с. 65: 3 карт. (1981×710, 475×1968, 1154×1617); на странице: Досье «Сеять хаос»
- [medium] с. 66: 5 карт. (485×1863, 1839×770, 485×1880, 665×261…); на странице: Досье «Капли DEW»
- [medium] с. 67: 3 карт. (1857×530, 1955×779, 1044×748); на странице: Досье «Капли DEW»
- [medium] с. 68: 4 карт. (1857×544, 596×2024, 1045×1650, 983×471); на странице: Досье «Славные парни»
- [medium] с. 70: 6 карт. (626×1481, 2016×305, 1215×777, 1087×770…); на странице: Досье «Белый жар»
- [medium] с. 71: 5 карт. (1979×770, 1298×1481, 2002×794, 365×1578…); на странице: Досье «Белый жар»
- [medium] с. 74: 3 карт. (631×1866, 457×2024, 997×1418); на странице: Досье «Поля смерти»
- [medium] с. 75: 4 карт. (797×1733, 542×1930, 1915×1552, 1079×644); на странице: Досье «Поля смерти»
- [medium] с. 76: 1 карт. (1863×1588); на странице: Академические исследования Мифов, Выше грифа «Совершенно секретно»: США
- [medium] с. 77: 1 карт. (1863×2645); на странице: Магна Матер, Академические исследования Мифов
- [medium] с. 78: 2 карт. (1863×1118, 1384×1744); на странице: «Кровь» (культ Шагнер Фана) (organization)
- [medium] с. 82: 1 карт. (951×1237); на странице: Упыри, короли подземного мира, Грот-Голка, ужас на краю света, Ми-го, грибы с Юггота («Американские кузены»)
- [medium] с. 88: 1 карт. (911×770); на странице: Горы Гарц (окрестности Вернигероде) (location), Станция прослушивания «Уриан» (location)
- [medium] с. 91: 2 карт. (1863×1319, 824×844); на странице: Контора «Баум экспортс» (location), Брифинг миссии (scene), Контора «Баум экспортс» (scene)
- [medium] с. 94: 1 карт. (1384×1744); на странице: Конспиративная квартира SIS в Пренцлауэр-Берге (location), «Убежище» Баума (scene), Вывод (эксфильтрация) (scene)
- [medium] с. 103: 1 карт. (951×1264); на странице: Фольксполицай (Народная полиция ГДР) (organization), Женщина в чёрном фургоне (scene), Плёнка (scene), Фольксполицай (scene)
- [medium] с. 116: 1 карт. (1384×1744); на странице: Чудища озёр Мемфремейгог и Уиллоуби, Школьница исчезает в Грейт-Смоки-Маунтинс, Бродячий пень Риджуэя

### Fear's Sharp Little Needles (`fears-sharp-little-needles-en`) — 42

**Тексты** (2)

- [low] с. 2 (физ. 3): 1 стр., 164 слов не цитирует ни одна запись; headings: Dedications; FEAR’S SHARP LITTLE NEEDLES; Copyright ©2018 by Stygian Fox; Printed on Earth
- [low] с. 6 (физ. 7): 1 стр., 555 слов не цитирует ни одна запись; headings: Introduct io n; near: Tormiss CRD, модель Z-17; И тут явился Жнец; Исследовательский центр Уинока-Пойнт

**Картинки** (10)

- [high] с. 52 (физ. 53): 1 карт. (486×1138); без картинки: Элис Миллер (character), Карл Миллер (character), Казимир Мартен (character), Клэр (character), Клод Дюмонт (character)
- [high] с. 80 (физ. 81): 1 карт. (1013×1214); без картинки: Доктор Мира Сагар (character)
- [high] с. 81 (физ. 82): 1 карт. (1080×616); без картинки: Бернард Дэвис (character), Эдмунд Смит (character), Джозефина Дэвис (character), Ребекка Джонс (character), Тереза Смит (character)
- [high] с. 155 (физ. 156): 2 карт. (491×264, 1008×662); без картинки: Эпифани Фарнсуорт (character), Папка «Проект “Газлайт”» (item), Легенды и фольклор Аппалачей (запрещённый первый черновик) (tome)
- [high] с. 159 (физ. 160): 1 карт. (1018×1371); без картинки: Джеймс Синклер (character), Роуз Уайатт Синклер (character), Вильма Родригес (character)
- [high] с. 162 (физ. 163): 1 карт. (736×1078); без картинки: Доктор Эмили Чанг (character), Джеймс Чанг (character), Доктор Роберт Чанг (character), Лейтенант Том Баркли (character)
- [high] с. 163 (физ. 164): 1 карт. (941×491); без картинки: Бо Джонсон (character), Сью Джонсон (character), Лейтенант Том Баркли (character), Раздатка «Флеботомия» 5: легенды о жизни без головы (handout), Согласие на удочерение Лондон (item)
- [high] с. 164 (физ. 165): 1 карт. (1011×409); без картинки: Джулз Томас (character), Мария Фарнсуорт (character), Роберт Палмер (character), Согласие на удочерение Лондон (item)
- [high] с. 168 (физ. 169): 1 карт. (1000×1154); без картинки: Фанг (character), Вильма Родригес (character)
- [medium] с. 121 (физ. 122): 1 карт. (589×444); без картинки: Анита Симмонс (character), Превращённые люди (character), Дерек Кляйн (character), Эльвира Сондерс (character), Софи Маккендрик (character)

**Связи** (17)

- [low] `fears-sharp-little-needles-en/scene/dissociation-examining-vessels` Осмотр сосудов (сейчас и позже) — сцена без места; сценарий fears-sharp-little-needles-en/scenario/dissociation
- [low] `fears-sharp-little-needles-en/scene/dissociation-survivors` Выжившие — сцена без места; сценарий fears-sharp-little-needles-en/scenario/dissociation
- [low] `fears-sharp-little-needles-en/scene/hatteras-video-of-the-attack` Видео нападения — сцена без места; сценарий fears-sharp-little-needles-en/scenario/hatteras-reef
- [low] `fears-sharp-little-needles-en/scene/reaper-missing-couple` Пропавшая пара — сцена без места; сценарий fears-sharp-little-needles-en/scenario/reaper
- [low] `fears-sharp-little-needles-en/scene/reaper-resolutions` Развязка — сцена без места; сценарий fears-sharp-little-needles-en/scenario/reaper
- [low] `fears-sharp-little-needles-en/scene/separation-missing-persons-research` Поиск похожих пропавших — сцена без места; сценарий fears-sharp-little-needles-en/scenario/separation-anxiety
- [low] `fears-sharp-little-needles-en/scene/separation-mythos-research` Поиск в источниках о Мифах — сцена без места; сценарий fears-sharp-little-needles-en/scenario/separation-anxiety
- [low] `fears-sharp-little-needles-en/scene/sins-confessions` Признания — сцена без места; сценарий fears-sharp-little-needles-en/scenario/sins-of-my-youth
- [low] `fears-sharp-little-needles-en/scene/sores-calling-the-hospital` Звонок в больницу — сцена без места; сценарий fears-sharp-little-needles-en/scenario/sores
- [low] `fears-sharp-little-needles-en/scene/sores-their-turn` Теперь их очередь — сцена без места; сценарий fears-sharp-little-needles-en/scenario/sores
- [low] `fears-sharp-little-needles-en/scene/tormiss-crossing-the-cultists` Столкновение с культистами — сцена без места; сценарий fears-sharp-little-needles-en/scenario/tormiss
- [low] `fears-sharp-little-needles-en/scene/tormiss-doctor-patient` Нарушение врачебной тайны — сцена без места; сценарий fears-sharp-little-needles-en/scenario/tormiss
- [low] `fears-sharp-little-needles-en/scene/tormiss-official-channels` Официальные каналы — сцена без места; сценарий fears-sharp-little-needles-en/scenario/tormiss
- [low] `fears-sharp-little-needles-en/scene/undertow-dog-returns` Собака возвращается — сцена без места; сценарий fears-sharp-little-needles-en/scenario/undertow
- [low] `fears-sharp-little-needles-en/scene/undertow-finding-hayes` Поиски Хейза — сцена без места; сценарий fears-sharp-little-needles-en/scenario/undertow
- [low] `fears-sharp-little-needles-en/scene/undertow-novel` Роман «Подводное течение» — сцена без места; сценарий fears-sharp-little-needles-en/scenario/undertow
- [low] `fears-sharp-little-needles-en/scene/undertow-pale-man` Бледный человек — сцена без места; сценарий fears-sharp-little-needles-en/scenario/undertow

**Контекст** (13)

- [low] `fears-sharp-little-needles-en/character/special-menu-kayla-cooper` Кейла Купер — Статблока нет: книга даёт только ПЗ 12 и Уклонение 25% (с. 139). Русский текст — по рабочему переводу владельца (fears-sharp-little-needles/document.html, «Особое меню»), сверен с английским оригинало
- [low] `fears-sharp-little-needles-en/creature/waiting-regora` Регора — Русский текст — по рабочему переводу владельца (2_Обработка/fears-sharp-little-needles/document.html), сверен с английским оригиналом; числа — по английской странице; отдельного перевода владельца для
- [low] `fears-sharp-little-needles-en/location/unland-boat-pond` Пруд для радиоуправляемых лодок — Русский текст — по рабочему переводу владельца (2_Обработка/fears-sharp-little-needles/document.html), сверен с английским оригиналом; числа — по английской странице; отдельного перевода владельца для
- [low] `fears-sharp-little-needles-en/location/unland-boating-lake` Озеро для катания на лодках — Русский текст — по рабочему переводу владельца (2_Обработка/fears-sharp-little-needles/document.html), сверен с английским оригиналом; числа — по английской странице; отдельного перевода владельца для
- [low] `fears-sharp-little-needles-en/location/unland-office` Контора — Русский текст — по рабочему переводу владельца (2_Обработка/fears-sharp-little-needles/document.html), сверен с английским оригиналом; числа — по английской странице; отдельного перевода владельца для
- [low] `fears-sharp-little-needles-en/location/unland-ruined-bridge` Разрушенный мост — Русский текст — по рабочему переводу владельца (2_Обработка/fears-sharp-little-needles/document.html), сверен с английским оригиналом; числа — по английской странице; отдельного перевода владельца для
- [low] `fears-sharp-little-needles-en/location/unland-scenic-lake` Живописное озеро — Русский текст — по рабочему переводу владельца (2_Обработка/fears-sharp-little-needles/document.html), сверен с английским оригиналом; числа — по английской странице; отдельного перевода владельца для
- [low] `fears-sharp-little-needles-en/tome/fuel-jaleel-scrolls` Древние свитки Джалила — Книга не даёт ни потери Рассудка, ни прибавки к Мифам, ни времени изучения, ни языка — только что свитки ближневосточные и что по ним выучено заклинание; где они хранятся, не сказано. Русский текст — 
- [low] `fears-sharp-little-needles-en/tome/hit-and-run-family-bible` Семейная Библия Гаретов — Заклинание «Retribution of the Wicked» — запись coc:spell:retribution-of-the-wicked («Возмездие нечестивых»). Вид книги «оккультная» — вывод (Библия с вписанным ритуалом, Р-41). Русский текст — по раб
- [low] `fears-sharp-little-needles-en/tome/hit-and-run-family-spell-book` Семейная книга заклинаний Гаретов (сожжена) — «Gate spell» сопоставлено с «Создание врат» (вывод, Р-41). Русский текст — по рабочему переводу владельца (2_Обработка/fears-sharp-little-needles/document.html), сверен с английским оригиналом; числа 
- [low] `coc:spell:ascension-to-immortality` Вознесение к бессмертию — Новое заклинание сценария «Последнее желание Уолтера» (Fear's Sharp Little Needles). Книга называет его вариантом «Вызова Мордиггиана»; такой записи в справочнике нет, поэтому variant_of — семейство «
- [low] `coc:spell:construct-gear-men` Создание Шестерёнщиков — Только название в списке заклинаний «Адских машин» (Fear's Sharp Little Needles, с. 44); описания нет. Связь с семейством «Заклинания связи» — по скобкам книги «(Contact)»; тип и механика выведены из 
- [low] `coc:spell:join-the-worlds-together` Объединение миров — Только название с пояснением в списке заклинаний книги (Fear's Sharp Little Needles, с. 155); стоимости, времени и описания нет. Тип и механика — вывод из пояснения (Р-41). Название — по рабочему пере

### Horror on the Orient Express, Book VI: Handouts (англ., 7e) (`hotoe-book-6-handouts-en`) — 41

**Тексты** (1)

- [low] с. 2 (физ. 4): 1 стр., 122 слов не цитирует ни одна запись; headings: Follow Chaosium on; Hayward CA 94541-5116; Twitter @Chaosium_Inc; ChaosiumInc

**Картинки** (40)

- [high] с. 167 (физ. 169): 3 карт. (432×509, 417×792, 419×314); без картинки: Блатек Майвал (character)
- [medium] с. -1 (физ. 1): 1 карт. (2549×3299); страницу не цитирует никто
- [medium] с. 0 (физ. 2): 1 карт. (1275×1650); страницу не цитирует никто
- [medium] с. 53 (физ. 55): 1 карт. (938×1153); страницу не цитирует никто
- [medium] с. 173 (физ. 175): 1 карт. (935×730); на странице: Современная раздатка 1: профиль Джона Милтона
- [medium] с. 175 (физ. 177): 2 карт. (936×644, 937×739); на странице: Современная раздатка 2: образец меню
- [medium] с. 179 (физ. 181): 1 карт. (1358×2214); на странице: Современная раздатка 6: журнал Милтона
- [medium] с. 193 (физ. 195): 1 карт. (1275×1650); страницу не цитирует никто
- [medium] с. 194 (физ. 196): 1 карт. (2551×3301); страницу не цитирует никто
- [low] с. 9 (физ. 11): 4 карт. (427×359, 427×620, 432×792, 432×624); на странице: Лондон 1: что вы знаете о профессоре Смите, Лондон 2: «Человек умер трижды за одну ночь»
- [low] с. 11 (физ. 13): 6 карт. (432×495, 432×343, 432×1308, 432×977…); на странице: Лондон 3: «Дом профессора сгорел», Лондон 4: записка на визитке Смита, Лондон 5: записи Беддоуза
- [low] с. 19 (физ. 21): 2 карт. (432×928, 432×580); на странице: Лондон 6: «Человек исчез в облаке дыма»
- [low] с. 21 (физ. 23): 3 карт. (432×950, 432×591, 432×302); на странице: «Газовый свет» № 1: записка профессора Смита, Дневник 1893 года: вводная раздатка, Дневник 1893 года: краткое содержание
- [low] с. 23 (физ. 25): 4 карт. (432×552, 432×480, 432×543, 432×415); на странице: «Газовый свет» № 2: первая телеграмма Демира, «Газовый свет» № 3: последняя телеграмма Демира, «Газовый свет» № 4: выдержки из «Апокрифов фески»
- [low] с. 25 (физ. 27): 2 карт. (432×552, 432×407); на странице: «Газовый свет» № 5: убийство в Ротерхите, «Газовый свет» № 6: дневник Мэтью Пука, «Газовый свет» № 7: письмо по-английски
- [low] с. 27 (физ. 29): 2 карт. (432×928, 432×580); на странице: «Газовый свет» № 8: выдержки из «Шепчущей фески»
- [low] с. 39 (физ. 41): 6 карт. (313×618, 316×455, 330×455, 251×618…); на странице: Раздатка Страны грёз 1: билет на Экспресс Страны грёз, Раздатка Страны грёз 2: «Сердце влюблённых»
- [low] с. 41 (физ. 43): 5 карт. (455×628, 450×720, 451×556, 432×412…); на странице: Раздатка Страны грёз 3: «В память об Аире», Меню второго банкета, Меню приветственного банкета
- [low] с. 43 (физ. 45): 5 карт. (455×628, 450×720, 432×616, 432×455…); на странице: Раздатка Страны грёз 4: «Смерть торговца оружием», Меню Королевского пира
- [low] с. 45 (физ. 47): 2 карт. (432×618, 432×456); на странице: Лозанна 1: дневник Эдгара Веллингтона, Лозанна 2: пересказ свитка
- [low] с. 47 (физ. 49): 2 карт. (432×635, 432×643); на странице: Лозанна 3: отрывок из свитка
- [low] с. 49 (физ. 51): 2 карт. (432×554, 432×415); на странице: Милан 1: «Пропала оперная звезда!», Милан 2: «Убит рабочий автозавода», Милан 3: «Долгожданное возвращение»
- [low] с. 51 (физ. 53): 3 карт. (432×670, 432×600, 432×435); на странице: Милан 4: «Исчезновение Каволларо: ещё одна трагедия?», Милан 5: «Убит миланец»
- [low] с. 91 (физ. 93): 1 карт. (432×313); на странице: Венеция 1: краткий официальный рапорт капитана Дюбуа
- [low] с. 93 (физ. 95): 1 карт. (432×308); на странице: Венеция 2: дневник капитана Дюбуа, Венеция 3: признание вора (записка из собора Святого Марка)
- [low] с. 95 (физ. 97): 1 карт. (432×305); на странице: Венеция 4: конторские книги Марко Гременчи
- [low] с. 97 (физ. 99): 2 карт. (432×302, 432×312); на странице: «Дьявольское подобие»: вводная раздатка, «Дьявольское подобие»: итоговая раздатка
- [low] с. 99 (физ. 101): 2 карт. (384×631, 316×649); на странице: Триест 1: Иоганн Иоахим Винкельман
- [low] с. 101 (физ. 103): 4 карт. (384×792, 389×792, 384×609, 389×624); на странице: Триест 2: выводы военного трибунала (1797)
- [low] с. 103 (физ. 105): 4 карт. (384×792, 389×792, 384×609, 389×624); на странице: Триест 3: дневник Винкельмана
- [low] с. 105 (физ. 107): 2 карт. (384×412, 389×404); на странице: Триест 4: обрывки дневника Гроссингера, Триест 5: письмо Салле
- [low] с. 117 (физ. 119): 1 карт. (432×475); на странице: Винковци 2: письмо доктора Драгомира Морича, Винковци 3: записка из отеля «Лернер», Винковци 4: «Чудовиште бродит по Винковци!»
- [low] с. 121 (физ. 123): 1 карт. (432×520); на странице: Константинополь 330, раздатка 1: «Записи Тиллия Корва» (вводная)
- [low] с. 123 (физ. 125): 4 карт. (357×631, 380×649, 388×631, 388×649); на странице: Константинополь 330, раздатка 2: «Записи Тиллия Корва» (краткое изложение)
- [low] с. 125 (физ. 127): 2 карт. (432×514, 432×347); на странице: Белград 1: выписка из походных архивов Никифора I
- [low] с. 130 (физ. 132): 1 карт. (347×749); страницу не цитирует никто
- [low] с. 169 (физ. 171): 2 карт. (432×579, 431×316); на странице: Возвращение 1: убит лавочник из Излингтона, Возвращение 2: убит бродяга в Излингтоне
- [low] с. 171 (физ. 173): 2 карт. (432×579, 431×316); на странице: Возвращение 3: пропал школьный учитель
- [low] с. 177 (физ. 179): 5 карт. (453×1104, 454×432, 458×432, 457×359…); на странице: Современная раздатка 3: расписание Восточного экспресса, Современная раздатка 4: «Милая Шантель», Современная раздатка 5: «Дражайшая Шантель»
- [low] с. 191 (физ. 193): 2 карт. (357×351, 286×421); страницу не цитирует никто

### New Tales of the Miskatonic Valley (2nd edition) (`new-tales-miskatonic-valley-2e-en`) — 41

**Тексты** (1)

- [low] с. 238 — с. 240: 3 стр., 1397 слов не цитирует ни одна запись; headings: KICKSTARTER BACKERS; Laitinen, and Toaster McToastin

**Картинки** (40)

- [medium] с. 178: 1 карт. (2280×3008); на странице: Раздатка H01: документы «Материнская любовь» № 1 (досье Бюро на банду «Лягушка»)
- [medium] с. 179: 1 карт. (2041×2016); на странице: Раздатка H02: детский рисунок Тобиаса
- [medium] с. 180: 1 карт. (2550×1458); на странице: Раздатка H03: карта «Пиратское убежище»
- [medium] с. 181: 1 карт. (1860×2569); на странице: Раздатка H04: розыскной плакат Тобиаса Сиска
- [medium] с. 201: 1 карт. (2545×3300); на странице: Анджела Мэй Бэйстебл
- [medium] с. 202: 1 карт. (2550×3300); на странице: Анджела Мэй Бэйстебл
- [medium] с. 203: 1 карт. (2550×3300); на странице: Анджела Мэй Бэйстебл
- [medium] с. 204: 1 карт. (2550×3300); на странице: Анджела Мэй Бэйстебл
- [medium] с. 205: 1 карт. (2550×3300); на странице: Анджела Мэй Бэйстебл
- [medium] с. 206: 1 карт. (2550×3300); на странице: Анджела Мэй Бэйстебл
- [medium] с. 207: 1 карт. (2550×3300); на странице: Карл Этеридж
- [medium] с. 208: 1 карт. (2550×3300); на странице: Карл Этеридж
- [medium] с. 209: 1 карт. (2550×3300); на странице: Карл Этеридж
- [medium] с. 210: 1 карт. (2550×3300); на странице: Карл Этеридж
- [medium] с. 211: 1 карт. (2550×3300); на странице: Карл Этеридж
- [medium] с. 212: 1 карт. (2550×3300); на странице: Карл Этеридж
- [medium] с. 213: 1 карт. (2550×3300); на странице: Конрад Т. Франклин
- [medium] с. 214: 1 карт. (2550×3300); на странице: Конрад Т. Франклин
- [medium] с. 215: 1 карт. (2550×3300); на странице: Конрад Т. Франклин
- [medium] с. 216: 1 карт. (2550×3300); на странице: Конрад Т. Франклин
- [medium] с. 217: 1 карт. (2550×3300); на странице: Конрад Т. Франклин
- [medium] с. 218: 1 карт. (2550×3300); на странице: Конрад Т. Франклин
- [medium] с. 219: 1 карт. (2550×3300); на странице: Отец Майкл Калхун
- [medium] с. 220: 1 карт. (2550×3300); на странице: Отец Майкл Калхун
- [medium] с. 221: 1 карт. (2550×3300); на странице: Отец Майкл Калхун
- [medium] с. 222: 1 карт. (2550×3300); на странице: Отец Майкл Калхун
- [medium] с. 223: 1 карт. (2550×3300); на странице: Отец Майкл Калхун
- [medium] с. 224: 1 карт. (2550×3300); на странице: Отец Майкл Калхун
- [medium] с. 225: 1 карт. (2531×3300); на странице: Джонни Логан
- [medium] с. 226: 1 карт. (2550×3300); на странице: Джонни Логан
- [medium] с. 227: 1 карт. (2550×3300); на странице: Джонни Логан
- [medium] с. 228: 1 карт. (2550×3300); на странице: Джонни Логан
- [medium] с. 229: 1 карт. (2550×3300); на странице: Джонни Логан
- [medium] с. 230: 1 карт. (2550×3300); на странице: Джонни Логан
- [medium] с. 231: 1 карт. (2550×3300); на странице: Рода Голдстейн
- [medium] с. 232: 1 карт. (2550×3300); на странице: Рода Голдстейн
- [medium] с. 233: 1 карт. (2550×3300); на странице: Рода Голдстейн
- [medium] с. 234: 1 карт. (2550×3300); на странице: Рода Голдстейн
- [medium] с. 235: 1 карт. (2550×3300); на странице: Рода Голдстейн
- [medium] с. 236: 1 карт. (2550×3300); на странице: Рода Голдстейн

### Malleus Monstrorum, т. II (`malleus-monstrorum-2-en`) — 39

**Тексты** (23)

- [medium] с. 26: 1 стр., 645 слов не цитирует ни одна запись; headings: DEITIES OF THE MYTHOS; APHOOM ZHAH; Cult; near: Абхот; Афум-Жа; Таблица попаданий (Афум-Жа)
- [medium] с. 34: 1 стр., 671 слов не цитирует ни одна запись; headings: DEITIES OF THE MYTHOS; Cult; Possible Blessings; Encounters; near: Азатот; Атлач-Нача
- [medium] с. 40: 1 стр., 684 слов не цитирует ни одна запись; headings: DEITIES OF THE MYTHOS; BAOHT Z’UQQA-MOGG; Baoht Z’uqqa-Mogg enjoys consuming dead flesh, which; near: Азатот: Ксада-Хгла; Баот З'укка-Могг; Баст
- [medium] с. 56 — с. 57: 2 стр., 1283 слов не цитирует ни одна запись; headings: DEITIES OF THE MYTHOS; Finally, anyone (cultist or otherwise) receiving Cthulhu’s; Possible Blessings; Encounters; near: Великий Ктулху; Ктулху: Б'Мот
- [medium] с. 61: 1 стр., 621 слов не цитирует ни одна запись; headings: CHAPTER 2; Chorazin, Cthulhu’s voice; Magic; Powers; near: Ктулху: Левиафан; Ктулху: Хоразин
- [medium] с. 63: 1 стр., 605 слов не цитирует ни одна запись; headings: CHAPTER 2; CTHYLLA; near: Ктилла; Ктулху: Левиафан
- [medium] с. 71: 1 стр., 680 слов не цитирует ни одна запись; headings: CHAPTER 2; Aura; Cult; Possible Blessings; near: Дагон и Гидра; Сайтулос
- [medium] с. 79 — с. 80: 2 стр., 1220 слов не цитирует ни одна запись; headings: CHAPTER 2; Possible Blessings; Eihort; DEITIES OF THE MYTHOS; near: Айхорт; Даолот: Священный свет
- [medium] с. 103: 1 стр., 657 слов не цитирует ни одна запись; headings: CHAPTER 2; Encounters; Aura; Magic; near: Хастур
- [medium] с. 120: 1 стр., 671 слов не цитирует ни одна запись; headings: DEITIES OF THE MYTHOS; Undoubtedly, the varied arguments concerning Ithaqua’s; Cult; Certainly, local inhabitants (including First Nation peoples); near: Итакуа; Итакуа: Ходящий со смертью
- [medium] с. 188: 1 стр., 640 слов не цитирует ни одна запись; headings: DEITIES OF THE MYTHOS; Possible Blessings; Encounters; Aura; near: Себек; Шуб-Ниггурат
- [low] с. 1 — с. 8: 6 стр., 2312 слов не цитирует ни одна запись; headings: CTHU LHU MYTHOS BESTIARY; VOLUME II; V olume Ii; Printed in Lithuania
- [low] с. 38: 1 стр., 323 слов не цитирует ни одна запись; headings: DEITIES OF THE MYTHOS; Xada-Hgla; near: Азатот; Азатот: Ксада-Хгла
- [low] с. 59: 1 стр., 214 слов не цитирует ни одна запись; headings: CHAPTER 2; Chorazin and Leviathan; near: Ктулху: Б'Мот; Ктулху: Хоразин
- [low] с. 68: 1 стр., 524 слов не цитирует ни одна запись; headings: DEITIES OF THE MYTHOS; CYMAEGHI; Cymaeghi; near: Саега; Саймеги
- [low] с. 85: 1 стр., 515 слов не цитирует ни одна запись; headings: CHAPTER 2; Encounters; Ghatanothoa; near: Гатанотоа; Фтаггуа
- [low] с. 87: 1 стр., 502 слов не цитирует ни одна запись; headings: CHAPTER 2; GHIZGUTH; Presumably, this entity remains somehow “chained” or; According to Hyperborean scholars, Ghizguth (sometimes; near: Гатанотоа; Гизгут
- [low] с. 148: 1 стр., 311 слов не цитирует ни одна запись; headings: DEITIES OF THE MYTHOS; The Brotherhood also venerate another of Nyarlathotep’s; GREEN MAN, THE; BLOATED WOMAN, THE; near: Аку-Син Кагэ; Ньярлатхотеп: человеческие облики; Отец личинок
- [low] с. 168: 1 стр., 362 слов не цитирует ни одна запись; headings: DEITIES OF THE MYTHOS; Encounters; Aura; Nyogtha, the thing that should not be; near: Оссадагова; Песнопение Вак-Вирадж
- [low] с. 177: 1 стр., 584 слов не цитирует ни одна запись; headings: CHAPTER 2; Certain lore surrounding Quachil Uttaus associates the; Cult; Quachil Uttaus; near: Квачил Уттаус; Фарол
- [low] с. 194: 1 стр., 555 слов не цитирует ни одна запись; headings: DEITIES OF THE MYTHOS; Shub-Niggurath has been unsuccessfully summoned, or in; The Lady of the Woods; Cult; near: Магна Матер; Чёрная Коза; Чёрная Коза Чащоб
- [low] с. 256: 1 стр., 121 слов не цитирует ни одна запись; headings: M i n i o n; MINION ONE; Name; Description
- [low] с. 263 — с. 266: 3 стр., 698 слов не цитирует ни одна запись; headings: CONTRIBUTOR BIOGRAPHIES; MIKE MASON; Around the millennium, Mike published The Whisperer,; Robert Bloch, Ramsey Campbell, Thomas Ligotti, TED

**Контекст** (16)

- [low] `coc:creature:aihais` Айхаи — в книге только упоминание, без характеристик.
- [low] `coc:creature:aku-shin-kage` Аку-Син Кагэ — в книге только упоминание: профиля, описания и характеристик нет.
- [low] `coc:creature:black-bull` Чёрный бык / Чёрный лев — в книге только упоминание: профиля, описания и характеристик нет.
- [low] `coc:creature:changelings` Подменыши (дети Пана от людей) — В книге только упоминание, без характеристик.
- [low] `coc:creature:chosen-one-of-chaugnar-faugn` Избранник Шагнера Фана — Блока характеристик в книге нет: в способности «Chosen of Chaugnar Faugn» даны только прибавки к человеческим характеристикам, число заклинаний и потеря Рассудка 0/1d6.
- [low] `coc:creature:crawling-mist` Ползучий туман — В книге только упоминание, без характеристик.
- [low] `coc:creature:crystallized-human` Окаменевший (кристаллизованный) человек — в книге только упоминание, без характеристик. Броня 8 (сила Transform Flesh) и 10 (дар Crystal Form) в книге различаются.
- [low] `coc:creature:cthulhu-leviathan` Ктулху: Левиафан — Собственных характеристик в книге нет: напечатанный блок скопирован из профиля Ктугхи (см. опечатки книги).
- [low] `coc:creature:dark-demon` Тёмный демон — В книге только упоминание, без характеристик.
- [low] `coc:creature:puppet-of-bugg-shash` Марионетка Бугг-Шаша — Блока характеристик в книге нет: даны только изменения к характеристикам человека (см. «Создание марионетки»).
- [low] `coc:creature:shugoran` Сюгоран — в книге только упоминание: профиля, описания и характеристик нет.
- [low] `coc:creature:vaeyen` Ваэйены — в книге только упоминание, без характеристик.
- [low] `coc:creature:worm-folk` Люди-черви Г'харна — В книге только упоминание, без характеристик.
- [low] `coc:creature:yidhra-monstrous-form` Йидра: чудовищная форма — атаки, броню и потерю рассудка в этом облике определяет Хранитель (Malleus т. II, с. 228–229)
- [low] `coc:creature:ythogtha` Итогта — Строка «Spells:» в книге пуста — заклинания не перечислены.
- [low] `coc:creature:zarrians` Заррияне — В книге только упоминание, без характеристик.

### Книга хранителя (`keeper-rulebook-ru`) — 29

**Тексты** (8)

- [high] с. 5 — с. 9: 5 стр., 1216 слов не цитирует ни одна запись; headings: Имя сыщика; Крас 1юречие (навык); Обычный уровень сложности; ЗОВ КТУЛХУ; near: «Мелкие безделицы»
- [high] с. 20 (физ. 19) — с. 24: 6 стр., 3150 слов не цитирует ни одна запись; headings: ЗОВ КТУЛХУ; Говард Филлипс; Лавкрафт; Его жизнь и создание; near: Выносливость; Интеллект; Комплекция
- [high] с. 405 (физ. 381) — с. 408 (физ. 384): 4 стр., 1607 слов не цитирует ни одна запись; headings: Бонусные; Кратко; Проверки навыков; Из характеристики врага по очереди вычитают харак­; near: Автомат «M16A2»; Автомат «M4»; Автомат «АК-47 / АКМ»
- [high] с. 410 (физ. 386) — с. 413 (физ. 389): 4 стр., 1146 слов не цитирует ни одна запись; headings: Определите порядок атак; Внезапная атака; Разыграйте в порядкеЛВК; В бою; near: Автомобиль; Другие виды урона; Задержка дыхания и утопление
- [high] с. 415 (физ. 391) — с. 417 (физ. 393): 3 стр., 1125 слов не цитирует ни одна запись; headings: Кратко; И грокам нужно отслеживать, сколько пунктов рассудка; Провал проверки Рассудка -; Потеря 5 или более пунктов рассудка -; near: Автомобиль
- [low] с. 2: 1 стр., 151 слов не цитирует ни одна запись; near: Коттедж Лейтера
- [low] с. 54 (физ. 51): 1 стр., 186 слов не цитирует ни одна запись; headings: ЗОВ КТУЛХУ; Инженерия (01%) -; Иностранный язык (01%) ~; Искусство/ремесло (05%) ~; near: Антропология; Артиллерия; Археология
- [low] с. 321 (физ. 300): 1 стр., 441 слов не цитирует ни одна запись; headings: Ктугха напоминает постоя нно изменяю ­; Н иогта; Омерзительная вонь начала; Обитает он на звезде Фомальгаут; near: Король в жёлтом; Ктугха; Ниогта

**Контекст** (21)

- [low] `coc:tome:book-of-iod-ancient-tongue` Книга Иода (древнее наречие) — tome без описания
- [low] `coc:tome:book-of-iod-english` Книга Иода (английский) — tome без описания
- [low] `coc:tome:book-of-skelos` Книга Скелоса — tome без описания
- [low] `coc:tome:cabala-of-saboth` Каббала Саваофа — tome без описания
- [low] `coc:tome:chronike-von-nath` Chronike von Nath — tome без описания
- [low] `coc:tome:ilarnek-papyri` Иларнекские папирусы — tome без описания
- [low] `coc:tome:in-pressured-places` Под высоким давлением — tome без описания
- [low] `coc:tome:johansen-narrative` Рассказ Йохансена — tome без описания
- [low] `coc:tome:legends-of-liqualia` Легенды Ликвалии — tome без описания
- [low] `coc:tome:liber-damnatus-damnationum` Liber Damnatus Damnationum — tome без описания
- [low] `coc:tome:life-of-eibon` Жизнь Эйбона — tome без описания
- [low] `coc:tome:occult-foundation` Основы оккультизма — tome без описания
- [low] `coc:tome:of-evil-sorceries-done-in-new-england` О злодеяниях чародеев в Новой Англии — tome без описания
- [low] `coc:tome:parchments-of-pnom` Пергаменты Пнома — tome без описания
- [low] `coc:tome:prehistoric-pacific-in-the-light-of-the-ponape-scripture` Доисторическая Океания в свете Понапского писания — tome без описания
- [low] `coc:tome:revelations-of-hali` Откровения Хали — tome без описания
- [low] `coc:tome:saducismus-triumphatus` Saducismus Triumphatus — tome без описания
- [low] `coc:tome:tunneler-below` Роющие в глубине — tome без описания
- [low] `coc:tome:uralteschrecken` Uralteschrecken — tome без описания
- [low] `coc:tome:we-pass-from-view` Мы уходим из виду — tome без описания
- [low] `coc:tome:yuggya-chants` Песнопения Юггья — tome без описания

### Keeper's Companion (англ., 7e) (`keepers-companion-en`) — 21

**Тексты** (2)

- [low] с. 2 (физ. 3) — с. 3 (физ. 4): 2 стр., 708 слов не цитирует ни одна запись; headings: CREDITS; Authors; Gauntlett, and Al Smith; Executive Producer
- [low] с. 215 (физ. 216) — с. 224 (физ. 225): 9 стр., 1754 слов не цитирует ни одна запись; headings: APPENDIX E; INDEX; Chases, Switching Movement Modes��������������������83; Recovery, Major Wound (Speedier)������������������������74; near: Листы сыщика «Компаньона хранителя»

**Картинки** (8)

- [high] с. 155 (физ. 156): 1 карт. (806×739); без картинки: Револьвер Харриса (item), Шкатулка-головоломка (item)
- [medium] с. 5 (физ. 6): 1 карт. (1193×1553); на странице: Введение в «Компаньон хранителя»
- [medium] с. 85 (физ. 86): 1 карт. (1188×1549); на странице: Пункты рассудка, Новый взгляд на Рассудок
- [medium] с. 123 (физ. 124): 1 карт. (1171×805); на странице: Сдвиг фазы, Призыв тумана, Телепатия
- [low] с. 40 (физ. 41): 1 карт. (616×706); на странице: Вовлечение организации, Лист организации
- [low] с. 74 (физ. 75): 1 карт. (737×415); на странице: Ускоренное выздоровление от серьёзной раны, Раны и лечение: новый взгляд
- [low] с. 96 (физ. 97): 1 карт. (1132×284); на странице: Повышение пунктов рассудка, Шок за кадром, Отыгрыш потери рассудка
- [low] с. 159 (физ. 160): 1 карт. (667×723); на странице: Дейзи Гарсия, Эрма Барнс, Хозяин

**Связи** (3)

- [low] `keepers-companion-en/scene/puzzler-lost-in-art` Потерянные в картине — сцена без места; сценарий keepers-companion-en/scenario/what-a-puzzler
- [low] `keepers-companion-en/scene/puzzler-putting-the-pieces-together` Собирая кусочки — сцена без места; сценарий keepers-companion-en/scenario/what-a-puzzler
- [low] `keepers-companion-en/scene/puzzler-the-pale-man` Бледный человек — сцена без места; сценарий keepers-companion-en/scenario/what-a-puzzler

**Контекст** (8)

- [low] `keepers-companion-en/character/pregen-clarence-hayes` Кларенс Хейз — Имя придумано (Р-150), в книге — портрет без подписи (приложение D, с. 210, портрет 7 из 8, справа, третий сверху). Пол и внешность описаны по портрету (вывод из иллюстрации, Р-41). Профессии, возраст
- [low] `keepers-companion-en/character/pregen-dorothy-lane` Дороти Лейн — Имя придумано (Р-150), в книге — портрет без подписи (приложение D, с. 210, портрет 3 из 8, в середине среднего ряда). Пол и внешность описаны по портрету (вывод из иллюстрации, Р-41). Профессии, возр
- [low] `keepers-companion-en/character/pregen-edward-keane` Эдвард Кин — Имя придумано (Р-150), в книге — портрет без подписи (приложение D, с. 210, портрет 8 из 8, справа внизу). Пол и внешность описаны по портрету (вывод из иллюстрации, Р-41). Профессии, возраста, характ
- [low] `keepers-companion-en/character/pregen-jack-halloran` Джек Хэллоран — Имя придумано (Р-150), в книге — портрет без подписи (приложение D, с. 210, портрет 4 из 8, слева в среднем ряду). Пол и внешность описаны по портрету (вывод из иллюстрации, Р-41). Профессии, возраста
- [low] `keepers-companion-en/character/pregen-lillian-brooks` Лиллиан Брукс — Имя придумано (Р-150), в книге — портрет без подписи (приложение D, с. 210, портрет 6 из 8, внизу в середине). Пол и внешность описаны по портрету (вывод из иллюстрации, Р-41). Профессии, возраста, ха
- [low] `keepers-companion-en/character/pregen-margaret-quinlan` Маргарет Куинлан — Имя придумано (Р-150), в книге — портрет без подписи (приложение D, с. 210, портрет 2 из 8, справа, второй сверху). Пол и внешность описаны по портрету (вывод из иллюстрации, Р-41). Профессии, возраст
- [low] `keepers-companion-en/character/pregen-samuel-crane` Сэмюэл Крейн — Имя придумано (Р-150), в книге — портрет без подписи (приложение D, с. 210, портрет 5 из 8, слева внизу). Пол и внешность описаны по портрету (вывод из иллюстрации, Р-41). Профессии, возраста, характе
- [low] `keepers-companion-en/character/pregen-walter-ashby` Уолтер Эшби — Имя придумано (Р-150), в книге — портрет без подписи (приложение D, с. 210, портрет 1 из 8, справа вверху). Пол и внешность описаны по портрету (вывод из иллюстрации, Р-41). Профессии, возраста, харак

### Pulp Cthulhu (`pulp-cthulhu-en`) — 20

**Тексты** (4)

- [high] с. 9 (физ. 10) — с. 13 (физ. 14): 5 стр., 2825 слов не цитирует ни одна запись; headings: THE; CHAPTER; PULPS; ENTERTAINMENT FOR; near: Правила пульпа в обычном «Зове Ктулху»; Пульп-о-метр: сколько пульпа?
- [low] с. 0 (физ. 1) — с. 5 (физ. 6): 4 стр., 1023 слов не цитирует ни одна запись; headings: PULP CTHULHU; H U L H; LP C; PU LP CT
- [low] с. 263 (физ. 264) — с. 269 (физ. 270): 6 стр., 898 слов не цитирует ни одна запись; headings: REFERENCES; Popular Culture; INDEX; CHAPTER; near: Револьвер .44; Списки оружия (1930-е)
- [low] с. 273 (физ. 274): 1 стр., 300 слов не цитирует ни одна запись; headings: PULP CTHULHU; H U L H; LP C; PU LP CT

**Картинки** (14)

- [high] с. 182 (физ. 183): 1 карт. (591×1020); без картинки: Раздаточный материал 9: из комментированного издания Liber Ivonis (handout)
- [high] с. 186 (физ. 187): 1 карт. (630×1591); без картинки: Лоуренс Уитлок (character), Мэрион Олден (character), «Тощий» Мэттикс и Эдвин «Дёрганый» Лонерган (character), Минни Уитлок (character), Теодор Каллер (character)
- [high] с. 187 (физ. 188): 3 карт. (956×1452, 1256×2142, 628×1071); без картинки: Мэрион Олден (character), Верн Бейли (character), Гильза .38 под столом Бейли (item)
- [high] с. 190 (физ. 191): 3 карт. (960×868, 1262×1275, 631×638); без картинки: Эллиот Гаскелл (character), Джимми «Ублюдок» Банделло (character), Лестер Конклин (character), Ричардс (character), Сильвия Фейн (character)
- [high] с. 192 (физ. 193): 4 карт. (1492×1304, 746×652, 1492×937, 746×469); без картинки: Эллиот Гаскелл (character), Эфраим Фрош (character), Хаймс (character), Гостевая книга Ложи (item)
- [high] с. 193 (физ. 194): 4 карт. (1489×1304, 745×652, 1489×937, 745×469); без картинки: Арманд Де Сото (character), Харрис Долл (character), Хаймс (character), Хьюго Уиттеринг (character), Ричардс (character)
- [medium] с. 140 (физ. 141): 2 карт. (1352×1296, 950×928); на странице: «Урсус Фаундриз» (organization), Встреча с Финчем (scene)
- [medium] с. 144 (физ. 145): 2 карт. (1352×685, 950×473); на странице: До демонстрации: гости аукциона (scene)
- [medium] с. 179 (физ. 180): 1 карт. (964×1347); на странице: Раздаточный материал 5: значения финикийских знаков
- [medium] с. 180 (физ. 181): 1 карт. (742×1113); на странице: Изыскания о ящике (scene)
- [medium] с. 249 (физ. 250): 2 карт. (1594×937, 797×469); на странице: Раздаточный материал 13: старые дневники Гаскелла (1923)
- [medium] с. 250 (физ. 251): 1 карт. (2550×1688); на странице: План Ложи Искателей (map)
- [medium] с. 253 (физ. 254): 2 карт. (973×687, 1275×1997); на странице: «Медленная лодка» 1: предсмертная записка Чеда
- [low] с. 8 (физ. 9): 1 карт. (650×523); на странице: Пульп-о-метр: сколько пульпа?, Правила пульпа в обычном «Зове Ктулху»

**Связи** (1)

- [low] `pulp-cthulhu-en/scene/disintegrator-izyskaniya` Изыскания перед аукционом — сцена без места; сценарий pulp-cthulhu-en/scenario/the-disintegrator

**Контекст** (1)

- [low] `pulp-cthulhu-en/organization/eight-fortunes-mutual-aid-society` Общество взаимопомощи «Восемь удач» — Упоминается только в этом сценарии; подробностей (устройство, члены, база) книга не даёт; Шанхай — текстом, записи города нет. Эпоха сценария — 1931 год.

### Arkham (Chaosium, 2023) (`arkham-en`) — 19

**Тексты** (4)

- [low] с. 2 (физ. 3) — с. 4 (физ. 5): 2 стр., 1033 слов не цитирует ни одна запись; headings: CREDITS; Authors; Mike Mason, Keith Herber, Bret Kramer; Authors (1990 & 2003 editions)
- [low] с. 251 (физ. 252): 1 стр., 456 слов не цитирует ни одна запись; headings: Game Aids; Celebrated; Weather Generator; Distinguished; near: Лавкрафтовская хронология; Расстояния в окрестностях Мискатоника; Уилбур Уэйтли
- [low] с. 258 (физ. 259) — с. 265 (физ. 266): 8 стр., 2826 слов не цитирует ни одна запись; headings: Biographies; Mike Mason; INDEX; Arkham Advertiser����40, 70, 77, 87, 90, 175; near: Библиография и ресурсы (Аркхэм)
- [low] с. 273 (физ. 274): 1 стр., 221 слов не цитирует ни одна запись; headings: CHA23182-H; For more information about Chaosium; Printed in Poland

**Контекст** (15)

- [low] `arkham-en/character/campus-billings` Биллингс — Имя и возраст в книге не названы; в списке работников отделения его нет. Путеводитель Hort (с. 73): у Hort — доктор Моррис Биллингс, 28 лет, ведущий астроном университета: каждый семестр по два курса 
- [low] `arkham-en/handout/advertiser-1922-page-1` «Аркхэм Адвертайзер», 13 сентября 1922 года, с. 1 — Текстового слоя у вкладки нет — текст набран по изображению страницы (200 dpi). Аркхэмские статьи, объявления и реклама — целиком; реальные новости 1922 года (телеграфные сообщения) — только заголовка
- [low] `arkham-en/handout/advertiser-1922-page-2` «Аркхэм Адвертайзер», 13 сентября 1922 года, с. 2 — Текстового слоя у вкладки нет — текст набран по изображению страницы (200 dpi). Аркхэмские статьи, объявления и реклама — целиком; реальные новости 1922 года (телеграфные сообщения) — только заголовка
- [low] `arkham-en/handout/advertiser-1922-page-3` «Аркхэм Адвертайзер», 13 сентября 1922 года, с. 3 — Текстового слоя у вкладки нет — текст набран по изображению страницы (200 dpi). Аркхэмские статьи, объявления и реклама — целиком; реальные новости 1922 года (телеграфные сообщения) — только заголовка
- [low] `arkham-en/handout/advertiser-1922-page-4` «Аркхэм Адвертайзер», 13 сентября 1922 года, с. 4 — Текстового слоя у вкладки нет — текст набран по изображению страницы (200 dpi). Аркхэмские статьи, объявления и реклама — целиком; реальные новости 1922 года (телеграфные сообщения) — только заголовка
- [low] `arkham-en/tome/southside-alchemical-writings-of-edward-kelly` Алхимические сочинения Эдварда Келли — Оккультная книга из списка библиотеки общества «Око Амары» (910); книга даёт только название, автора, язык, год и прибавку к Оккультизму — потери Рассудка и времени изучения нет (incomplete). Русский 
- [low] `arkham-en/tome/southside-alchemists-through-the-ages` Алхимики сквозь века — Оккультная книга из списка библиотеки общества «Око Амары» (910); книга даёт только название, автора, язык, год и прибавку к Оккультизму — потери Рассудка и времени изучения нет (incomplete). Русский 
- [low] `arkham-en/tome/southside-genuine-thaumaturgy` Подлинная тауматургия — Оккультная книга из списка библиотеки общества «Око Амары» (910); книга даёт только название, автора, язык, год и прибавку к Оккультизму — потери Рассудка и времени изучения нет (incomplete). Русский 
- [low] `arkham-en/tome/southside-history-of-magic` История магии — Оккультная книга из списка библиотеки общества «Око Амары» (910); книга даёт только название, автора, язык, год и прибавку к Оккультизму — потери Рассудка и времени изучения нет (incomplete). Русский 
- [low] `arkham-en/tome/southside-sacred-magic-of-abra-melin` Книга священной магии Абрамелина-мага — Оккультная книга из списка библиотеки общества «Око Амары» (910); книга даёт только название, автора, язык, год и прибавку к Оккультизму — потери Рассудка и времени изучения нет (incomplete). Русский 
- [low] `arkham-en/tome/southside-secret-doctrine` Тайная доктрина — Оккультная книга из списка библиотеки общества «Око Амары» (910); книга даёт только название, автора, язык, год и прибавку к Оккультизму — потери Рассудка и времени изучения нет (incomplete). Русский 
- [low] `arkham-en/tome/southside-the-magus` Маг — Оккультная книга из списка библиотеки общества «Око Амары» (910); книга даёт только название, автора, язык, год и прибавку к Оккультизму — потери Рассудка и времени изучения нет (incomplete). Русский 
- [low] `coc:location:arkham-os120-elm-mountain` Элм-Маунтин — Место путеводителя «Аркхэм» (Chaosium, 2023), глава «Окрестности: за городской чертой» (OS100–OS199); русский текст — наш перевод (Р-234). Номер 120 есть только на карте окрестностей и в её ключе; ста
- [low] `coc:location:arkham-os121-bowen-wood` Лес Боуэна — Место путеводителя «Аркхэм» (Chaosium, 2023), глава «Окрестности: за городской чертой» (OS100–OS199); русский текст — наш перевод (Р-234). Номер 121 есть только на карте окрестностей и в её ключе; ста
- [low] `coc:tome:lesser-key-of-solomon` Малый ключ Соломона — Оккультная книга из списка библиотеки общества «Око Амары» (910); книга даёт только название, автора, язык, год и прибавку к Оккультизму — потери Рассудка и времени изучения нет (incomplete). Русский 

### Грибы с Юггота (`griby-s-yuggota-ru`) — 19

**Связи** (1)

- [low] `griby-s-yuggota-ru/scene/moon-vision-and-research` Видение о землетрясениях в Перу — сцена без места; сценарий griby-s-yuggota-ru/scenario/mountains-of-the-moon

**Контекст** (18)

- [low] `griby-s-yuggota-ru/character/beast-black-robed-arabs` Арабы в чёрных балахонах — Статблока в книге нет. Имена придуманы (Р-151), в книге — «шестеро арабов в чёрных балахонах».
- [low] `griby-s-yuggota-ru/character/goyo` Гойо — В книге у статблока только характеристики, Рассудок, ПЗ и навыки (иногда заклинания): ПМ, БкУ, Комплекции, Скорости и атак нет. «Составление карт» и «Бесшумное передвижение» — навыки старой редакции, 
- [low] `griby-s-yuggota-ru/character/jonathan-harris` Джонатан Харрис — В книге у статблока только характеристики, Рассудок, ПЗ и навыки (иногда заклинания): ПМ, БкУ, Комплекции, Скорости и атак нет. Имя в английском оригинале — Johnathan Harris.
- [low] `griby-s-yuggota-ru/character/lawrence-richards` Лоуренс Ричардс — В книге у статблока только характеристики, Рассудок, ПЗ и навыки (иногда заклинания): ПМ, БкУ, Комплекции, Скорости и атак нет. «Лечение от ядов» и «Поставить диагноз» — навыки старой редакции, ссылок
- [low] `griby-s-yuggota-ru/character/melvin-peale` Мелвин Пил — В книге у статблока только характеристики, Рассудок, ПЗ и навыки (иногда заклинания): ПМ, БкУ, Комплекции, Скорости и атак нет.
- [low] `griby-s-yuggota-ru/character/moon-mine-guards` Охранники шахты НМ — Групповой профиль (Р-74), имена придуманы (Р-151). Навык «Маскировка» — в оригинале Camouflage (не «Маскировка» Disguise 7-й редакции), ссылка не поставлена; «Бесшумное передвижение» — навык старой ре
- [low] `griby-s-yuggota-ru/character/moon-rebels` Повстанцы Гойо — Групповой профиль (Р-74), имена придуманы (Р-151). В книге у статблока только характеристики, Рассудок, ПЗ и навыки (иногда заклинания): ПМ, БкУ, Комплекции, Скорости и атак нет.
- [low] `griby-s-yuggota-ru/character/ngansa` Нганса — В книге у статблока только характеристики, Рассудок, ПЗ и навыки (иногда заклинания): ПМ, БкУ, Комплекции, Скорости и атак нет. Броня — словесное описание пасты, числового значения нет. «Бесшумное пер
- [low] `griby-s-yuggota-ru/character/ron-paku` Рон-Паку — Статблока в книге нет.
- [low] `griby-s-yuggota-ru/character/sancho` Санчо — В книге у статблока только характеристики, Рассудок, ПЗ и навыки (иногда заклинания): ПМ, БкУ, Комплекции, Скорости и атак нет.
- [low] `griby-s-yuggota-ru/character/victor-montain-wife` Мария Уаман — Имя придумано (Р-150), в книге — «Жена Виктора». В книге у статблока только характеристики, Рассудок, ПЗ и навыки (иногда заклинания): ПМ, БкУ, Комплекции, Скорости и атак нет.
- [low] `griby-s-yuggota-ru/character/victor-montain` Виктор Монтэйн — В книге у статблока только характеристики, Рассудок, ПЗ и навыки (иногда заклинания): ПМ, БкУ, Комплекции, Скорости и атак нет. Возраст: в сцене — «мужчина 55 лет», в описании — «в свои пятьдесят с по
- [low] `griby-s-yuggota-ru/creature/bay-robot` Робот доктора Дитера — Машина с блоком характеристик — по образцу «Робота-убийцы» Pulp Cthulhu (вид существа, подкатегория «робот»). У робота нет ВЫН, НАР, ИНТ, МОЩ, ОБР; ЛВК — половина ЛВК оператора. «С внутренним уроном» 
- [low] `griby-s-yuggota-ru/creature/bay-thing-from-between-planes` Нечто из межмирья — Уникальное существо сценария (Р-74). В книге нет МОЩ, ПМ, БкУ и Комплекции.
- [low] `griby-s-yuggota-ru/creature/celaeno-sleeper-in-the-lake` Спящий в Озере — Статблока в книге нет.
- [low] `coc:spell:create-yithian-communicator` Создание коммуникатора — Новое заклинание «Грибов с Юггота»: в книге только название и условие. Английское название — по оригиналу «The Fungi from Yuggoth» (Chaosium, 1984; указатель заклинаний, с. 74); оригинал не записан в 
- [low] `coc:spell:dismiss-dhole` Отпустить Дхоула — Новое заклинание «Грибов с Юггота»: в книге только название, цены, времени и механики нет. Английское название — по оригиналу «The Fungi from Yuggoth» (Chaosium, 1984; указатель заклинаний, с. 74); ор
- [low] `coc:spell:enchant-incense` Зачаровать ладан — Новое заклинание «Грибов с Юггота»: в книге только название и назначение. Тип «Зачарование», семейство «Зачаровать предмет» и механика «ритуал» — вывод из текста (Р-41). Английское название — по ориги

### Convicts & Cthulhu — Ticket of Leave #15 -The Death Knells (`convicts-tol-15-en`) — 18

**Картинки** (10)

- [high] с. 3: 2 карт. (554×612, 538×1063); без картинки: Три бракованных колокола интендантства (item)
- [high] с. 5: 1 карт. (536×1431); без картинки: «Чёрный Ричард» (character), Чарльз Седжвик (character), Мэтью Седжвик (character), Живые Ночные Тени (creature), Портовый колокол (item)
- [high] с. 7: 1 карт. (1173×1484); без картинки: «Чёрный Ричард» (character), Каторжная бригада Чарльза Седжвика (character), Чарльз Седжвик (character), Мэтью Седжвик (character), Три бракованных колокола интендантства (item)
- [high] с. 11: 1 карт. (1173×1484); без картинки: Мэтью Седжвик (character)
- [high] с. 21: 2 карт. (1056×760, 1027×725); без картинки: Чарльз Седжвик (character), Живые Ночные Тени (creature)
- [high] с. 22: 1 карт. (534×984); без картинки: Каллум Макаллистер (character), Джон Кеттл (character), Живые Ночные Тени (creature), Три бракованных колокола интендантства (item)
- [high] с. 23: 1 карт. (501×626); без картинки: Живые Ночные Тени (creature), Три бракованных колокола интендантства (item)
- [medium] с. 25: 1 карт. (1182×1509); на странице: Выдержка из дневника Мэтью Седжвика
- [medium] с. 26: 1 карт. (1168×1500); на странице: Выдержка из дневника Мэтью Седжвика
- [low] с. 2: 1 карт. (542×698); на странице: Музыка каторжной эпохи, Новая профессия: музыкант

**Контекст** (8)

- [low] `convicts-tol-15-en/character/callum-mcallister` Каллум Макаллистер — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Эпоха — колониальный Новый Южный Уэльс (в осях — «other»). Статблока нет:
- [low] `convicts-tol-15-en/character/charles-sedgwick` Чарльз Седжвик — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Эпоха — колониальный Новый Южный Уэльс (в осях — «other»). Статблока нет:
- [low] `convicts-tol-15-en/character/john-kettle` Джон Кеттл — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Эпоха — колониальный Новый Южный Уэльс (в осях — «other»). Статблока нет:
- [low] `convicts-tol-15-en/creature/lively-nightshades` Живые Ночные Тени — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Эпоха — колониальный Новый Южный Уэльс (в осях — «other»). Статблока нет:
- [low] `convicts-tol-15-en/creature/thing-from-the-pit` Тварь из Ямы — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Эпоха — колониальный Новый Южный Уэльс (в осях — «other»). Статблока нет:
- [low] `convicts-tol-15-en/rule/new-occupation-musician` Новая профессия: музыкант — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Эпоха — колониальный Новый Южный Уэльс (в осях — «other»). Выпуск в библи
- [low] `convicts-tol-15-en/scenario/death-knells` Похоронный звон — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Эпоха — колониальный Новый Южный Уэльс (в осях — «other»). Выпуск «Ticket
- [low] `coc:spell:enchant-ritual-bell` Зачаровать ритуальный колокол — Русский текст — наш перевод с английского оригинала (Р-251, Р-21). Выпуск в библиотеке — «unstatted», поэтому стоимости числом нет («sacrifice power»); тип «Зачарование» и механика «ритуал» (несколько

### The Haunted Clubhouse (`haunted-clubhouse-en`) — 16

**Картинки** (16)

- [high] с. 3: 1 карт. (1699×451); без картинки: Эван Росс (character), Стивен Смозерс (character), Тайлер Брукс (character)
- [high] с. 4: 1 карт. (631×1399); без картинки: Алан Смозерс (character), Стивен Смозерс (character), Обломки костей в чёрной слизи (item)
- [high] с. 5: 2 карт. (708×728, 957×1025); без картинки: Джеймс Мэдисон (character), Обгоревшие бумаги Мэдисона (item), Машина Мэдисона (item)
- [high] с. 6: 2 карт. (1122×546, 704×720); без картинки: Алан Смозерс (character), Джеймс Мэдисон (character), Мисс Хейз (character), Стивен Смозерс (character), Надписи красным мелом на стенах Клуба (handout)
- [high] с. 7: 4 карт. (1576×1133, 2197×1554, 1428×296, 1351×256); без картинки: Стивен Смозерс (character), Надписи красным мелом на стенах Клуба (handout), Записная книжка Смозерса (item)
- [high] с. 10: 1 карт. (1155×1634); без картинки: Джордан Критчли (character), Нэйтан Мюллер (character), Офицеры шерифа (character), Охотники (character), Роуэн Критчли (character)
- [high] с. 11: 1 карт. (1845×2065); без картинки: Стивен Смозерс (character)
- [high] с. 13: 4 карт. (1476×1192, 1630×2500, 1428×296, 1351×256); без картинки: Эван Росс (character), Гейл Лайнхэм (character), Коди Беннет (character), Райан Каллахан (character), Сэмюэл Лайнхэм (character)
- [high] с. 14: 1 карт. (1378×2462); без картинки: Гейл Лайнхэм (character), Сэмюэл Лайнхэм (character)
- [high] с. 15: 1 карт. (1008×2524); без картинки: Пол Миллер (character), Сью Миллер (character)
- [medium] с. 1: 1 карт. (2485×3508); на странице: Маленький клуб ужасов
- [medium] с. 2: 1 карт. (1699×451); страницу не цитирует никто
- [medium] с. 16: 2 карт. (1138×3264, 595×1399); на странице: Уолтер Мартин
- [medium] с. 19: 1 карт. (1200×900); страницу не цитирует никто
- [medium] с. 20: 1 карт. (894×1258); страницу не цитирует никто
- [medium] с. 22: 1 карт. (2485×3508); на странице: Маленький клуб ужасов

### Keeper Rulebook (англ.) (`keeper-rulebook-en`) — 16

**Тексты** (16)

- [high] с. 4 (физ. 5) — с. 8 (физ. 9): 4 стр., 1241 слов не цитирует ни одна запись; headings: Acknowledgements; Matthew Sanderson, Dean Engelhardt, Matt Anderson,; Kramer, Scott David Aniolowski, Brian Courtemache, Brian; Dedications
- [high] с. 22 (физ. 23) — с. 27 (физ. 28): 6 стр., 3851 слов не цитирует ни одна запись; headings: Call of Cthulhu; Howard Philips; Lovecraft; His Life and the Creation of
- [high] с. 56 (физ. 57) — с. 59 (физ. 60): 4 стр., 1931 слов не цитирует ни одна запись; headings: Call of Cthulhu; Skill List; Electrical Repair (10%); Fast Talk (05%); near: Описание навыков; Проверка двух и более навыков; Социальные навыки: в чём разница?
- [high] с. 61 (физ. 62) — с. 66 (физ. 67): 6 стр., 3833 слов не цитирует ни одна запись; headings: Credit Rating (0%); Cthulhu Mythos (0%); Call of Cthulhu is not a game; Credit Rating can change; near: Примеры применения навыка Иностранный язык; Социальные навыки: в чём разница?
- [high] с. 68 (физ. 69) — с. 77 (физ. 78): 9 стр., 5876 слов не цитирует ни одна запись; headings: Call of Cthulhu; Library Use (20%); Listen (20%); Locksmith (01%); near: Примеры применения навыка Иностранный язык; Специализации: перенос бонусов
- [high] с. 285 (физ. 286) — с. 309 (физ. 310): 25 стр., 13672 слов не цитирует ни одна запись; headings: Colours Out of Space; Colour out of Space; Though incorporeal, its passing nonetheless feels like; INT; near: Песнопение Вак-Вирадж; Раздел 2. Божества Мифов
- [high] с. 312 (физ. 313) — с. 327 (физ. 328): 16 стр., 8814 слов не цитирует ни одна запись; headings: Call of Cthulhu; Azathoth; Fighting 100% (50/20), damage 1D100 hit points; Cult; near: Паук Ленга; Породить отродье
- [high] с. 329 (физ. 330) — с. 331 (физ. 332): 3 стр., 1632 слов не цитирует ни одна запись; headings: SPAWN OF UBBO-SATHLA; STR; CON; SIZ; near: Породить отродье; Раздел 3. Традиционные монстры
- [high] с. 346 (физ. 347) — с. 363 (физ. 364): 18 стр., 10428 слов не цитирует ни одна запись; headings: Call of Cthulhu; Amidst the; Ancient Trees; Introduction; near: Багровые письмена
- [high] с. 406 (физ. 407) — с. 419 (физ. 420): 14 стр., 5350 слов не цитирует ни одна запись; headings: Call of Cthulhu; Summary of; Game System; Rules; near: Бомба трубчатая; Граната ручная; Гранатомёт «M72 LAW»
- [medium] с. 283 (физ. 284): 1 стр., 647 слов не цитирует ни одна запись; headings: SPECIAL POWERS; Chthonians; BYAKHEE, The star-steeds; STR; near: Заклинания чудовищ; Как убить чудовище; Песнопение Вак-Вирадж
- [medium] с. 333 (физ. 334) — с. 334 (физ. 335): 2 стр., 1124 слов не цитирует ни одна запись; headings: Mummies; Because of the bitumen and bandages frequent-; Special Powers; CON 80; near: Раздел 3. Традиционные монстры; Раздел 4. Животные
- [low] с. 35 (физ. 36): 1 стр., 211 слов не цитирует ни одна запись; headings: STR+SIZ; near: Создаём своего сыщика; Шаг 2. Выбор рода занятий; Шаг 3. Выбор навыков и распределение пунктов навыков
- [low] с. 338 (физ. 339): 1 стр., 433 слов не цитирует ни одна запись; headings: Call of Cthulhu; Horse; RAT PACK; STR; near: Почувствовать жизнь; Учуять что-то интересное
- [low] с. 386 (физ. 387) — с. 389 (физ. 390): 4 стр., 2176 слов не цитирует ни одна запись; headings: Call of Cthulhu; An alphabetical index of the key termi-; Cthulhu Mythos from secondary sourc-; Skill points are immediately deducted as; near: Использование материалов из предыдущих изданий «Зова Ктулху»; Перенос сыщиков
- [low] с. 426 (физ. 427) — с. 436 (физ. 437): 11 стр., 8448 слов не цитирует ни одна запись; headings: Call of Cthulhu; Andrew Nicholson, Matthew Sanderson, Paul David Watts,; Plageman, Chris Padgett, Chad Roberts, Thomas Shavor,; Don Campagna, Rusty Totten-Emerson, Mike Vergamini,

### Petersen's Abominations (`petersens-abominations-en`) — 16

**Тексты** (1)

- [low] с. 195 (физ. 196) — с. 201 (физ. 202): 7 стр., 1013 слов не цитирует ни одна запись; headings: INDEX; Theft of Daylight, The���������������13; Tlingit People��� 10, 12, 13, 14, 15,; Tlingit Worker �������������������������32

**Картинки** (9)

- [high] с. 141 (физ. 142): 1 карт. (1193×1553); без картинки: Углекислотные огнетушители (item)
- [medium] с. 200 (физ. 201): 2 карт. (1193×1553, 429×573); страницу не цитирует никто
- [low] с. 143 (физ. 144): 1 карт. (398×531); на странице: Филипп Суонн, Мохол
- [low] с. 144 (физ. 145): 1 карт. (398×531); на странице: Терри Дуглас, Мохол
- [low] с. 145 (физ. 146): 1 карт. (398×531); на странице: Триша Хики, Мохол
- [low] с. 146 (физ. 147): 1 карт. (398×531); на странице: Виктор Манн, Мохол
- [low] с. 147 (физ. 148): 1 карт. (398×531); на странице: Клэрис Уильямс, Мохол
- [low] с. 193 (физ. 194): 2 карт. (913×591, 912×573); на странице: Материал: голос 1 — Инфернальный механизм, Материал: голос 2 — Око Ньярлатхотепа
- [low] с. 201 (физ. 202): 2 карт. (960×322, 468×724); страницу не цитирует никто

**Контекст** (6)

- [low] `petersens-abominations-en/character/alexa-luna` Алекса Луна — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 1). Сценарий «Voice over the Phone» (гл. 5, с. 149–185); официальные русс
- [low] `petersens-abominations-en/character/daniel-duran` Даниэль Дуран — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 1). Сценарий «Voice over the Phone» (гл. 5, с. 149–185); официальные русс
- [low] `petersens-abominations-en/character/dylan-coggins` Дилан Коггинс — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 1). Сценарий «Voice over the Phone» (гл. 5, с. 149–185); официальные русс
- [low] `petersens-abominations-en/character/emiliano-garcia` Эмилиано Гарсия — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 1). Сценарий «Voice over the Phone» (гл. 5, с. 149–185); официальные русс
- [low] `petersens-abominations-en/character/frank-williams` Фрэнк Уильямс — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 1). Сценарий «Voice over the Phone» (гл. 5, с. 149–185); официальные русс
- [low] `petersens-abominations-en/character/julieta-cruz` Хулиета Крус — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 1). Сценарий «Voice over the Phone» (гл. 5, с. 149–185); официальные русс

### веб-помощник (`web-helper-coc`) — 16

**Контекст** (16)

- [low] `coc:spell:call-dismiss-atlach-nacha` Вызов/изгнание Атлач-Начи — В книгах статьи нет — только название из статблока; механика — по общему заклинанию «Вызов божества» («Книга хранителя», с. 245, 248).
- [low] `coc:spell:call-dismiss-cthulhu` Вызов/изгнание Ктулху — В книгах статьи нет — только название из статблока; механика — по общему заклинанию «Вызов божества» («Книга хранителя», с. 245, 248).
- [low] `coc:spell:call-dismiss-nyarlathotep` Вызов/изгнание Ньярлатхотепа — В книгах статьи нет — по веб-помощнику. «Вызвать рогатого мужа» — название из списка заклинаний книги в КХ (Call Forth the Horned Man).
- [low] `coc:spell:contact-atlach-nacha` Связь с божеством: Атлач-Нача — В книгах статьи нет — только название из статблока; механика — по общему заклинанию «Связь с божеством» («Книга хранителя», с. 254).
- [low] `coc:spell:contact-father-dagon` Связь с Отцом Дагоном — в книгах статьи нет — по веб-помощнику; время сотворения взято из общих правил заклинаний связи.
- [low] `coc:spell:contact-ghatanothoa` Связь с божеством: Гатанотоа — в книгах статьи нет — по веб-помощнику; цена и время — по общим правилам «Связи с божеством» (русская КХ).
- [low] `coc:spell:contact-hastur` Связь с божеством: Хастур — В книгах статьи нет — только название из статблока; механика — по общему заклинанию «Связь с божеством» («Книга хранителя», с. 254).
- [low] `coc:spell:contact-lrogg` Связь с божеством: Лрогг — В книгах статьи нет — только название из статблока; механика — по общему заклинанию «Связь с божеством» («Книга хранителя», с. 254).
- [low] `coc:spell:contact-mother-hydra` Связь с Матерью Гидрой — в книгах статьи нет — по веб-помощнику; время сотворения взято из общих правил заклинаний связи.
- [low] `coc:spell:contact-nyogtha` Связь с божеством: Ниогта — в книгах статьи нет — по веб-помощнику; цена и время — по общим правилам «Связи с божеством» (русская КХ). «Связь с темнейшим» — название в гримуаре по веб-помощнику.
- [low] `coc:spell:contact-shudde-mell` Связь с Шудде-Мьеллом — в книгах статьи нет — по веб-помощнику; цена и время — по общим правилам «Связи с божеством» (русская КХ).
- [low] `coc:spell:contact-yibb-tstll` Связь с божеством: Йибб-Тистл — в книгах статьи нет — по веб-помощнику; цена и время — по общим правилам «Связи с божеством» (русская КХ). «Наваждения Того, Кто Топит» — название в гримуаре по веб-помощнику.
- [low] `coc:spell:contact-yuggya` Связь с божеством: Юггья — в книгах статьи нет — по веб-помощнику; цена и время — по общим правилам «Связи с божеством» (русская КХ). В базе нет существа Юггья — refs пусты.
- [low] `coc:spell:mesmerize` Заворожить — Только название из статблока (Саайтии, Malleus Monstrorum); в книгах статьи нет.
- [low] `coc:spell:summon-bind-chthonian` Призыв/укрощение хтонийца — Только название из статблока (Айхорт, русская «Книга хранителя»); в книгах статьи нет — механика по общему заклинанию «Призыв/укрощение» (Grand Grimoire).
- [low] `coc:spell:summon-bind-ghoul` Призыв/укрощение упыря — Только название из статблока (Айхорт, русская «Книга хранителя»); в книгах статьи нет — механика по общему заклинанию «Призыв/укрощение» (Grand Grimoire).

### Слабо (Монстры Эдны) (`slabo-ru`) — 15

**Тексты** (1)

- [low] с. 3 (физ. 10): 1 стр., 120 слов не цитирует ни одна запись; headings: Теперь вы и ваши товарищи-герои-дети становитесь; Кевин Росс; Из района, где жила Эвелин Барнейкер; Сентябрь 2017 года; near: Слабо

**Картинки** (14)

- [high] с. 15 (физ. 22): 1 карт. (576×746); без картинки: Зеркала дома Барнакеров (item), Кухонные ножи (item), Рюкзак Старика Дэнни (item)
- [high] с. 22 (физ. 29): 1 карт. (447×1117); без картинки: Донна Бриггс (character), Мистер Бриггс (character), Альбом вырезок мистера Бриггса (item), Рука славы Старика Дэнни (item), Вещи на теле Старика Дэнни (item)
- [high] с. 30 (физ. 37): 1 карт. (530×1322); без картинки: Рука славы Старика Дэнни (item), Книга заклинаний Эвелин (tome)
- [high] с. 36 (физ. 43): 1 карт. (649×874); без картинки: Кожаный слуга (creature)
- [high] с. 40 (физ. 47): 1 карт. (531×614); без картинки: Книга заклинаний Эвелин (tome)
- [medium] с. -6 (физ. 1): 2 карт. (1229×1589, 637×304); на странице: Слабо
- [medium] с. 34 (физ. 41): 1 карт. (1196×1587); на странице: Раздаточный материал №1: страница гримуара Эвелин
- [medium] с. 68 (физ. 75): 1 карт. (1126×1460); на странице: Раздаточный материал №1: страница гримуара Эвелин
- [medium] с. 69 (физ. 76): 11 карт. (275×1451, 616×1175, 342×1244, 637×304…); на странице: Слабо
- [low] с. 11 (физ. 18): 1 карт. (430×587); на странице: Цистерна за домом Барнакеров (location), Пруд с рыбой за домом Барнакеров (location), Цистерна (scene), Пруд с рыбой (scene), Сарай (scene)
- [low] с. 29 (физ. 36): 1 карт. (576×746); на странице: Под подвалом (location), Груда костей в норе (location), Ниша Эвелин (location), Туннель к люку под крыльцом (location), Небольшое помещение под решеткой (location)
- [low] с. 37 (физ. 44): 3 карт. (442×310, 453×300, 453×294); на странице: Рои летучих мышей («Слабо»), Псевдо-крысы, Крысиные стаи («Слабо»)
- [low] с. 38 (физ. 45): 2 карт. (451×292, 455×647); на странице: Псевдо-летучие мыши, Псевдо-крысы, Растис
- [low] с. 49 (физ. 56): 1 карт. (408×464); на странице: Хватай мачете, или Как я научился не сходить с ума и полюбил фильмы ужасов 80-х

### Ктулху: Тёмные века (фанатский перевод 2-го издания 7e) (`temnye-veka-tri-stsenariya-ru`) — 15

**Тексты** (3)

- [low] с. 0 (физ. 1) — с. 3 (физ. 4): 3 стр., 1000 слов не цитирует ни одна запись; headings: HORROR ROLEPLAYING DURING THE DARK AGES; England, with nothing but their wits; Dark Ages begins…; Printed in Lithuania
- [low] с. 263 (физ. 264) — с. 270 (физ. 271): 8 стр., 1577 слов не цитирует ни одна запись; headings: THE HUNT; INDEX; Assets ����������������������71, 73, 98, 99; Aberffraw�����������������������������������36; near: Библиография (Тёмные века); Лист сыщика Тёмных веков
- [low] с. 273 (физ. 274): 1 стр., 317 слов не цитирует ни одна запись; headings: HORROR ROLEPLAYING DURING THE DARK AGES; England, with nothing but their wits; Dark Ages begins…; Printed in Lithuania; near: Лист сыщика Тёмных веков

**Картинки** (12)

- [high] с. 192 (физ. 193): 1 карт. (518×767); без картинки: Хартверу (character), Иса (character), Кость пальца святого Мартина (item)
- [high] с. 193 (физ. 194): 1 карт. (491×786); без картинки: Альфред (character), Хартверу (character)
- [high] с. 196 (физ. 197): 1 карт. (475×682); без картинки: Эдд (character), Хафден (character), Свиток «Президии Финиум» и шкура ночного призрака (item)
- [high] с. 197 (физ. 198): 1 карт. (512×736); без картинки: Синред (character), Эрнвульф (character), Годред и Гримволд (character), Хафден (character), Хигит (character)
- [high] с. 198 (физ. 199): 1 карт. (538×719); без картинки: Годред и Гримволд (character), Хигит (character), Вульфрун (character), Продукция варениев (item)
- [high] с. 201 (физ. 202): 1 карт. (502×683); без картинки: Элфгиест (character), Ламбин (character), Унфурт (character), Сыворотка подчинения (item)
- [high] с. 206 (физ. 207): 1 карт. (517×829); без картинки: Ланфранк (character), Окта (character), Ослафа (character), Медовуха Милдойны (item)
- [high] с. 207 (физ. 208): 1 карт. (457×733); без картинки: Гай Монс (character), Окта (character), Мерзкий грибок (item)
- [high] с. 210 (физ. 211): 1 карт. (465×744); без картинки: Гримцител (character), Хотер (character), Джумин (character), Ланфранк (character), Медвин (character)
- [high] с. 212 (физ. 213): 1 карт. (1031×668); без картинки: Медвин (character), Пенда Орлиный Глаз (character)
- [high] с. 214 (физ. 215): 1 карт. (578×815); без картинки: Викинги, люди Ингви (character)
- [medium] с. 209 (физ. 210): 1 карт. (358×498); без картинки: Хлод, члены банды Эдрика (character)

### Cthulhu Dark Ages (7e, предварительная версия — не изданная книга) (`cthulhu-dark-ages-en`) — 14

**Тексты** (14)

- [high] с. 7 — с. 31: 24 стр., 11011 слов не цитирует ни одна запись; headings: Introduction to the; Second Edition; Chad Bowser and Andi Newton; Cthulhu Dark Ages; near: Булава; Копьё длинное; Копьё короткое
- [high] с. 35 — с. 38: 4 стр., 1843 слов не цитирует ни одна запись; headings: Cthulhu Dark Ages; Where are the; Shields; Equipment and Weapons; near: Баллиста; Верность: письмо Фульберта Шартрского и соглашение Гуго Лузиньянского; Катапульта
- [high] с. 45 — с. 47: 3 стр., 1840 слов не цитирует ни одна запись; headings: Cthulhu Dark Ages; Entering the Order; Peasants may become servants of the monastery,; The Monastic Offices; near: Доктрина Тёмных веков; Игровая система (Тёмные века); Статус и расходы сыщика (Тёмные века)
- [high] с. 73 — с. 82: 9 стр., 4893 слов не цитирует ни одна запись; headings: Cthulhu Dark Ages; Anglo-Saxon England; Anglo-Saxon life—there’s a Bibliography for Keepers to; He’s responsible for administration, meting out justice,; near: Альтернативная проверка Рассудка (Тёмные века); Встреча с монстром (Тёмные века); Преступление и наказание
- [high] с. 84 — с. 88: 5 стр., 2900 слов не цитирует ни одна запись; headings: Cthulhu Dark Ages; Mutilation and Execution; Outlawry; Feuds; near: Вера: христианство и народные верования; Преступление и наказание
- [high] с. 90 — с. 93: 4 стр., 2370 слов не цитирует ни одна запись; headings: Cthulhu Dark Ages; From; Mar 1051; The Old Ways; near: Вера: христианство и народные верования; Здоровье и исцеление
- [high] с. 95 — с. 99: 5 стр., 3255 слов не цитирует ни одна запись; headings: Cthulhu Dark Ages; Canterbury (Cantwaraburh); Gazzetteer of; Anglo-Saxon England; near: Здоровье и исцеление; Расследование ужасов в Тёмные века; Соберите группу вместе (Тёмные века)
- [high] с. 108 — с. 119: 12 стр., 7811 слов не цитирует ни одна запись; headings: Cthulhu Dark Ages; The Cthulhu Mythos; Playtest Notes; The Mythos In The; near: Вызов Бугг-Шаша; Максимальный ужас (Тёмные века)
- [high] с. 122 — с. 153: 31 стр., 12887 слов не цитирует ни одна запись; headings: Cthulhu Dark Ages; Ghoul, Contact Sand Dweller, Contact Deity/Nyarlatho-; Song of Yste; Testament of Carnamagos; near: Вызов/изгнание Рлима Шайкорта
- [high] с. 178 — с. 181: 4 стр., 2290 слов не цитирует ни одна запись; headings: Cthulhu Dark Ages; The Hunt; Involving the Investigators; Keeper’s Background; near: Озеро Северн; Опередить похитителей; Остров
- [high] с. 183 — с. 203: 19 стр., 10088 слов не цитирует ни одна запись; headings: Cthulhu Dark Ages; Edric the Bloodhand; Savvy investigators will realize that Edric, despite; The Gotii Village; near: Аббатство; Автомат; Авторы
- [medium] с. 40: 1 стр., 747 слов не цитирует ни одна запись; headings: Cthulhu Dark Ages; Types of Magic; Magic; Verbal elf-charms are popular in Anglo-Saxon England,; near: Верность: письмо Фульберта Шартрского и соглашение Гуго Лузиньянского; Заговор от летучего яда
- [low] с. 4: 1 стр., 350 слов не цитирует ни одна запись; headings: Authors; Clear Credit; Supplementary Rules and Development; Mike Mason
- [low] с. 43: 1 стр., 557 слов не цитирует ни одна запись; headings: Cthulhu Dark Ages; Christianity, Eastern Orthodox Christianity, Judaism,; Religion; Players Guide to the Dark Ages; near: Доктрина Тёмных веков; Устные традиции (Тёмные века)

### Лохмотья Короля (`lokhmotya-korolya-ru`) — 13

**Картинки** (6)

- [high] с. 20: 1 карт. (484×663); без картинки: Раздаточный материал «Лохмотья Короля» № 4: письмо доктора Хайсмита (handout)
- [medium] с. 41: 1 карт. (771×940); на странице: Беседа с доктором Хайсмитом (scene)
- [low] с. 42: 1 карт. (652×530); на странице: Похоронное бюро Эймса (location), Дом Роби (location), Церковь Святого Петра (location), Освещение убийств Роби в новостях (scene)
- [low] с. 54: 1 карт. (660×856); на странице: Допрос Эванса (scene)
- [low] с. 211: 1 карт. (456×281); на странице: Университет: упоминание о Дракмаре (scene)
- [low] с. 336: 1 карт. (369×727); на странице: Раздаточный материал «Лохмотья Короля» № 8: «Смертельное ножевое ранение в Св. парк Джеймса»

**Связи** (6)

- [low] `lokhmotya-korolya-ru/scene/flight-bacon-obituary` Некролог Бэкона — сцена без места; сценарий lokhmotya-korolya-ru/scenario/flight-north
- [low] `lokhmotya-korolya-ru/scene/flight-gresty-second-letter` Второе письмо Грести — сцена без места; сценарий lokhmotya-korolya-ru/scenario/flight-north
- [low] `lokhmotya-korolya-ru/scene/flight-roby-note-to-delia` Записка Роби к Делии — сцена без места; сценарий lokhmotya-korolya-ru/scenario/flight-north
- [low] `lokhmotya-korolya-ru/scene/springer-gresty-first-letter` Первое письмо Уилфреда Грести — сцена без места; сценарий lokhmotya-korolya-ru/scenario/springer-mound
- [low] `lokhmotya-korolya-ru/scene/springer-highsmith-letter` Письмо от доктора Хайсмита — сцена без места; сценарий lokhmotya-korolya-ru/scenario/springer-mound
- [low] `lokhmotya-korolya-ru/scene/talk-the-gap-year` Перерыв: год между Шотландией и Грести — сцена без места; сценарий lokhmotya-korolya-ru/scenario/talk-of-goatswood

**Контекст** (1)

- [low] `lokhmotya-korolya-ru/handout/drakmar-handout-29-schippone-diary` Раздаточный материал «Лохмотья Короля» № 29: дневник Карло Скиппоне (итальянский текст) — Текст на картинках не расшифровывается: это рукописный итальянский оригинал, по сюжету — то, что сыщикам ещё нужно перевести (Р-130: в text — пересказ). В русском издании четыре листа (с. 354–355, до 

### Malleus Monstrorum, т. I (`malleus-monstrorum-1-en`) — 13

**Тексты** (5)

- [low] с. 1 — с. 8: 6 стр., 2516 слов не цитирует ни одна запись; headings: CTHU LHU MYTHOS BESTIARY; VOLUME I; V olume I; Printed in Lithuania
- [low] с. 172: 1 стр., 522 слов не цитирует ни одна запись; headings: MONSTERS; CHAPTER; FROM FOLKLORE; CONSIDERATIONS; near: Блуждающий огонь; Спектральный чёрный пёс
- [low] с. 206: 1 стр., 121 слов не цитирует ни одна запись; headings: M i n i o n; MINION ONE; Name; Description
- [low] с. 210 — с. 212: 2 стр., 259 слов не цитирует ни одна запись; headings: INDEX
- [low] с. 215 — с. 218: 3 стр., 698 слов не цитирует ни одна запись; headings: CONTRIBUTOR BIOGRAPHIES; MIKE MASON; Around the millennium, Mike published The Whisperer,; Robert Bloch, Ramsey Campbell, Thomas Ligotti, TED

**Контекст** (8)

- [low] `coc:creature:chthonian-hatchling` Хтониец, детёныш (до первой стадии) — Блока характеристик в книге нет.
- [low] `coc:creature:ghadamon` Гхадамон — В книге только упоминание, без характеристик.
- [low] `coc:creature:piranha-school` Пираньи (стая) — блока характеристик в книге нет: статья даёт только правила стаи (численность, урон, спасение); потеря рассудка не указана.
- [low] `coc:creature:scorpion` Скорпион — блока характеристик в книге нет: статья — правило ужаления и таблица видов (место обитания, действие, урон); урон в способностях — как напечатано. Потеря рассудка не указана.
- [low] `coc:creature:the-five-watchers` Пять Стражей — в книге только упоминание, без характеристик.
- [low] `coc:creature:ubb-lor` Убб-лор — в книге только упоминание, без характеристик.
- [low] `coc:creature:venomous-spider` Ядовитый паук — Блока характеристик в книге нет: для пауков книга прямо называет профиль ненужным. Потеря рассудка не указана.
- [low] `coc:creature:wasp-and-bee-swarm` Осиный или пчелиный рой — блока характеристик в книгах нет: статья даёт только правила роя (длительность, бросок ВЫН, последствия). Потеря рассудка не указана. Числа — по Malleus (Р-22), кроме длительности атаки пчёл-убийц (оп

### Побег из Иннсмута (`pobeg-iz-innsmuta-ru`) — 13

**Тексты** (1)

- [low] с. 19: 1 стр., 190 слов не цитирует ни одна запись; headings: ПУТЕВОДИТЕЛЬ ПО ИННСМУТУ; И ОКРЕСТНОСТЯМ; УКАЗАТЕЛЬ; ТРУЩОБЫ СЕВЕРНОГО ПОБЕРЕЖЬЯ; near: «Сад» (бар и гриль); Анна Тилтон; Джордж Коул

**Картинки** (4)

- [high] с. 65: 2 карт. (1696×1112, 2285×1582); без картинки: Ралса Марш (character), Рут Гилман (character)
- [high] с. 67: 2 карт. (876×2168, 1087×3163); без картинки: Элизабет Кроуфорд (character), Ричард Мэннинг (character), Дневник Джереми Кроуфорда (handout), Дневник Элизабет Кроуфорд (handout)
- [high] с. 139: 1 карт. (2382×2088); без картинки: Чарльз Анзак (character)
- [medium] с. 186: 1 карт. (3119×2315); страницу не цитирует никто

**Связи** (4)

- [low] `pobeg-iz-innsmuta-ru/scene/problema-rozhdeniya` Проблема рождения — сцена без места; сценарий pobeg-iz-innsmuta-ru/scenario/nasledstvo-kroufordov
- [low] `pobeg-iz-innsmuta-ru/scene/reyd-kontakt` Контакт — сцена без места; сценарий pobeg-iz-innsmuta-ru/scenario/reyd-na-innsmut
- [low] `pobeg-iz-innsmuta-ru/scene/reyd-proverka-biografiy` Проект «Завет»: проверка биографий — сцена без места; сценарий pobeg-iz-innsmuta-ru/scenario/reyd-na-innsmut
- [low] `pobeg-iz-innsmuta-ru/scene/vstrevozhennyy-artur-anderson` Встревоженный Артур Андерсон — сцена без места; сценарий pobeg-iz-innsmuta-ru/scenario/pobeg-iz-innsmuta

**Контекст** (4)

- [low] `coc:creature:carnivorous-crustaceans` Плотоядные ракообразные — Блока характеристик в книге нет: числа (СИЛ хватки 45, 1 ПЗ, броня 2, урон 1 за раунд, потери Рассудка) взяты из текста; шанс атаки не указан.
- [low] `coc:spell:command-porpoise` Повелевать морской свиньёй — Только название из списков заклинаний «Побега из Иннсмута»; описания в книге нет. Русское название — наш перевод; тип и механика выведены из названия.
- [low] `coc:spell:command-shark` Повелевать акулой — Только название из списков заклинаний «Побега из Иннсмута»; описания в книге нет. Русское название — наш перевод; тип и механика выведены из названия.
- [low] `coc:tome:abyss-lore` Знание Бездны — Книга из «Побега из Иннсмута»: язык, автор, время изучения и уровень Мифов не указаны; кроме двух заклинаний — ещё 1–4 по выбору Хранителя. Английское название не известно (русское издание).

### Scritch Scratch (`scritch-scratch-en`) — 13

**Картинки** (13)

- [high] с. 7 (физ. 8): 10 карт. (512×1552, 512×863, 520×713, 689×1413…); без картинки: Семейная Библия Гуртинов (item)
- [medium] с. 2 (физ. 3): 6 карт. (1067×863, 889×1036, 1067×864, 889×1035…); на странице: Цап-царап
- [medium] с. 4 (физ. 5): 10 карт. (1067×863, 889×1036, 1067×864, 889×1035…); на странице: Маскоби (location), Съёмочная группа Манды Питерсон (organization), Уборочная фирма Пола Мартина (organization)
- [medium] с. 5 (физ. 6): 7 карт. (1067×863, 889×691, 1067×864, 357×1380…); на странице: Коттедж старого Гуртина (location), Чайная Люси (location), Маскоби (location), Закрытая школа Маскоби (location), Сувенирная лавка Маскоби (location)
- [medium] с. 9 (физ. 10): 8 карт. (1022×863, 1022×691, 520×1425, 689×1033…); на странице: Чайная Люси (location), Маскоби (location), Стоянка у въезда в Маскоби (location), Приезд в Маскоби (scene), В «Чайной Люси» (scene)
- [medium] с. 11 (физ. 12): 7 карт. (512×1896, 512×1552, 512×347, 520×1958…); на странице: Чайная Люси (location), Маскоби (location), Паб «Герб крысолова» (location), Церковь Святой Гертруды (location), В «Чайной Люси» (scene)
- [medium] с. 27 (физ. 28): 1 карт. (1700×2184); на странице: Пол Мартин
- [medium] с. 29 (физ. 30): 1 карт. (1700×2184); на странице: Ширли Мартин
- [medium] с. 31 (физ. 32): 1 карт. (1700×2184); на странице: Саймон Джонсон
- [medium] с. 33 (физ. 34): 1 карт. (1700×2184); на странице: Манда Питерсон
- [medium] с. 35 (физ. 36): 1 карт. (1700×2184); на странице: Том Чеймберс
- [medium] с. 37 (физ. 38): 1 карт. (1700×2184); на странице: Элли Стэмфорд
- [medium] с. 39 (физ. 40): 1 карт. (2550×3275); страницу не цитирует никто

### Царство Террора (`tsarstvo-terrora-ru`) — 13

**Тексты** (1)

- [low] с. 3: 1 стр., 472 слов не цитирует ни одна запись; headings: CREDITS; Author; Mark Morrison; Additional Writing

**Картинки** (7)

- [high] с. 57: 1 карт. (1193×1530); без картинки: Максимилиан Робеспьер (character)
- [medium] с. 2: 1 карт. (1080×1080); страницу не цитирует никто
- [medium] с. 5: 1 карт. (1147×1481); на странице: Царство Террора
- [medium] с. 17: 1 карт. (1147×1481); на странице: Площадь Революции (location), Нарратив пролога: Человек в повозке (scene)
- [medium] с. 20: 1 карт. (832×1072); на странице: Катакомбы (location), Начало: кладбище (scene), Карета (scene)
- [medium] с. 74: 1 карт. (972×1237); на странице: Зачаровать жертвенный кинжал, Ритуал жертвоприношения, Царство #5: отрывок из «Верховной Пустоты»
- [low] с. 99: 1 карт. (912×591); на странице: Хронология Французской революции («Царство Террора»)

**Контекст** (5)

- [low] `tsarstvo-terrora-ru/character/1794-richebourg` Ришбур — Только характеристики для погони (Скорость 7, ВЫН 60, ЛВК 50, СИЛ 45 и четыре навыка), как в книге и в английском оригинале; половина и пятая навыков посчитаны (в книге их нет). Герцогиня Орлеанская с
- [low] `tsarstvo-terrora-ru/creature/seed-bastille-thing` Нечто в Бастилии — Своего статблока нет: книга велит брать характеристики огненного вампира (coc:creature:fire-vampire) с заменой жара на холод. Название записи — по заголовку задумки.
- [low] `tsarstvo-terrora-ru/creature/seed-gaueko` Гауэко — Своего статблока нет — по профилю бесформенного отродья (instance_of). В переводе — «бесформенное порождение Цатхоггуа».
- [low] `coc:spell:enchant-sacrificial-dagger` Зачаровать жертвенный кинжал — Новое заклинание кампании «Царство Террора»: книга только называет его (с. 73, 96), механика — из сюжета (с. 66, 74, 78), вывод из текста (Р-41). В Grand Grimoire заклинания нет. С «Зачаровать нож» (c
- [low] `coc:spell:ritual-of-sacrifice` Ритуал жертвоприношения — Новое заклинание кампании «Царство Террора» (фанатский перевод 7e — источник русского текста). Цены, времени сотворения и проверок книга не даёт: в `cost` и `casting_time` — то, что сказано во врезке 

### Ведомо ли любви прощение Ктулху (`vedomo-li-lyubvi-ru`) — 13

**Тексты** (2)

- [low] с. 57 (физ. 58): 1 стр., 152 слов не цитирует ни одна запись; headings: БИОГРАФИИ АВТОРОВ; АЙРИС КАМИНСКА; Японовед по образованию, Айрис является координатором; АННА МАРИЯ МАЗУР
- [low] с. 60 (физ. 61): 1 стр., 216 слов не цитирует ни одна запись; headings: ПРОЩЕНИЕ; Люблю тебя до смерти; Маска желания; Рестоном были приглашены на вечеринку в шикарные

**Картинки** (11)

- [high] с. 10 (физ. 11): 2 карт. (892×460, 818×450); без картинки: Эллен О’Салливан (character), Ивонн Лакур (character), Люсиль Моран (character)
- [high] с. 16 (физ. 17): 2 карт. (848×464, 782×453); без картинки: Ханджар (item)
- [high] с. 33 (физ. 34): 2 карт. (612×604, 571×579); без картинки: Сэм Гэррити (character), Миссис Ленокс (character), Деревянная коробка с маской (item)
- [high] с. 36 (физ. 37): 1 карт. (636×726); без картинки: Деревянная коробка с маской (item)
- [medium] с. 8 (физ. 9): 2 карт. (1016×1255, 911×1178); на странице: Материал: Любовь 1 — детство сыщика
- [medium] с. 9 (физ. 10): 2 карт. (1016×1258, 912×1181); на странице: Материал: Любовь 2 — последнее письмо Эллен
- [medium] с. 15 (физ. 16): 2 карт. (1016×1257, 912×1181); на странице: Материал: Любовь 4 — показания Гузенберга
- [medium] с. 18 (физ. 19): 2 карт. (944×1292, 1249×869); на странице: Материал: Любовь 7 — дневник Хэтти
- [medium] с. 27 (физ. 28): 2 карт. (1016×1258, 912×1181); на странице: Материал: Маска 1 — об Анне и Лукасе
- [medium] с. 38 (физ. 39): 1 карт. (380×380); без картинки: Японские телохранители (2) (character), Деревянная коробка с маской (item)
- [low] с. 34 (физ. 35): 4 карт. (584×659, 505×652, 872×496, 793×446); на странице: Неожиданная посылка (scene)

### Dead Light and Other Dark Turns (`dead-light-en`) — 12

**Тексты** (1)

- [low] с. 84 (физ. 85) — с. 89 (физ. 90): 5 стр., 1068 слов не цитирует ни одна запись; headings: INDEX; STORY SEEDS; AUTHOR BIOGRAPHIES; ALAN BLIGH

**Картинки** (10)

- [high] с. 20 (физ. 21): 1 карт. (674×1048); без картинки: Клем Тейлор (character), Годфри Уэбб (character), Бюро доктора Уэбба (item), Ключ от бюро (item), Бумажник Клема (item)
- [high] с. 21 (физ. 22): 1 карт. (674×1049); без картинки: Бюро доктора Уэбба (item), Ароматная восковая мазь (item), Дневник доктора Уэбба (tome)
- [high] с. 22 (физ. 23): 1 карт. (674×1048); без картинки: Карманная Библия доктора (item), Дневник доктора Уэбба (tome)
- [high] с. 51 (физ. 52): 2 карт. (1076×728, 983×637); без картинки: Бесформенный (creature), Жезл Вероники (item)
- [high] с. 52 (физ. 53): 2 карт. (600×720, 504×652); без картинки: Бесформенный (creature), Журнал Вероники (item)
- [high] с. 55 (физ. 56): 2 карт. (660×924, 553×855); без картинки: Малый ключ Соломона (tome), Керосин (item), Жезл Вероники (item)
- [medium] с. 23 (физ. 24): 1 карт. (674×1049); на странице: Подвал Гринэпл-Акра (location), Амбар-гараж Гринэпл-Акра (location), Коттедж Гринэпл-Акр (scene), Охота Мертвенного света (scene)
- [medium] с. 31 (физ. 32): 1 карт. (1229×1589); на странице: Поместье Уэйлендов (location), Дом Уэйлендов (location)
- [medium] с. 50 (физ. 51): 2 карт. (1076×728, 983×637); на странице: Покой (location), Молельня (location)
- [low] с. 24 (физ. 25): 2 карт. (668×880, 591×837); на странице: До рассвета (scene), Охота Мертвенного света (scene)

**Контекст** (1)

- [low] `coc:spell:recall-sin-eater` Призыв пожирателя грехов — Заклинание из дневника доктора Уэбба (сценарий «Dead Light», сборник «Dead Light and Other Dark Turns», 2019). Книга называет его только в профиле дневника и указателе («Recall Sin-Eater Spell», с. 28

### Horror on the Orient Express: Sticker, Postcard & Simulacrum Pack (англ., 7e) (`hotoe-sticker-pack-en`) — 10

**Картинки** (10)

- [medium] с. 4: 1 карт. (1920×1280); на странице: Почтовые открытки
- [medium] с. 5: 1 карт. (1920×1280); на странице: Почтовые открытки
- [medium] с. 8: 1 карт. (716×1314); на странице: Спичечный коробок Восточного экспресса
- [medium] с. 9: 1 карт. (1115×575); на странице: Багажные наклейки
- [medium] с. 10: 1 карт. (1225×1585); на странице: Лист-вырезка: Симулякр Седефкара и Мимс Сахис
- [low] с. 1: 1 карт. (837×567); на странице: Багажные наклейки
- [low] с. 2: 1 карт. (575×902); на странице: Багажные наклейки
- [low] с. 3: 1 карт. (483×367); на странице: Почтовые открытки
- [low] с. 6: 1 карт. (864×576); на странице: Почтовые открытки
- [low] с. 7: 1 карт. (864×576); на странице: Почтовые открытки

### Наедине с помехами (`naedine-s-pomekhami-ru`) — 10

**Картинки** (10)

- [medium] с. 5: 1 карт. (1245×562); на странице: Наедине с помехами
- [medium] с. 7: 2 карт. (480×465, 1245×562); на странице: Наедине с помехами
- [medium] с. 9: 1 карт. (1245×562); на странице: Журнал, Наедине с помехами
- [medium] с. 110: 1 карт. (608×490); без картинки: Дарси (character)
- [medium] с. 184: 1 карт. (1749×2274); на странице: Чарли
- [medium] с. 185: 1 карт. (1753×2269); страницу не цитирует никто
- [medium] с. 186: 1 карт. (1751×2278); на странице: Алекс
- [medium] с. 187: 1 карт. (1753×2269); страницу не цитирует никто
- [low] с. 82: 1 карт. (669×479); страницу не цитирует никто
- [low] с. 139: 1 карт. (469×372); на странице: Последователи Дитя Леса (organization)

### Viral (`viral-en`) — 10

**Картинки** (10)

- [medium] с. 111: 1 карт. (1228×1588); на странице: Марко Энтони Мальони
- [medium] с. 112: 1 карт. (1228×1588); на странице: Марко Энтони Мальони
- [medium] с. 113: 1 карт. (1228×1588); на странице: Коррина Тренч
- [medium] с. 114: 1 карт. (1228×1588); на странице: Коррина Тренч, Ведьмина доска Коррины
- [medium] с. 115: 1 карт. (1228×1588); на странице: Инок Джеремайя Икинс
- [medium] с. 116: 1 карт. (1228×1588); на странице: Инок Джеремайя Икинс
- [medium] с. 117: 1 карт. (1228×1588); на странице: Питер Уортон
- [medium] с. 118: 1 карт. (1228×1588); на странице: Питер Уортон
- [medium] с. 119: 1 карт. (1228×1588); на странице: Ку Хён
- [medium] с. 120: 1 карт. (1228×1588); на странице: Ку Хён

### Convicts & Cthulhu — Ticket of Leave #12 - Fallen Stars (`convicts-tol-12-en`) — 9

**Картинки** (9)

- [high] с. 4: 1 карт. (538×921); без картинки: Джон Уилсон (character), Мэтью Эверингем (character)
- [high] с. 8: 1 карт. (536×1492); без картинки: Алистер Моррант (character), Мэтью Эверингем (character), Карты и журналы прежних экспедиций (item)
- [high] с. 9: 2 карт. (501×688, 536×1492); без картинки: Алистер Моррант (character)
- [high] с. 17: 1 карт. (501×676); без картинки: Алистер Моррант (character), Джунба (character)
- [high] с. 18: 1 карт. (538×1218); без картинки: Голубогорские йови («Падшие звёзды») (creature), Прото-шоггот («Падшие звёзды») (creature), Мумия Старца (item), Контейнер с прото-шогготом (item)
- [medium] с. 3: 2 карт. (489×463, 1121×1204); на странице: Джозеф Бэнкс, Исследование Голубых гор
- [medium] с. 12: 1 карт. (542×546); без картинки: Джунба (character), Стазис-контейнеры с растениями (item)
- [medium] с. 16: 1 карт. (1173×1484); на странице: Инопланетный растительный вирус, Инопланетный растительный вирус
- [medium] с. 21: 1 карт. (501×287); без картинки: Алистер Моррант (character), Буррага (character)

### Horror on the Orient Express: Traveler's Companion (англ., 7e) (`hotoe-travelers-companion-en`) — 9

**Картинки** (9)

- [medium] с. 14: 1 карт. (651×1038); на странице: Эйфелева башня
- [low] с. 11: 1 карт. (653×526); на странице: Дувр (location), Станция «Сент-Панкрас» (location), Лондонский Тауэр (location), Отель «Мидленд Гранд» (location)
- [low] с. 20: 1 карт. (648×468); на странице: Музей Арло (location), Университет и библиотека (дворец Рюмин) (location), Женевское озеро (location)
- [low] с. 26: 1 карт. (648×451); на странице: Пьяцца дель Дуомо (location), Пьяцца делла Скала (location)
- [low] с. 30: 1 карт. (648×423); на странице: Библиотека Марчиана (location), Собор Святого Марка (location)
- [low] с. 34: 1 карт. (648×413); на странице: Замок Сан-Джусто (location), Городская библиотека (location), Гротта-Гиганте (location), Торговая и мореходная академия (location)
- [low] с. 39: 1 карт. (648×378); на странице: Большая рыночная площадь (location), Национальный музей Сербии (location)
- [low] с. 43: 1 карт. (653×533); на странице: София (location), Собор Александра Невского (location), Отель «Де ла Бюльгари» (location)
- [low] с. 49: 1 карт. (653×461); на странице: Гранд-базар (location), Константинополь 1923: Цистерна Базилика (location), Константинополь 1923: Ипподром (location)

### Карнавал безумия (`karnaval-bezumiya-ru`) — 9

**Картинки** (5)

- [high] с. 25: 2 карт. (1644×1308, 1656×1324); без картинки: Грег Джонсон (character)
- [high] с. 66: 1 карт. (1756×2242); без картинки: Девять монолитов (item)
- [medium] с. 4: 1 карт. (1824×2362); на странице: Плакат «Пропала»
- [medium] с. 24: 4 карт. (1644×1308, 1509×1174, 1656×1324, 1508×1173); на странице: Буклет Карнавала Пандемониум
- [medium] с. 89: 1 карт. (2346×1824); на странице: Лес вокруг карнавала (location)

**Контекст** (4)

- [low] `karnaval-bezumiya-ru/character/alisa-lankaster` Алиса Ланкастер — Предложенный сыщик зацепки «Исследователи Мифов»; листа персонажа в книге нет.
- [low] `karnaval-bezumiya-ru/character/dzhordzh-uells` Джордж Уэллс — Предложенный сыщик зацепки «Исследователи Мифов»; листа персонажа в книге нет.
- [low] `karnaval-bezumiya-ru/character/lukas-uebb` Лукас Уэбб — Предложенный сыщик зацепки «Исследователи Мифов»; листа персонажа в книге нет.
- [low] `karnaval-bezumiya-ru/character/zoi-satton` Зои Саттон — Предложенный сыщик зацепки «Исследователи Мифов»; листа персонажа в книге нет.

### Adventures in Mythos London (London 3) (`london-3-mythos-london-en`) — 9

**Тексты** (1)

- [low] с. 84 — с. 96: 13 стр., 3765 слов не цитирует ни одна запись; headings: London; I Appendix U; POW 11; Cultists

**Картинки** (4)

- [high] с. 55: 1 карт. (1325×1203); без картинки: Сесил Боско (character), Клайв Маклаглен (character), Джеймс Юарт (character), Мэри Хеймер (character), Сэмюэл Массон (character)
- [high] с. 59: 2 карт. (1325×1279, 1325×1067); без картинки: Члены толпы (character), Преподобный Миллер (character)
- [high] с. 60: 1 карт. (1325×1442); без картинки: Миссис Эмили Стэнхоуп (character), Преподобный Миллер (character)
- [high] с. 64: 1 карт. (1325×1117); без картинки: Старцы Великого белого пространства (creature)

**Контекст** (4)

- [low] `london-3-mythos-london-en/tome/book-of-dunstan` Книга Дунстана — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Ни потери Рассудка, ни прибавок книга не даёт (incomplete).
- [low] `london-3-mythos-london-en/tome/de-animae-immortalitate` О бессмертии души — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Ни потери Рассудка, ни прибавок книга не даёт (incomplete).
- [low] `london-3-mythos-london-en/tome/liber-de-lumine` Книга света — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Книга даёт только название, автора и даты — ни потери Рассудка, ни прибав
- [low] `london-3-mythos-london-en/tome/philosophy-of-natural-magic` Философия естественной магии — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Ни потери Рассудка, ни прибавок книга не даёт (incomplete).

### Миры Говарда Филлипса Лавкрафта: артефакты и легендарные… (`miry-lavkrafta-artefakty-ru`) — 9

**Тексты** (4)

- [high] с. 106 (физ. 108) — с. 108 (физ. 110): 3 стр., 436 слов не цитирует ни одна запись; headings: Первоисточники; Каркоза; Пнакотикские манускрипты; Земля Мнар
- [low] с. 2 (физ. 4): 1 стр., 149 слов не цитирует ни одна запись; headings: ББК 84 (2Рос-Рус)6; М64; Серия «Самая страшная книга (подарочная)»; Оформление обложки Алексея Провоторова
- [low] с. 5 (физ. 7): 1 стр., 178 слов не цитирует ни одна запись; headings: От авторов
- [low] с. 111 (физ. 113): 1 стр., 214 слов не цитирует ни одна запись; headings: Об авторах; Артем Агеев; Алексей Лотерман; Поклонник Мифов Ктулху, писатель и переводчик-любитель, автор

**Картинки** (5)

- [medium] с. -1 (физ. 1): 1 карт. (1654×2206); страницу не цитирует никто
- [medium] с. 0 (физ. 2): 1 карт. (1246×1658); страницу не цитирует никто
- [medium] с. 121 (физ. 123): 1 карт. (1246×1658); страницу не цитирует никто
- [medium] с. 122 (физ. 124): 1 карт. (1654×2206); страницу не цитирует никто
- [low] с. 119 (физ. 121): 1 карт. (525×446); страницу не цитирует никто

### Террор (`terror-ru`) — 9

**Картинки** (6)

- [medium] с. 1 (физ. 2): 1 карт. (1245×1621); на странице: Террор
- [medium] с. 2 (физ. 3): 1 карт. (1245×1621); на странице: Террор
- [medium] с. 3 (физ. 4): 2 карт. (1245×1621, 1229×1589); на странице: Террор
- [medium] с. 8 (физ. 9): 1 карт. (480×465); без картинки: Эдуард Бергер (character), Рубашов (character)
- [medium] с. 20 (физ. 21): 1 карт. (480×465); без картинки: Виктор Семёнович Червяков (character), Аркадий Лунин (character), Бабуин (метеоритное нечто) (creature), Фотография на болоте (item), Кусок метеорита в свинцовом ящике (item)
- [low] с. 26 (физ. 27): 3 карт. (588×718, 311×413, 457×787); на странице: Материал № 2: метаморфоза в нечто

**Связи** (2)

- [low] `terror-ru/scene/dopros` Допрос — сцена без места; сценарий terror-ru/scenario/terror
- [low] `terror-ru/scene/poiski-chervyakova` Доктор Червяков: поиски — сцена без места; сценарий terror-ru/scenario/terror

**Контекст** (1)

- [low] `terror-ru/item/papka-tolko-dlya-molotova` Папка «Только для Молотова В.М.» — Содержимое папки книга не описывает. Страницы «с. N» — печатные (печатная = физическая − 1).

### Convicts & Cthulhu — Players Version (`convicts-cthulhu-players-en`) — 8

**Тексты** (1)

- [low] с. 1 (физ. 2) — с. 4 (физ. 5): 4 стр., 1309 слов не цитирует ни одна запись; headings: Clear Credit; Table of Contents; Authors' Notes; Geoff Gillan, Brisbane, 2016; near: Введение: колония Новый Южный Уэльс

**Картинки** (7)

- [high] с. 13 (физ. 14): 1 карт. (539×800); без картинки: Лаклан Маккуори (character)
- [medium] с. 6 (физ. 7): 1 карт. (1383×1009); на странице: Введение: колония Новый Южный Уэльс
- [medium] с. 21 (физ. 22): 2 карт. (602×496, 536×1440); на странице: Знахарь или знахарка из аборигенов (каторжная эпоха), Охотник/собиратель из аборигенов (каторжная эпоха), Шаблоны персонажей: профессии колонии
- [medium] с. 40 (физ. 41): 1 карт. (496×300); без картинки: Элизабет Мор Хьюм (character), Джордж Джонстон (character)
- [medium] с. 56 (физ. 57): 1 карт. (1016×1097); на странице: Остров Норфолк
- [low] с. 12 (физ. 13): 1 карт. (539×800); на странице: Джон Макартур, Уильям Блай, Жизнь при ромовой торговле
- [low] с. 35 (физ. 36): 2 карт. (1027×503, 536×910); на странице: Колония Новый Южный Уэльс (окрестности Сиднея) (location)

### Convicts & Cthulhu — Ticket of Leave #08 - Gentlemen Convicts (`convicts-tol-08-en`) — 8

**Картинки** (7)

- [high] с. 10: 1 карт. (1133×643); без картинки: Энни Беддоуз (character), Сарум Гринсли (character), Книга Мифов Гринсли (item)
- [high] с. 13: 1 карт. (544×834); без картинки: Энтони Вудхаус (character), Фрэнсис Уолтон (character), Джордж Барленд (character), Игнейшес Лайл (character), Джон Маккарти (character)
- [high] с. 15: 1 карт. (1164×1493); без картинки: Сарум Гринсли (character), Набросок фермерского дома (item), Долговая расписка на бумаге Мьюра (item)
- [medium] с. 5: 1 карт. (521×495); без картинки: Джон Грант (character)
- [medium] с. 19: 1 карт. (519×334); без картинки: Сарум Гринсли (character), Письмо о Книге Патриарха (item), Костяная книга Патриарха (tome)
- [low] с. 2: 1 карт. (542×545); на странице: Каторжники-джентльмены (organization), Шотландские мученики (organization)
- [low] с. 3: 2 карт. (514×769, 541×608); на странице: Ферма Мьюра (location), Каторжники-джентльмены (organization), Шотландские мученики (organization)

**Контекст** (1)

- [low] `convicts-tol-08-en/tome/bone-book-of-the-patriarch` Костяная книга Патриарха — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая). Характеристик чтения (потеря Рассудка, Мифы Ктулху, время изучения) книга

### Convicts & Cthulhu — Ticket of Leave #09 - Orphan School Horror (`convicts-tol-09-en`) — 8

**Картинки** (7)

- [high] с. 3: 1 карт. (549×1146); без картинки: Элизабет Патерсон (character), Уильям Кент (character)
- [high] с. 6: 1 карт. (1164×1493); без картинки: Энн Хоскингс (character), Энн Сэндилон (character), Элизабет Эдвардс (character), Х. Страуд (character), Генри Перфект (character)
- [high] с. 8: 1 карт. (541×639); без картинки: Элизабет Патерсон (character)
- [high] с. 15: 1 карт. (549×1103); без картинки: Джон Биггелл (character), Маргарет Бойн (character), Мэри Аскер (character)
- [high] с. 17: 1 карт. (1110×738); без картинки: Дневник Клайва Монтроза (item)
- [low] с. 5: 1 карт. (761×336); на странице: Класс сиротской школы (location), Комитет Школы для девочек-сирот (organization)
- [low] с. 21: 1 карт. (381×663); на странице: Ужас сиротской школы, Ужас сиротской школы

**Контекст** (1)

- [low] `convicts-tol-09-en/creature/ur-lloigor` Ур-ллойгор — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая). Характеристик в книге нет; для игры — профиль ллойгора справочника (insta

### Convicts & Cthulhu — Ticket of Leave #10 - The Doom That Came To Five Dock (`convicts-tol-10-en`) — 8

**Картинки** (8)

- [high] с. 4: 2 карт. (318×421, 536×1492); без картинки: Элайза Петти (character), Джордж Фенби (character)
- [high] с. 5: 1 карт. (536×1492); без картинки: Элайза Петти (character), Джордж Фенби (character), Мэтью Туми (character), Макграт (character), Обручальное кольцо Элайзы Петти (item)
- [high] с. 6: 1 карт. (538×1066); без картинки: Мэтью Туми (character), Макграт (character), Три дюжины банок с ромом на пароме (item)
- [high] с. 10: 1 карт. (537×626); без картинки: Мэтью Туми (character), Отродье цикады (creature), Обручальное кольцо Элайзы Петти (item), Три дюжины банок с ромом на пароме (item), Яйца Зстилжемгни (item)
- [high] с. 15: 1 карт. (1133×733); без картинки: Элайза Петти (character), Отродье цикады (creature), Обручальное кольцо Элайзы Петти (item)
- [high] с. 16: 2 карт. (610×588, 585×559); без картинки: Яйца Зстилжемгни (item)
- [medium] с. 2: 1 карт. (542×395); без картинки: Джордж Фенби (character), Мэтью Туми (character)
- [medium] с. 13: 1 карт. (530×521); без картинки: Элайза Петти (character), Джордж Фенби (character), Мэтью Туми (character), Письма шантажистки (item), Обручальное кольцо Элайзы Петти (item)

### Convicts & Cthulhu — Ticket of Leave #11 - The Dispensatory of Doctor Macdead (`convicts-tol-11-en`) — 8

**Картинки** (7)

- [high] с. 5: 1 карт. (536×1492); без картинки: Томас Джеймисон (character), Уильям Балмейн (character)
- [high] с. 7: 1 карт. (538×1077); без картинки: Джеймс Макдед (character)
- [high] с. 9: 2 карт. (501×709, 538×1102); без картинки: Джон Уайли (character), Мэгги Майлз (character)
- [high] с. 15: 1 карт. (538×1005); без картинки: Амелия Лемон (character), Джордж Болл (character), Айзек Джонс (character), Джон Лэнгли (character), Джон Уайли (character)
- [high] с. 16: 1 карт. (536×1492); без картинки: Амелия Лемон (character), Айзек Джонс (character), Джеймс Макдед (character), Джон Лэнгли (character), Мэгги Майлз (character)
- [medium] с. 3: 2 карт. (1028×875, 1196×1531); на странице: Лекарства колониальной эпохи и их применение
- [medium] с. 8: 1 карт. (542×395); без картинки: Джеймс Макдед (character), Мэгги Майлз (character)

**Контекст** (1)

- [low] `convicts-tol-11-en/tome/dispensatory-of-the-damned` «Фармакопея проклятых» — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Эпоха — колониальный Новый Южный Уэльс (в осях — «other»). Числа чтения (

### The Howl of the Chimeras — character sheets (`howl-chimeras-sheets-en`) — 8

**Картинки** (8)

- [medium] с. 3: 2 карт. (454×280, 523×1393); на странице: Артур Уилтшир
- [medium] с. 7: 2 карт. (782×522, 736×1340); на странице: Глэдис Косгроув
- [medium] с. 11: 1 карт. (577×1375); на странице: Джаспер Брамли
- [low] с. 2: 2 карт. (588×392, 445×392); на странице: Артур Уилтшир
- [low] с. 4: 1 карт. (588×392); на странице: Артур Уилтшир
- [low] с. 6: 1 карт. (505×392); на странице: Глэдис Косгроув
- [low] с. 8: 1 карт. (588×378); на странице: Глэдис Косгроув
- [low] с. 12: 1 карт. (588×367); на странице: Джаспер Брамли

### Мифы Хастура. Том 1: Путь в Каркозу (`mify-hastura-ru`) — 8

**Тексты** (2)

- [low] с. 4 (физ. 6): 1 стр., 205 слов не цитирует ни одна запись; headings: ПРЕДИСЛОВИЕ; ОТ ПЕРЕВОДЧИКА; Перевод материалов из этого сборника - МАРСКОИЕ; Данные статьи позволят проникнуться атмосферой мифов; near: Дорога до Хали; Каркоза
- [low] с. 44 (физ. 46): 1 стр., 121 слов не цитирует ни одна запись; headings: ХАСТУРА; ТОМ 1; ПУТЬ В КАРКОЗУ; near: Король в жёлтом; Король в жёлтом (издание 1895 года)

**Связи** (3)

- [low] `mify-hastura-ru/scene/disappearance` Исчезновение — сцена без места; сценарий mify-hastura-ru/scenario/stage-four-carcosa
- [low] `mify-hastura-ru/scene/search` Поиск — сцена без места; сценарий mify-hastura-ru/scenario/stage-four-carcosa
- [low] `mify-hastura-ru/scene/transport` Транспорт — сцена без места; сценарий mify-hastura-ru/scenario/stage-four-carcosa

**Контекст** (3)

- [low] `mify-hastura-ru/creature/night-flyers` Летящие сквозь ночь — Характеристик в книге нет: «используйте любые характеристики существ, которые вы захотите; они могут стать практически чем угодно эквивалентной массы и размера». Фанатский перевод (издание trusted): р
- [low] `mify-hastura-ru/creature/unseen-horse` Незримый Конь — Явление без характеристик и без атак. Фанатский перевод (издание trusted): русский текст — источник, флаг translated не ставится (Р-230, Р-147). Книга — скан: текст по распознаванию, числа и кубы свер
- [low] `mify-hastura-ru/tome/le-roi-en-jaune-1895` Король в жёлтом (издание 1895 года) — Числа чтения (потеря Рассудка, Мифы Ктулху, время изучения) книга не даёт — см. общую запись. Язык не назван (французское заглавие — только название). Другие датировки в сборнике: «напечатана частным 

### Особняки безумия. За закрытыми дверями (`osobnyaki-bezumiya-ru`) — 8

**Тексты** (2)

- [medium] с. 8 (физ. 9) — с. 9 (физ. 10): 2 стр., 681 слов не цитирует ни одна запись; headings: ПРЕЙИСАОВИЕ; НЕМНОГО ИСТОРИИ; Первое издание «Особняков безумия» было опубликова-; Майкла (Шона) Девульфа, «Плантация» Уэсли Мартина,; near: Материал «Корбитт 4»: дневники Корбитта
- [low] с. 220 (физ. 221) — с. 225 (физ. 226): 5 стр., 784 слов не цитирует ни одна запись; headings: Карты; Владения мистера Корбитта; УВИЕрОкОВ) 15, 189; Дом Корбитта

**Связи** (5)

- [low] `osobnyaki-bezumiya-ru/scene/code-letter` Завязка: письмо — сцена без места; сценарий osobnyaki-bezumiya-ru/scenario/code-secret-code
- [low] `osobnyaki-bezumiya-ru/scene/code-meeting-connolly` Знакомство с Коннолли — сцена без места; сценарий osobnyaki-bezumiya-ru/scenario/code-secret-code
- [low] `osobnyaki-bezumiya-ru/scene/code-ordinary-day` Самый обычный день — сцена без места; сценарий osobnyaki-bezumiya-ru/scenario/code-secret-code
- [low] `osobnyaki-bezumiya-ru/scene/crooked-preliminary-research` Предварительное расследование — сцена без места; сценарий osobnyaki-bezumiya-ru/scenario/crooked-manse
- [low] `osobnyaki-bezumiya-ru/scene/memphis-staying-on-track` Как не сбиться со следа — сцена без места; сценарий osobnyaki-bezumiya-ru/scenario/memphis-house-of-memphis

**Контекст** (1)

- [low] `osobnyaki-bezumiya-ru/character/memphis-edith` Эдит — Полного статблока в книге нет: только пункты здоровья (с. 114).

### Эликсир жизни (`eliksir-zhizni-ru`) — 7

**Картинки** (4)

- [high] с. 1 (физ. 2): 2 карт. (2539×397, 2539×391); без картинки: Дэвид Райт (character), Табельный пистолет инспектора Райта (item)
- [high] с. 2 (физ. 3): 1 карт. (2532×385); без картинки: Брейдли Хартсфилд (character), Дэвид Райт (character), Джон Фокс (character), Корделия Хамфри (character), Нил Фокс (character)
- [high] с. 4 (физ. 5): 2 карт. (2539×397, 2539×391); без картинки: Дэвид Райт (character), Дональд Тайлер (character), Джон Фокс (character), Корделия Хамфри (character), Нил Фокс (character)
- [high] с. 7 (физ. 8): 1 карт. (1476×574); без картинки: Джон Фокс (character), Лора Мартин (character), Мэтью Крайтон (character), Мики (character), Мисти Крайтон (character)

**Контекст** (3)

- [low] `eliksir-zhizni-ru/character/dzhon-foks` Джон Фокс — Статблок — с. 10. МОЩ, ПМ и Удачи книга не даёт. Скорость 8 напечатана; по ЛВК 60 и СИЛ 60 больше ТЕЛ 55 — 9, возраст не указан.
- [low] `eliksir-zhizni-ru/tome/kniga-svyashchennika` Книга священника — Книга не даёт потери Рассудка, прибавки Мифов Ктулху, времени изучения и списка заклинаний.
- [low] `eliksir-zhizni-ru/tome/kniga-zaklinaniy-kulta-salema` Книга заклинаний и ритуалов ведьмовского культа Салема — Книга не даёт потери Рассудка, прибавки Мифов Ктулху, времени изучения и списка заклинаний.

### Petersen's Abominations — handouts and maps (`petersens-abominations-handouts-en`) — 7

**Картинки** (7)

- [medium] с. 1: 1 карт. (2592×3376); страницу не цитирует никто
- [medium] с. 3: 2 карт. (688×764, 904×1063); на странице: Материал: отель 2. Похищение солнечного света, Материал: отель 3. Бухгалтерская книга, Материал: отель 4. Ритуальные фразы
- [medium] с. 4: 4 карт. (1588×1860, 2207×2646, 1588×1056, 2207×1490); на странице: Материал: отель 5. Дневник поселенца
- [medium] с. 6: 1 карт. (3104×2205); на странице: Материал: заброшенный корабль 3. Страницы «Саги об Эйрике Рыжем»
- [medium] с. 7: 2 карт. (1412×1776, 1990×2576); на странице: Раздатка «Панацея» 1: буклет «Добро пожаловать в „ЗиМедБио“»
- [medium] с. 8: 3 карт. (1826×1055, 1348×916, 1895×1287); на странице: Раздатка «Панацея» 2: график эксперимента ЗМБ17Б
- [medium] с. 9: 2 карт. (1901×1230, 1600×1005); на странице: Материал: голос 1 — Инфернальный механизм, Материал: голос 2 — Око Ньярлатхотепа

### Туманы острова Сан-Кристобаль (`tumany-san-kristobal-ru`) — 7

**Картинки** (6)

- [high] с. 5 (физ. 6): 1 карт. (692×686); без картинки: Адам Тёрнер (character), Энди Тёрнер (character), Хью Марлоу (character), Уильям Блейк (character), Юджин Хопкинс (character)
- [high] с. 12 (физ. 13): 1 карт. (692×686); без картинки: Адам Тёрнер (character), Энди Тёрнер (character), Хью Марлоу (character), Юджин Хопкинс (character), Нгориеру (creature)
- [medium] с. 2 (физ. 3): 1 карт. (849×1200); на странице: Туманы острова Сан-Кристобаль
- [medium] с. 19 (физ. 20): 1 карт. (1228×1737); на странице: Микки Валентайн, Туманы острова Сан-Кристобаль
- [medium] с. 21 (физ. 22): 1 карт. (1238×1750); на странице: Томас Грин, Туманы острова Сан-Кристобаль
- [medium] с. 23 (физ. 24): 1 карт. (1238×1750); на странице: Мэри Стоун, Туманы острова Сан-Кристобаль

**Контекст** (1)

- [low] `tumany-san-kristobal-ru/creature/kakamora` Какамора — Статблока в книге нет.

### Парк развлечений (`park-razvlecheniy-ru`) — 7

**Контекст** (7)

- [low] `park-razvlecheniy-ru/character/devin-dzhons` Дэвин Джонс — Характеристик в книге нет (только вводная). Связь с маскотом — по хронологии (с. 2: «студент, рабочий»), вывод из текста (Р-41).
- [low] `park-razvlecheniy-ru/character/temmi-dakker` Тэмми Даккер — Характеристик в книге нет (только вводная).
- [low] `park-razvlecheniy-ru/character/tom-dakker` Том Даккер — Характеристик в книге нет (только вводная).
- [low] `park-razvlecheniy-ru/creature/prizrak-sofii-kid` Призрак Софии Кид — Характеристик призрака книга не даёт.
- [low] `park-razvlecheniy-ru/handout/ubiystva-v-parkakh` Данные об убийствах в парках Массачусетса — Книга не печатает текст этой раздатки — в `text` пересказ того, что сказано о других убийствах во вступлении (Р-130).
- [low] `coc:spell:speak-with-the-dead` Общение с мёртвыми — Новое заклинание сценария «Парк развлечений» (русский оригинал, английского названия нет). Книга даёт только название и цену в статблоке Абрахама Перриса; время сотворения, потеря Рассудка и порядок р
- [low] `coc:spell:stupor` Ступор — Новое заклинание сценария «Парк развлечений» (русский оригинал, английского названия нет). Книга даёт только название, длительность и цену в статблоке Абрахама Перриса. Тип «Контроль и разум» и механи

### Beyond the Edge of Darkness (`beyond-the-edge-of-darkness-en`) — 6

**Тексты** (1)

- [low] с. 32 (физ. 36) — с. 33 (физ. 37): 2 стр., 617 слов не цитирует ни одна запись; headings: Appendix A | Acknowledgments; Katy; Thank you for your unwavering love, and; Craig; near: Виктория Блан; Дети Солнечного Диска; Египетский янтарный камень

**Контекст** (5)

- [low] `beyond-the-edge-of-darkness-en/character/imset-aten` Имсет-Атен — Русский текст — по рабочему переводу владельца (2_Обработка/1924 Beyond the Edge of Darkness, Beyond_the_Edge_of_Darkness_Full_RU_v34.html), сверен с английским оригиналом; числа — по английской стран
- [low] `beyond-the-edge-of-darkness-en/creature/sun-husk` Солнечная оболочка — Русский текст — по рабочему переводу владельца (2_Обработка/1924 Beyond the Edge of Darkness, Beyond_the_Edge_of_Darkness_Full_RU_v34.html), сверен с английским оригиналом; числа — по английской стран
- [low] `beyond-the-edge-of-darkness-en/location/amoun-lounge` «Амун-лаунж» — Русский текст — наш перевод с английского оригинала: у владельца этой части нет. Упомянут только в раздатке; описания в книге нет.
- [low] `beyond-the-edge-of-darkness-en/location/lotus-pavilion` «Лотосовый павильон» — Русский текст — наш перевод с английского оригинала: у владельца этой части нет. Упомянут только в раздатке; описания в книге нет.
- [low] `beyond-the-edge-of-darkness-en/tome/handwritten-grimoire` Рукописный гримуар («Чёрная Коза») — Русский текст — по рабочему переводу владельца (2_Обработка/1924 Beyond the Edge of Darkness, Beyond_the_Edge_of_Darkness_Full_RU_v34.html), сверен с английским оригиналом; числа — по английской стран

### Convicts & Cthulhu — Ticket of Leave #5 - The Damned & The Degenerate (`convicts-tol-05-en`) — 6

**Картинки** (6)

- [high] с. 6: 1 карт. (575×1444); без картинки: Нанбарри (character)
- [high] с. 8: 1 карт. (575×1363); без картинки: Генри Фултон (character)
- [high] с. 9: 1 карт. (575×1363); без картинки: Маргарет Кэтчпол (character)
- [high] с. 18: 1 карт. (571×1107); без картинки: Ричард Джонс (character)
- [medium] с. 23: 1 карт. (2550×3300); на странице: Азартные игры, Навыки каторжной эпохи
- [medium] с. 24: 1 карт. (2550×3300); на странице: Навыки каторжной эпохи

### Кошмары цифровой эпохи: материалы игроков (`digital-nightmares-handouts-ru`) — 6

**Картинки** (6)

- [medium] с. 2: 1 карт. (951×735); на странице: Материал: отель 1. План отеля «Семь звёзд»
- [medium] с. 4: 4 карт. (1408×1684, 1051×1261, 1408×908, 1051×680); на странице: Материал: отель 5. Дневник поселенца
- [medium] с. 6: 1 карт. (1521×1081); на странице: Материал: заброшенный корабль 3. Страницы «Саги об Эйрике Рыжем»
- [medium] с. 7: 2 карт. (1334×1713, 969×1254); на странице: Раздатка «Панацея» 1: буклет «Добро пожаловать в „ЗиМедБио“»
- [medium] с. 8: 3 карт. (910×526, 1332×909, 969×653); на странице: Раздатка «Панацея» 2: график эксперимента ЗМБ17Б
- [low] с. 3: 2 карт. (656×809, 461×578); на странице: Материал: отель 2. Похищение солнечного света, Материал: отель 3. Бухгалтерская книга, Материал: отель 4. Ритуальные фразы

### Horror on the Orient Express, Book I: Campaign Book (англ., 7e) (`hotoe-book-1-en`) — 6

**Тексты** (2)

- [low] с. 8 (физ. 10): 1 стр., 380 слов не цитирует ни одна запись; headings: Chaosium Thanks; near: Багажные наклейки; Лист-вырезка: Симулякр Седефкара и Мимс Сахис; Паспорт США
- [low] с. 73 (физ. 75) — с. 74 (физ. 76): 2 стр., 1110 слов не цитирует ни одна запись; headings: Index of Significant & Useful Entries; Compagnie Franco-Roumaine; Book 1; Scroll (see Sedefkar Scroll); near: Вагон-ресторан; Вагон-собор; План: вагон-ресторан и вагон-собор

**Картинки** (4)

- [medium] с. -1 (физ. 1): 1 карт. (1224×1585); страницу не цитирует никто
- [medium] с. 0 (физ. 2): 1 карт. (1275×1650); страницу не цитирует никто
- [medium] с. 75 (физ. 77): 1 карт. (1275×1650); страницу не цитирует никто
- [medium] с. 76 (физ. 78): 1 карт. (1225×1585); страницу не цитирует никто

### Horror on the Orient Express, Book V: Strangers on the Train (англ., 7e) (`hotoe-book-5-en`) — 6

**Картинки** (6)

- [medium] с. 91 (физ. 93): 1 карт. (1275×1650); страницу не цитирует никто
- [medium] с. 92 (физ. 94): 1 карт. (1225×1585); страницу не цитирует никто
- [low] с. 3 (физ. 5): 5 карт. (434×415, 433×415, 362×484, 506×346…); на странице: Знаменитости на борту, орден Почётного легиона, Знаменитости на борту
- [low] с. 4 (физ. 6): 1 карт. (478×346); на странице: Знаменитости на борту
- [low] с. 65 (физ. 67): 2 карт. (409×415, 546×346); на странице: Профессор Альфонс Моретти, Бретт Боузман, Брайан Тхао Ворра
- [low] с. 66 (физ. 68): 1 карт. (478×346); страницу не цитирует никто

### Когда зло побеждает (`kogda-zlo-pobezhdaet-ru`) — 6

**Картинки** (4)

- [high] с. 3: 1 карт. (2000×957); без картинки: Джамал Оливер (character)
- [high] с. 6: 1 карт. (2000×957); без картинки: Кларис Макнотон (character)
- [high] с. 9: 1 карт. (2000×957); без картинки: Алтея Пинто (character)
- [high] с. 12: 1 карт. (2000×957); без картинки: Томас Базилински (character)

**Контекст** (2)

- [low] `kogda-zlo-pobezhdaet-ru/character/kultisty` Культисты — Групповой профиль без статблока: чисел книга не даёт; оружие — кухонные ножи (для игры подойдёт нож из справочника, вывод из текста, Р-41). Имена придуманы (Р-151).
- [low] `kogda-zlo-pobezhdaet-ru/creature/avatar-v-tele-melindy` Аватар Ньярлатхотепа в теле Мелинды — Статблока книга не даёт — только описание способностей; числа Хранитель задаёт сам.

### Маленький клуб ужасов (`malenkiy-klub-uzhasov-ru`) — 6

**Картинки** (6)

- [high] с. 3: 2 карт. (2953×602, 2953×301); без картинки: Эван Росс (character), Стивен Смозерс (character), Тайлер Брукс (character)
- [high] с. 4: 1 карт. (626×1399); без картинки: Алан Смозерс (character), Стивен Смозерс (character), Обломки костей в чёрной слизи (item)
- [high] с. 6: 4 карт. (2444×380, 2444×382, 1158×539, 976×1034); без картинки: Алан Смозерс (character), Джеймс Мэдисон (character), Мисс Хейз (character), Стивен Смозерс (character), Надписи красным мелом на стенах Клуба (handout)
- [high] с. 8: 2 карт. (2444×380, 2444×382); без картинки: Стивен Смозерс (character), Красные белки (creature)
- [high] с. 13: 5 карт. (2132×471, 2132×469, 2105×946, 2105×944…); без картинки: Эван Росс (character), Гейл Лайнхэм (character), Коди Беннет (character), Райан Каллахан (character), Сэмюэл Лайнхэм (character)
- [medium] с. 2: 1 карт. (1476×452); страницу не цитирует никто

### Наедине с приливом: правила (`naedine-s-prilivom-rules-ru`) — 6

**Тексты** (1)

- [low] с. 2: 1 стр., 393 слов не цитирует ни одна запись; headings: Автор; АВТОРЫ; Николас Джонсон; Редактирование и доработка

**Картинки** (5)

- [medium] с. 1: 1 карт. (1660×2156); страницу не цитирует никто
- [medium] с. 3: 1 карт. (1307×950); страницу не цитирует никто
- [medium] с. 5: 2 карт. (716×900, 632×827); на странице: Наедине с приливом
- [medium] с. 7: 1 карт. (1350×950); на странице: Наедине с приливом
- [medium] с. 8: 2 карт. (704×888, 633×827); страницу не цитирует никто

### Shimmering Sea (`shimmering-sea-en`) — 6

**Контекст** (6)

- [low] `shimmering-sea-en/character/alejandro-estrada` Алехандро Эстрада — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 1; обложка без номера). Статблока нет: книга даёт готовым сыщикам только 
- [low] `shimmering-sea-en/character/blaine-dubois` Блейн Дюбуа — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 1; обложка без номера). Статблока нет: книга даёт готовым сыщикам только 
- [low] `shimmering-sea-en/character/jillian-morris` Джиллиан Моррис — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 1; обложка без номера). Статблока нет: книга даёт готовым сыщикам только 
- [low] `shimmering-sea-en/character/marilyn-chan` Мэрилин Чан — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 1; обложка без номера). Статблока нет: книга даёт готовым сыщикам только 
- [low] `shimmering-sea-en/character/sheena-brock` Шина Брок — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 1; обложка без номера). Статблока нет: книга даёт готовым сыщикам только 
- [low] `shimmering-sea-en/character/wesley-forsyth` Уэсли Форсайт — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 1; обложка без номера). Статблока нет: книга даёт готовым сыщикам только 

### Безымянный туман (`bezymyannyy-tuman-ru`) — 5

**Картинки** (3)

- [high] с. 2: 1 карт. (769×1010); без картинки: Богдан Залевский (character), Дуэйн Шерман (character), Генри Пирс (character), Конрад Марш (character), Линда Марш (character)
- [high] с. 7: 1 карт. (773×398); без картинки: Туманное отродье (creature)
- [medium] с. 6: 1 карт. (773×298); без картинки: Дуэйн Шерман (character), Генри Пирс (character), Охрана Генри Пирса (character), Полицейский (character), Томас Флэнаган (character)

**Контекст** (2)

- [low] `bezymyannyy-tuman-ru/creature/bezymyannyy-tuman` Безымянный Туман — Статблока и потери Рассудка за встречу книга не даёт: божество проявляется только туманом Рене. Божество придумано для сценария; с «Безымянной мглой» (Nameless Mist) мифов Лавкрафта — Лумли книга его 
- [low] `bezymyannyy-tuman-ru/tome/kniga-s-simvolom-valknut` Книга культа с символом «Валькнут» — Потеря Рассудка 1/1d6 — за прикосновение (галлюцинация), а не за чтение; прибавки Мифов Ктулху, времени изучения и заклинаний книга не даёт. Название записи — по описанию книги (у неё нет имени).

### Новая жизнь (`novaya-zhizn-ru`) — 5

**Тексты** (1)

- [low] с. 26: 1 стр., 151 слов не цитирует ни одна запись; near: Эрик Диггори

**Картинки** (1)

- [high] с. 24: 1 карт. (2481×3300); без картинки: Шарлотта Эдингтон (character)

**Контекст** (3)

- [low] `coc:spell:banishment-of-yde-etad-krampus` Изгнание Йде Итад (ритуал Крампуса) — Вариант «Изгнания Йде Итад» из сценария «Новая жизнь» (русский оригинал): книга прямо называет ритуал Крампуса видоизменённым заклинанием «Книги хранителя», но цены, времени и порядка сотворения не пе
- [low] `coc:spell:stop-time` Остановка времени — Новое заклинание сценария «Новая жизнь» (русский оригинал, английского названия нет). Книга даёт только цену и действие одной фразой в статблоке Крампуса. Тип «Врата и путешествия» (заклинания времени
- [low] `coc:spell:telekinesis` Телекинез — Новое заклинание сценария «Новая жизнь» (русский оригинал, английского названия нет). Книга даёт только цену и действие одной фразой в статблоке Крампуса — остальное не напечатано. Тип «Природа и стих

### Рождественская вечеринка (`rozhdestvenskaya-vecherinka-ru`) — 5

**Картинки** (4)

- [high] с. 3: 3 карт. (1537×1129, 1268×996, 254×571); без картинки: Оливер Баренфельд (character), Поддельные результаты обследования (item)
- [high] с. 7: 1 карт. (1322×2009); без картинки: Анна Стоун (character), Джо Ландри (character), Маргарет Питчфорд (character), Мейбл Тибодо (character), Дневник Артура Стоуна (item)
- [high] с. 12: 2 карт. (293×775, 1376×1322); без картинки: Марк (character), Ральф Хэндж (character), Сара (character), «Генерал Кусака» и другие зомби («Рождественская вечеринка») (creature), Ящики ИГРЫ (item)
- [high] с. 13: 1 карт. (457×1745); без картинки: Дональд Бонс (character), Дневник Артура Стоуна (item)

**Контекст** (1)

- [low] `coc:spell:teleportatsiya` Телепортация — Заклинание Нинхурсаг из сценария «Рождественская вечеринка» (официальное русское издание, скан без текстового слоя; сверено по изображению страницы; номеров страниц в книге нет — «с. N» — физическая с

### Spark of Life (`spark-of-life-en`) — 5

**Картинки** (3)

- [medium] с. 13 (физ. 15): 1 карт. (1275×1650); на странице: Дэвид Миллер
- [medium] с. 15 (физ. 17): 1 карт. (1275×1650); на странице: Рут Пизли
- [medium] с. 17 (физ. 19): 1 карт. (1275×1650); на странице: Виктория Чанг

**Контекст** (2)

- [low] `spark-of-life-en/character/billy-brown` Билли Браун — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 2; обложка, выходные данные, оглавление, листы сыщиков и последняя страни
- [low] `spark-of-life-en/character/ifc-clerks` Клерки Совета братств — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 2; обложка, выходные данные, оглавление, листы сыщиков и последняя страни

### Тень над Провиденсом (`ten-nad-providensom-ru`) — 5

**Картинки** (5)

- [high] с. 3 (физ. 4): 1 карт. (1280×1655); без картинки: Кейтлин Бронсон (character), Джеймс Маклафлин (character), Ибнхотеп (creature), Табличка к канопе Ибнхотепа (item), Экспонаты выставки «Царство пламени» (item)
- [medium] с. 0 (физ. 1): 1 карт. (1280×1655); на странице: Тень над Провиденсом
- [medium] с. 1 (физ. 2): 1 карт. (1296×1688); страницу не цитирует никто
- [medium] с. 2 (физ. 3): 1 карт. (1296×1688); на странице: Тень над Провиденсом
- [medium] с. 36 (физ. 37): 1 карт. (1275×1650); на странице: Подвальный этаж (location), Отель «Милтон» (location)

### A Time to Harvest — Month 2 (`time-to-harvest-2-en`) — 5

**Картинки** (5)

- [high] с. 19: 2 карт. (1039×959, 1039×444); без картинки: Джетро Кратчетт (character), Оуэн Перри (character), Эмельда Кратчетт (character)
- [medium] с. 16: 1 карт. (596×435); без картинки: Лу Энн Кларк (character), Сэм Флэнаган (character), Сэмюэл Кларк (character), Саймон Кларк (character), Дневник Дафны Девайн (item)
- [medium] с. 36: 1 карт. (976×1411); на странице: Время жатвы, эпизод 2: Назад в Аркхэм, назад в университет
- [medium] с. 46: 1 карт. (976×1411); на странице: Время жатвы, эпизод 2: Назад в Аркхэм, назад в университет
- [low] с. 15: 1 карт. (435×447); на странице: Раздатка «Жатва» 9: письмо Лирмонта мистеру Абеларду

### МТС Харьков 37 (`mts-kharkov-37-ru`) — 5

**Связи** (5)

- [low] `mts-kharkov-37-ru/scene/chtenie-dokumentov` Чтение документов — сцена без места; сценарий mts-kharkov-37-ru/scenario/mts-kharkov-37
- [low] `mts-kharkov-37-ru/scene/eksperimenty` Эксперименты — сцена без места; сценарий mts-kharkov-37-ru/scenario/mts-kharkov-37
- [low] `mts-kharkov-37-ru/scene/radiatsiya` Недопустимая дезинформация: радиация — сцена без места; сценарий mts-kharkov-37-ru/scenario/mts-kharkov-37
- [low] `mts-kharkov-37-ru/scene/tungusskiy-meteorit` Допустимая дезинформация: Тунгусский метеорит — сцена без места; сценарий mts-kharkov-37-ru/scenario/mts-kharkov-37
- [low] `mts-kharkov-37-ru/scene/vzaimodeystvie-s-tsvetom` Взаимодействие с Цветом — сцена без места; сценарий mts-kharkov-37-ru/scenario/mts-kharkov-37

### Convicts & Cthulhu — Ticket of Leave #7 - Seams of Peril (`convicts-tol-07-en`) — 4

**Картинки** (4)

- [high] с. 7: 1 карт. (549×772); без картинки: Гурангач (creature)
- [high] с. 8: 1 карт. (1063×1101); без картинки: Корнелиус Фаддин (character), Фрэнсис Барралье (character)
- [high] с. 9: 1 карт. (549×662); без картинки: Корнелиус Фаддин (character), Мерцание внутри (creature)
- [high] с. 12: 1 карт. (563×1456); без картинки: Корнелиус Фаддин (character), Фрэнсис Барралье (character), Баньип омута Гурангача (creature), Мерцание внутри (creature)

### Horror on the Orient Express: 1923 Calendar (англ., 7e) (`hotoe-calendar-1923-en`) — 4

**Картинки** (4)

- [medium] с. 1: 1 карт. (2550×3225); на странице: Календарь на 1923 год
- [medium] с. 2: 1 карт. (2550×3216); на странице: Календарь на 1923 год
- [medium] с. 3: 1 карт. (2550×3221); на странице: Календарь на 1923 год
- [medium] с. 4: 1 карт. (2550×3212); на странице: Календарь на 1923 год

### The Howl of the Chimeras (`howl-of-the-chimeras-en`) — 4

**Картинки** (3)

- [high] с. 52 (физ. 53): 4 карт. (524×608, 396×520, 592×616, 500×533); без картинки: Счета и книги гостей Дава (item)
- [medium] с. 33 (физ. 34): 1 карт. (465×597); без картинки: Счастливый пенни Джаспера (item)
- [medium] с. 166 (физ. 167): 1 карт. (557×532); без картинки: Трость-шпага лорда Дьюара (item)

**Контекст** (1)

- [low] `howl-of-the-chimeras-en/creature/black-snake` Огромная чёрная змея — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 1). Книга даёт только Ближний бой, Уклонение, ПЗ, число атак и урон (с. 1

### Погасший маяк (`lightless-beacon-ru`) — 4

**Тексты** (1)

- [low] с. 2 (физ. 3): 1 стр., 241 слов не цитирует ни одна запись; headings: ТИТРЫ; Текст; Ли Карр и Линн Харди; Редактура; near: Погасший маяк

**Картинки** (3)

- [high] с. 16 (физ. 17): 2 карт. (2039×886, 2039×884); без картинки: Анна Тилтон (character)
- [high] с. 17 (физ. 18): 2 карт. (1956×1064, 1956×528); без картинки: Джордж Кэссиди (character), Майкл Тёрнер (character), Сэмюэль Смит (character), Радиоприёмник маяка (item)
- [high] с. 18 (физ. 19): 1 карт. (2358×408); без картинки: Джордж Кэссиди (character), Майкл Тёрнер (character), Сэмюэль Смит (character), Журнал технических проверок маяка (item), Радиоприёмник маяка (item)

### Наедине с приливом (Alone Against the Tide) (`naedine-s-prilivom-ru`) — 4

**Картинки** (2)

- [high] с. 9: 2 карт. (536×652, 456×596); без картинки: Лэнс Сэнфорд (character), Уильям Харрис (character), Жители и гости Эсбери (character)
- [medium] с. 6: 3 карт. (1245×1621, 548×660, 456×596); на странице: Наедине с приливом

**Контекст** (2)

- [low] `naedine-s-prilivom-ru/creature/bokrug` Бокруг — Статблока в книге нет. Общей записи Бокруга в базе нет — кандидат в общую запись (предложение в proposals-tide.json). Картинка — рисунок с обложки (с. 88).
- [low] `coc:creature:beings-of-ib` Существа Иба — Статблока в книге нет. Общей записи существ Иба в базе нет — кандидат в общую запись (предложение). Название — по тексту цилиндров (абз. 204) и подписи к иллюстрации «Существо Иба» (с. 73).

### Наедине с Хэллоуином (Alone on Halloween) (`naedine-s-hellouinom-ru`) — 4

**Контекст** (4)

- [low] `naedine-s-hellouinom-ru/creature/gorgulya` Ожившая горгулья бильярдной — характеристики даны в тексте абзаца; без английского названия
- [low] `naedine-s-hellouinom-ru/creature/krysolyudy` Крысолюды (туннели особняка) — среднее МОЩ и ЛВК напечатано как «52-53»; ИНТ, БкУ и Комплекция в статблоке не даны
- [low] `naedine-s-hellouinom-ru/creature/rastenie-mukholovka` Растение-мухоловка старой оранжереи — ПЗ и прочие характеристики в книге не даны
- [low] `naedine-s-hellouinom-ru/tome/kniga-iz-pentagrammy` Книга из пентаграммы в башне — название дано по месту, книга безымянная

### Сны о Японии (Эра Ктулху 6) (`sny-o-yaponii-ru`) — 4

**Связи** (3)

- [low] `sny-o-yaponii-ru/scene/dreams` Сны о лесе — сцена без места; сценарий sny-o-yaponii-ru/scenario/sny-o-yaponii
- [low] `sny-o-yaponii-ru/scene/researching-aokigahara` Исследуя Аокигахару — сцена без места; сценарий sny-o-yaponii-ru/scenario/sny-o-yaponii
- [low] `sny-o-yaponii-ru/scene/taint-aftermath` Порча: исчезновения знакомых — сцена без места; сценарий sny-o-yaponii-ru/scenario/sny-o-yaponii

**Контекст** (1)

- [low] `sny-o-yaponii-ru/item/maria-postcard` Открытка Марии Сицилии — Текста открытки в книге нет.

### Treasure for the Watcher (`treasure-for-the-watcher-en`) — 4

**Контекст** (4)

- [low] `treasure-for-the-watcher-en/creature/the-watcher` Страж (Даритель в озере) — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической, обложка без номера). Уникальное существо сценария; вид — общий «Звёздное о
- [low] `treasure-for-the-watcher-en/item/church-altar-book` Книга на алтаре церкви — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической, обложка без номера). Свойств книги сценарий не даёт.
- [low] `treasure-for-the-watcher-en/item/fossilised-pearl` Окаменевшая жемчужина — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической, обложка без номера). Мэр Гранд-Форкса не назван по имени; записи персонажа
- [low] `treasure-for-the-watcher-en/location/maddock` Мэддок — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической, обложка без номера). Подпись карты без текста в книге (Р-206).

### Convicts & Cthulhu — Ticket of Leave #6 - Night of the Convict Dead (`convicts-tol-06-en`) — 3

**Картинки** (3)

- [high] с. 7: 1 карт. (1058×368); без картинки: Барт «Люцифер» Джонс (character), Полоска просмолённой ткани (item)
- [high] с. 13: 1 карт. (563×1480); без картинки: Барт «Люцифер» Джонс (character), Джонатан Стич (character), Чёрный человек с рогами (creature), Татуировки Люцифера (item)
- [medium] с. 11: 1 карт. (1158×1531); на странице: Осложнения (scene)

### Curious Characters Deck (`curious-characters-deck-en`) — 3

**Тексты** (2)

- [low] с. 1: 1 стр., 185 слов не цитирует ни одна запись; headings: D ia m ond, Fla SIZ 45; Lilly “W; LSilTR; STR 5A0PP 85 yINward” D B 0; near: «Бинго» Марш
- [low] с. 26: 1 стр., 124 слов не цитирует ни одна запись; headings: Credits; Curious Character Deck public domain photo-; The reproduction of material from within this; Follow Chaosium on Twitter @Chaosium_Inc; near: Зебеди Сильвер; Уилберфорс Понсенби-Холл

**Картинки** (1)

- [low] с. 1: 3 карт. (397×668, 275×475, 398×668); страницу не цитирует никто

### The Cursed Idol of Manco Capác (`cursed-idol-of-manco-capac-en`) — 3

**Тексты** (1)

- [low] с. 50: 1 стр., 232 слов не цитирует ни одна запись; headings: Once Upon… a highly captivating storybook roleplaying; ONCE UPON…; SENTIENCE; Tale

**Картинки** (2)

- [high] с. 19: 2 карт. (1696×2048, 616×707); без картинки: Нико «Ник» Романо (character)
- [high] с. 31: 1 карт. (1799×2048); без картинки: Амулет защиты (item), Метеоритная оболочка идола (item)

### Grand Grimoire of Cthulhu Mythos Magic (`grand-grimoire-en`) — 3

**Тексты** (3)

- [low] с. 3: 1 стр., 432 слов не цитирует ни одна запись; headings: Developed, Revised, and Written by; CREDITS; Mike Mason with Matthew Sanderson; Cover Art
- [low] с. 6: 1 стр., 456 слов не цитирует ни одна запись; headings: INTRODUCTION; Mike Mason, 2016
- [low] с. 195 — с. 202: 8 стр., 1605 слов не цитирует ни одна запись; headings: INDEX; Bind Deep One����������������������22, 42; Activation ���������������� 24, 26, 30, 149; Awful Doom of Cerrit������������23, 34; near: Зимотизм

### The Innsmouth Terror (`innsmouth-terror-en`) — 3

**Тексты** (1)

- [low] с. -1 (физ. 3): 1 стр., 164 слов не цитирует ни одна запись; headings: Written by; John Hedge, with The Playhouse Staff; Editing; Matt ‘Doc’ Tracey; near: Ужас в Иннсмуте

**Картинки** (2)

- [high] с. 15 (физ. 19): 1 карт. (1379×1268); без картинки: Статья о пожаре в театре (item)
- [medium] с. 10 (физ. 14): 3 карт. (1436×1838, 500×688, 929×257); на странице: Раздатка 1-a: письмо (внутреннее)

### Наедине с тьмой: раздатка (`naedine-s-tmoy-handouts-ru`) — 3

**Картинки** (3)

- [medium] с. 1: 4 карт. (6210×4050, 484×1784, 436×1605, 2550×3300); на странице: Головоломка с пирамидой
- [medium] с. 2: 2 карт. (3129×4022, 2550×3300); страницу не цитирует никто
- [medium] с. 3: 4 карт. (3129×4022, 484×1784, 436×1605, 2550×3300); на странице: Головоломка с пирамидой

### Наедине с тьмой: готовые персонажи (`naedine-s-tmoy-pregens-ru`) — 3

**Тексты** (1)

- [low] с. 5: 1 стр., 122 слов не цитирует ни одна запись; headings: Имя; Игрок; Идея; Род занятий; near: Девон Уилсон

**Картинки** (2)

- [medium] с. 5: 1 карт. (2540×3278); страницу не цитирует никто
- [medium] с. 6: 1 карт. (2540×3278); страницу не цитирует никто

### Nameless Horrors (`nameless-horrors-en`) — 3

**Тексты** (1)

- [low] с. 217 (физ. 219) — с. 220 (физ. 222): 4 стр., 1173 слов не цитирует ни одна запись; headings: Nameless Horrors; Expanded Contents; Author Biographies; Scott Dorward; near: Дария Ноуленд

**Контекст** (2)

- [low] `nameless-horrors-en/character/david-otera` Дэвид Отера — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 2). Сценарий «Пространство между» (The Space Between, Скотт Дорвард) из с
- [low] `nameless-horrors-en/tome/evocations-du-dieu-interieur` Évocations du Dieu intérieur — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая − 2). Сценарий «A Message of Art» (с. 43–79). Потеря Рассудка и прибавка к 

### Pax Cthuliana (`pax-cthuliana-ru`) — 3

**Тексты** (1)

- [medium] с. 69: 1 стр., 795 слов не цитирует ни одна запись; headings: Bryce Undy; Rajaat; Eric Dodd; Jonathan Westhaven; near: Pax Cthuliana; Бенедикт Саймон; Виньяр Гронстоэль

**Контекст** (2)

- [low] `coc:spell:proritsanie-pax-cthuliana` Прорицание — Заклинание Меган Шнайдер из системно-нейтрального сценария «Pax Cthuliana» (сверено по изображениям страниц): книга не даёт чисел стоимости и времени сотворения. Тип «Познание» и механика «ритуал» (об
- [low] `coc:spell:vosstanovlenie-sigila` Восстановление Сигила — Ритуал из системно-нейтрального сценария «Pax Cthuliana» (сверено по изображениям страниц): книга не называет заклинание и не даёт чисел стоимости и времени. Название «Восстановление Сигила» придумано

### A Time to Harvest — Month 1 (`time-to-harvest-1-en`) — 3

**Картинки** (3)

- [high] с. 26 (физ. 28): 2 карт. (566×766, 720×521); без картинки: Джон Каттер (character), Ричард Уэнделл (character), Ночная фотоэмульсия Уэнделла (item)
- [high] с. 33 (физ. 35): 3 карт. (723×449, 290×1046, 723×450); без картинки: Эмили Брейтуэйт (character), Джеймс «Джимми» Маклиран (character), Сара Маклиран (character)
- [medium] с. 37 (физ. 39): 1 карт. (464×564); без картинки: Кларисса Тёрбер (character), Джейсон Трент (character)

### The Year of the Goat (Miskatonic Repository anthology) (`year-of-the-goat-en`) — 3

**Тексты** (1)

- [low] с. 7 — с. 8: 2 стр., 344 слов не цитирует ни одна запись; headings: TABLE OF CONTENTS; near: Год Козы; Предисловие к «Году Козы»; Предупреждения о содержании («Год Козы»)

**Контекст** (2)

- [low] `year-of-the-goat-en/creature/oaken-guardians` Ходячие деревья курорта — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической, смещение 0 проверено по изображениям с. 47, 61, 62). Название записи — наш
- [low] `year-of-the-goat-en/tome/book-of-standing-stones` Книга стоячих камней — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Сценарий «Nos Galan Gaeaf» (Lydia Malings), Южный Уэльс, 31 октября — 1 н

### Gothic by Gaslight (`gothic-by-gaslight-en`) — 3

**Контекст** (3)

- [low] `gothic-by-gaslight-en/creature/experimented-upon-animals` Подопытные животные доктора Лавенцы — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Статблоков у этих животных в книге нет.
- [low] `gothic-by-gaslight-en/tome/agonies-and-deliriums` Агонии и бред — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической; обложка, выходные данные и оглавление (физ. 1–3) и полностраничная раздатк
- [low] `gothic-by-gaslight-en/tome/inima-fericita` Счастливое сердце — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Прибавок к Мифам Ктулху, времени изучения и списка заклинаний книга не да

### Vernissage (`vernissage-en`) — 3

**Контекст** (3)

- [low] `vernissage-en/item/zajdler-notes` Записи Зайдлера — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги. На страницах книги номеров нет: в sources печатная страница null, физическая страница совпадает с номерами
- [low] `vernissage-en/tome/power-of-gemstones` Сила самоцветов. Трактат о сверхъестественных свойствах редких минералов — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги. На страницах книги номеров нет: в sources печатная страница null, физическая страница совпадает с номерами
- [low] `vernissage-en/tome/power-of-ritual` Сила ритуала. Забытые магические практики — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги. На страницах книги номеров нет: в sources печатная страница null, физическая страница совпадает с номерами

### Двери во тьму: готовые персонажи (`dveri-vo-tmu-pregens-ru`) — 2

**Тексты** (1)

- [low] с. 1: 1 стр., 127 слов не цитирует ни одна запись; headings: ПЯТЬ СЦЕНАРИЕВ; ДЛЯ НАЧИНАЮЩИХ ХРАНИТЕЛЕЙ; ГОТОВЫЕ СЫЩИК И; near: Стэнли Эйс

**Картинки** (1)

- [medium] с. 1: 2 карт. (595×808, 1781×536); страницу не цитирует никто

### Экспонат новая жизнь (`eksponat-novaya-zhizn-ru`) — 2

**Картинки** (2)

- [high] с. 14: 2 карт. (2134×1195, 600×953); без картинки: Анастасия Калин (character), Арси Клодермайт (character)
- [medium] с. 20: 1 карт. (2484×3234); страницу не цитирует никто

### Horror on the Orient Express: US Passport (англ., 7e) (`hotoe-us-passport-en`) — 2

**Картинки** (2)

- [medium] с. 1: 1 карт. (2550×3208); на странице: Паспорт США
- [medium] с. 2: 1 карт. (2550×3208); на странице: Паспорт США

### Наедине с помехами: Чарли (лист персонажа) (`naedine-s-pomekhami-pregens-2-ru`) — 2

**Картинки** (2)

- [medium] с. 1: 3 карт. (1229×653, 440×441, 454×550); на странице: Чарли
- [low] с. 2: 1 карт. (733×791); на странице: Чарли

### Наедине с тьмой: календарь (`naedine-s-tmoy-calendar-ru`) — 2

**Картинки** (2)

- [medium] с. 1: 2 карт. (6210×4050, 2550×3300); на странице: Календарь 1931 года
- [medium] с. 2: 4 карт. (6210×4050, 484×1784, 436×1605, 2550×3300); на странице: Календарь 1931 года

### Necropolis (англ.) (`necropolis-en`) — 2

**Картинки** (2)

- [high] с. 22 (физ. 11): 2 карт. (902×1143, 902×1176); без картинки: Доктор Джеральд Саттон (character), Нанятые рабочие (character), Саша Карнер (character), Динамит Карнера (item)
- [medium] с. 13 (физ. 2): 1 карт. (902×1174); на странице: Луксор (location), Окрестности Луксора (location), Долина царей (location)

### Ничего кроме ветра (`nichego-krome-vetra-ru`) — 2

**Картинки** (2)

- [medium] с. -3 (физ. 1): 1 карт. (1429×1883); на странице: Ничего, кроме ветра
- [medium] с. -2 (физ. 2): 1 карт. (1414×2000); страницу не цитирует никто

### Petersen's Abominations — pre-generated investigators (`petersens-abominations-pregens-en`) — 2

**Картинки** (2)

- [medium] с. 1: 1 карт. (2592×3376); страницу не цитирует никто
- [medium] с. 9: 1 карт. (822×1105); на странице: Айзек Клейн

### Три кошмарных вечера (No Time to Scream) (`tri-koshmarnykh-vechera-ru`) — 2

**Тексты** (1)

- [low] с. 103 (физ. 104) — с. 104 (физ. 105): 2 стр., 578 слов не цитирует ни одна запись; headings: ПРИЛОЖЕНИЕ; Б АВТОРЫ; Брайан Холланд; Бриджетт Джеффрис; near: Рисунки Мисси

**Контекст** (1)

- [low] `tri-koshmarnykh-vechera-ru/location/glow-ferma-3-pristroyka` Пристройка — Есть только строка ключа карты (Р-206).

### The Transmigration of the Emerald Lama (`emerald-lama-en`) — 2

**Контекст** (2)

- [low] `emerald-lama-en/creature/emerald-lama` Изумрудный лама — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая). Статблока в книге нет (ссылка на «Secrets of Japan», с. 252–254). Аватар 
- [low] `emerald-lama-en/creature/neko-mata` Нэкомата — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физическая). Статблока в книге нет: для боя книга отсылает к бакэнэко («Secrets of Jap

### Лечебница (`lechebnitsa-ru`) — 2

**Связи** (1)

- [low] `lechebnitsa-ru/scene/put-na-ostrov` Путь на остров — сцена без места; сценарий lechebnitsa-ru/scenario/lechebnitsa

**Контекст** (1)

- [low] `lechebnitsa-ru/tome/manuskript-kastro` Манускрипт Кастро — Потери Рассудка, прибавки к Мифам и заклинаний книга не даёт.

### Стартовый набор: Наедине с пламенем (простая версия) (`naedine-s-plamenem-ru`) — 2

**Контекст** (2)

- [low] `naedine-s-plamenem-ru/creature/vspykhnuvshie-zveri` Вспыхнувшие звери — Статблока нет. Что это за звери (волки? койоты?) и реальны ли они, книга не говорит; потеря Рассудка составлена по двум абзацам (успех — абз. 269, провал — абз. 5).
- [low] `coc:spell:vyzov-nebesnogo-plameni` Вызов Небесного Пламени — Только «Наедине с пламенем» (официальный перевод): цены и шанса успеха книга не даёт, механики сотворения нет — только сюжетный исход (абз. 80). Английское название не сверено: английского издания при

### Не забывай меня (`ne-zabyvay-menya-ru`) — 2

**Связи** (2)

- [low] `ne-zabyvay-menya-ru/scene/issledovaniya` Исследования: студия и 7 Gate Films — сцена без места; сценарий ne-zabyvay-menya-ru/scenario/ne-zabyvay-menya
- [low] `ne-zabyvay-menya-ru/scene/ya-chuvstvuyu-sebya-uzhasno` Я чувствую себя ужасно… — сцена без места; сценарий ne-zabyvay-menya-ru/scenario/ne-zabyvay-menya

### Ограбление по-Аркхэмски (`ograblenie-po-arkhemski-ru`) — 2

**Контекст** (2)

- [low] `ograblenie-po-arkhemski-ru/creature/kharkhan` Кхархан — Характеристик у Кхархана книга не даёт: способности — по тексту сцен, без статблока. Мифы Ктулху книга не упоминает; категория «сверхъестественное» — по описанию духа. «Кхарахан» (с. 8) — опечатка име
- [low] `coc:spell:call-kharkhan` Призвание Кхархана — Новое заклинание сценария «Ограбление по-Аркхемски» (русский оригинал). Собственного названия у заклинания в книге нет: «Призвание Кхархана» составлено по словам книги («призвания демона», с. 9; «чтоб

### Попались (`popalis-ru`) — 2

**Связи** (2)

- [low] `popalis-ru/scene/promedlenie` Промедление — сцена без места; сценарий popalis-ru/scenario/popalis
- [low] `popalis-ru/scene/smylis` Смылись? — сцена без места; сценарий popalis-ru/scenario/popalis

### Путеводитель по Аркхэму (Hort, по Arkham Unveiled) (`arkham-guide-hort-ru`) — 1

**Тексты** (1)

- [low] с. 2 — с. 6: 5 стр., 704 слов не цитирует ни одна запись; near: Окрестности Аркхэма (путеводитель Hort)

### Arkham: insert maps (`arkham-insert-maps-en`) — 1

**Картинки** (1)

- [medium] с. 2: 6 карт. (516×516, 515×516, 442×589, 442×590…); страницу не цитирует никто

### Convicts & Cthulhu (`convicts-cthulhu-en`) — 1

**Тексты** (1)

- [low] с. 1 (физ. 2) — с. 4 (физ. 5): 4 стр., 1394 слов не цитирует ни одна запись; headings: Clear Credit; Table of Contents; Authors' Notes; Geoff Gillan, Brisbane, 2016; near: Введение: колония Новый Южный Уэльс

### Horror on the Orient Express: Scroll of the Head (англ., 7e) (`hotoe-scroll-of-the-head-en`) — 1

**Картинки** (1)

- [medium] с. 1: 1 карт. (3744×1728); на странице: Свиток Головы: факсимиле (реквизит), Свиток Головы, Свиток Головы: факсимиле (реквизит)

### Кошмарный прилив: готовые персонажи (`koshmarnyy-priliv-pregens-ru`) — 1

**Тексты** (1)

- [low] с. 5: 1 стр., 122 слов не цитирует ни одна запись; headings: Имя; Игрок; Идея; Род занятий; near: Эллери Вудс

### Лагерь Санни (`lager-sanni-ru`) — 1

**Картинки** (1)

- [medium] с. 3: 1 карт. (1080×1080); на странице: Лагерь Санни

### Lock in Five in a Bunker (`lock-in-five-en`) — 1

**Тексты** (1)

- [low] с. 27 (физ. 28): 1 стр., 264 слов не цитирует ни одна запись; headings: About the Author; near: Раздатка A: что-то в глазу; Раздатка B: оно шевелится; Раздатка C: Гончая вырывается

### Маски Ньярлатхотепа: материалы для игроков (рус.) (`masks-of-nyarlathotep-ru-players`) — 1

**Картинки** (1)

- [medium] с. 95: 1 карт. (1264×1771); на странице: Франсуаза Пелетье

### Месяц Ночи (`mesyats-nochi-ru`) — 1

**Тексты** (1)

- [low] с. 3: 1 стр., 162 слов не цитирует ни одна запись; headings: ТИТРЫ; Текст; Эдна Тайлер; Рогалик; near: Месяц ночи

### Women of the French Revolution (`reign-of-terror-women-en`) — 1

**Тексты** (1)

- [low] с. 2 — с. 3: 2 стр., 577 слов не цитирует ни одна запись; headings: CREDITS; Author; Kelly Grant; Editorial; near: Роды занятий сыщиц («Женщины Французской революции»)

### Стартовый набор: готовые персонажи (`startovyy-nabor-pregens-ru`) — 1

**Тексты** (1)

- [low] с. 11: 1 стр., 122 слов не цитирует ни одна запись; headings: Имя; Игрок; Идея; Род занятий; near: Уэнтворт Эйвбери

### Тайник Бутлегеров — раздаточные материалы (`taynik-butlegerov-handouts-ru`) — 1

**Картинки** (1)

- [medium] с. 1: 1 карт. (2469×1876); страницу не цитирует никто

### A Time to Harvest — Month 4 (`time-to-harvest-4-en`) — 1

**Картинки** (1)

- [high] с. 11: 5 карт. (1013×1001, 676×1501, 1013×1002, 2024×502…); без картинки: Мортимер Р. Кратчетт (character)

### Вне власти времени (`vne-vlasti-vremeni-ru`) — 1

**Картинки** (1)

- [high] с. 9: 1 карт. (352×3508); без картинки: Культисты Йог-Сотота (character), Тавил (character)

### We Are All Savages (`we-are-all-savages-en`) — 1

**Картинки** (1)

- [high] с. 14 (физ. 16): 1 карт. (1808×2088); без картинки: Британские солдаты (character), Робер Кулон (character), Воины-сенека (character), Белая Сова (character), Уильям Эйр (character)

### Аукцион (`auktsion-ru`) — 1

**Контекст** (1)

- [low] `auktsion-ru/tome/liber-tenebrea` Liber Tenebrea — Книга Мифов только этого сценария (Р-131). Прибавка к Мифам одна (+8%), без деления на беглое и полное чтение; язык, автор, значение Мифов и время изучения книга не даёт. Названия заклинаний — фанатск

### Bless the Beast and Children (перевод владельца) (`bless-the-beast-and-children-ru`) — 1

**Связи** (1)

- [low] `bless-the-beast-and-children-ru/scene/istoriya-denni-eymsa` История Дэнни Эймса — сцена без места; сценарий bless-the-beast-and-children-ru/scenario/bless-the-beast-and-children

### Черная кассета (`chernaya-kasseta-ru`) — 1

**Контекст** (1)

- [low] `chernaya-kasseta-ru/character/lilya-chizhova` Лиля Чижова — Книга о ней больше ничего не сообщает; то, что копия у неё, — вывод из текста (Р-41). Страницы «с. N» — печатные (печатная = физическая − 1).

### Чулки возле печки (`chulki-vozle-pechki-ru`) — 1

**Контекст** (1)

- [low] `chulki-vozle-pechki-ru/tome/otkroveniya-glaaki-tom-12` Откровения Гла’аки, том XII — Русский текст — фанатский перевод Hort (vk.com/call_of_cthulhu_rpg) сценария Марка Харта «Hung by the Chimney with Care» (Petersen Games, по лицензии Chaosium), издание trusted (Р-227); числа сверены 

### Двери во тьму (`dveri-vo-tmu-ru`) — 1

**Связи** (1)

- [low] `dveri-vo-tmu-ru/scene/lake-involving` Вовлечение сыщиков — сцена без места; сценарий dveri-vo-tmu-ru/scenario/servants-of-the-lake

### Хэллоуин в Данвиче (`hellouin-v-danviche-ru`) — 1

**Контекст** (1)

- [low] `hellouin-v-danviche-ru/creature/khobgobliny` Хобгоблины — Статблока в книге нет — только проявления и потеря Рассудка.

### Каникулы в Иннсмуте (`kanikuly-v-innsmute-ru`) — 1

**Контекст** (1)

- [low] `kanikuly-v-innsmute-ru/creature/drevniy-glubokovodnyy` Древний Глубоководный — Статблока нет: книга велит взять характеристики обычного Глубоководного (coc:creature:deep-one) и умножить на 1,5.

### Number 7 Dream (`number-7-dream-en`) — 1

**Контекст** (1)

- [low] `number-7-dream-en/character/vincent-tenny` Винсент Тенни — Готовый сыщик. Удача на листе не напечатана. Пол на листе не указан. Профессия «вышибала» — без записи в справочнике. Русский текст — по переводу владельца (2_Обработка/2021 Number 7 Dream/Number_7_Dr

### Омерзительная пятёрка (`omerzitelnaya-pyaterka-ru`) — 1

**Контекст** (1)

- [low] `omerzitelnaya-pyaterka-ru/creature/parazit` Паразит — Уникальное существо сценария: характеристик, атак и потери Рассудка книга не даёт. Категория «существо Мифов» — по смыслу (инопланетная раса), книга связи с известными видами Мифов не называет.

### Pickman's Legacy (`pickmans-legacy-en`) — 1

**Контекст** (1)

- [low] `pickmans-legacy-en/tome/cannibals-memoirs` Мемуары каннибала — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); числа — по странице книги (печатная страница = физической). Книга названа только в журнале Харпер; характеристик (потеря Рассудка, Ми

### Призрак (`prizrak-ru`) — 1

**Связи** (1)

- [low] `prizrak-ru/scene/priglashenie` Приглашение — сцена без места; сценарий prizrak-ru/scenario/prizrak

### Secrets of the Kremlin, 1931 (`secrets-of-the-kremlin-en`) — 1

**Контекст** (1)

- [low] `secrets-of-the-kremlin-en/tome/russian-necronomicon` Русский «Некрономикон» — Русский текст — по рабочему переводу владельца (2_Обработка/тайны кремля 1931/document.html), сверен с английским оригиналом; числа — по английской странице; меры переведены в метрические (Р-64). Хара

### The Star on the Shore (`star-on-the-shore-en`) — 1

**Контекст** (1)

- [low] `star-on-the-shore-en/tome/armaments-and-the-occult` Вооружение и оккультизм — Русский текст — наш перевод с английского оригинала (Р-251, Р-21); книга — скан без текстового слоя, текст и числа сверены по изображениям страниц; печатная страница = физическая − 3. Свойств книги (п

### Пустые страницы (`pustye-stranitsy-ru`) — 1

**Контекст** (1)

- [low] `coc:spell:dominate-weakened` Доминация (ослабленная версия) — Вариант «Покорения» из сценария «Пустые страницы» (русский оригинал): книга прямо называет «Доминацию» ослабленной версией одноимённого заклинания. Время сотворения и цена в Рассудке не напечатаны (у 

### Тайник Бутлегеров (`taynik-butlegerov-ru`) — 1

**Контекст** (1)

- [low] `coc:spell:pepelnaya-pechat` Пепельная печать — Новое заклинание сценария «Тайник Бутлегеров» (русский оригинал, английского названия нет; скан без текстового слоя, сверено по изображениям страниц). Книга описывает только действие уже наложенной пе

