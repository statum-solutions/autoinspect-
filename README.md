# autoinspect.lt

Содержимое папки `site/` автоматически выгружается на хостинг по FTPS после каждого изменения в ветке `main`.

- Загружаются только изменившиеся файлы. На сервере ничего не удаляется.
- Если в папке сайта уже лежат чужие файлы, первая выгрузка останавливается. Разрешить её можно ручным запуском с `takeover`.
- Проверка связи без изменений на сервере: Actions → «Įkelti į autoinspect.lt» → Run workflow → `check`.

Секреты (Settings → Secrets and variables → Actions): `FTP_SERVER`, `FTP_USERNAME`, `FTP_PASSWORD`.
Папка сайта определяется сама. Если нужна другая, задайте переменную `FTP_DIR`.

## Как менять сайт

Страницы в `site/` собираются командой `python3 _build/build.py`. Готовые `.html`, `sitemap.xml` и `robots.txt` руками не править.

- Три языка: литовский в корне, английский в `/en/`, русский в `/ru/`. Таблица адресов: `PATHS` в `_build/build.py`.
- `_build/texts/{lt,en,ru}.py`: тексты страниц, услуги и цены. Во всех языках одинаковые ключи, ссылки внутри текстов пишутся литовскими адресами. `_build/legal/<язык>/`: политики и условия (главная версия литовская).
- `_build/pages.py`: расположение блоков. `_build/icons/`: иконки Phosphor (лицензия MIT), из них собирается `site/img/icons.svg`.
- `_build/company.json`: реквизиты, контакты, номер GTM. `_build/places.json`: города и километры, `places_ru.json`: их русские названия, `map.json`: контур Литвы (Natural Earth, public domain).
- `site/css`, `site/js` (кроме `places.js`), `site/img`, `site/send.php` правятся напрямую.
- Автомобиль на картинках (`site/img/auto`) это рендер 3D-модели [Car Concept](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/CarConcept), Darmstadt Graphics Group, CC BY 4.0. Подпись внизу сайта обязательна, пока картинки используются.
- Шрифты: Onest и Roboto Flex (широкое начертание `wide-*.woff2`), оба под лицензией OFL.
- События для GTM (`dataLayer`): `generate_lead`, `calculate_price`, `lead_form_start`, `lead_form_error`, `contract_withdrawal`, `click_social`. Без согласия на статистику GTM не загружается.
