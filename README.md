# autoinspect.lt

Содержимое папки `site/` автоматически выгружается на хостинг по FTPS после каждого изменения в ветке `main`.

- Загружаются только изменившиеся файлы. На сервере ничего не удаляется.
- Если в папке сайта уже лежат чужие файлы, первая выгрузка останавливается. Разрешить её можно ручным запуском с `takeover`.
- Проверка связи без изменений на сервере: Actions → «Įkelti į autoinspect.lt» → Run workflow → `check`.

Секреты (Settings → Secrets and variables → Actions): `FTP_SERVER`, `FTP_USERNAME`, `FTP_PASSWORD`.
Папка сайта определяется сама. Если нужна другая, задайте переменную `FTP_DIR`.

## Как менять сайт

Страницы в `site/` собираются командой `python3 _build/build.py`. Готовые `.html`, `sitemap.xml` и `robots.txt` руками не править.

- `_build/pages.py`: тексты страниц, услуги и цены. `_build/legal/`: политики и условия.
- `_build/company.json`: реквизиты, контакты, номер GTM. `_build/places.json`: города и расстояния.
- `site/css`, `site/js`, `site/img`, `site/send.php` правятся напрямую.
- События для GTM (`dataLayer`): `generate_lead`, `calculate_price`, `lead_form_start`, `lead_form_error`, `contract_withdrawal`, `click_social`. Без согласия на статистику GTM не загружается.
