<p><a href="https://narimanisakhanov-creator.github.io/flight/"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/flight.webp" />
  <img src="./assets/flight-motion.webp" width="100%" alt="Jimmy Neutron. Открыть Flight и попробовать расширения" />
</picture></a></p>

**Русский** · [English](https://github.com/narimanisakhanov-creator/narimanisakhanov-creator/blob/main/README.en.md)　 [Демо](https://narimanisakhanov-creator.github.io/flight/#projects) · [Установка](https://narimanisakhanov-creator.github.io/flight/#install) · [Написать мне](https://github.com/narimanisakhanov-creator/narimanisakhanov-creator/issues/new)

**Я Джимми.** Пишу расширения для **Oh My Pi** и **Orca**. Обычно начинаю с того, что мешает мне самому. Например, зачем запускать Excel ради одной ячейки?

<a name="мои-инструменты"></a>

<!-- studio:start -->

## [Statusline Studio 3.0.0](https://github.com/narimanisakhanov-creator/omp-statusline-studio)

[Строка подстраивается под ширину окна](https://github.com/narimanisakhanov-creator/omp-statusline-studio/releases/tag/v3.0.0)

<!-- studio:end -->

Делишь терминал пополам? Нажми <kbd>W</kbd> и выбери вторую строку состояния для узкого окна. При пороге в 90 колонок Studio покажет короткую строку на 89, а на 90 вернёт полную.

<p><a href="https://narimanisakhanov-creator.github.io/omp-statusline-studio/ru.html#builder"><picture>
  <source media="(max-width: 640px)" srcset="./assets/presets-mobile.png" />
  <img src="./assets/presets.png" width="100%" alt="Сравнение трёх пресетов OMP: Orbit показывает модель, Forge выводит ветку Git, Flow показывает скорость. Открыть конструктор" />
</picture></a></p>

**[Собрать пресет в браузере](https://narimanisakhanov-creator.github.io/omp-statusline-studio/ru.html#builder)** · [Установить Studio](https://narimanisakhanov-creator.github.io/omp-statusline-studio/ru.html#install)

<details>
<summary>Горячие клавиши в <code>/statusline ru</code></summary>

- <kbd>O</kbd> покажет, что не помещается и как будет выглядеть строка после оптимизации. Пробел переносит изменения в черновик, <kbd>Z</kbd> отменяет правку.
- <kbd>J</kbd> откроет последние 10 успешно применённых раскладок. <kbd>K</kbd> добавит пресет в избранное.
- <kbd>/</kbd> найдёт пресет, <kbd>A</kbd> сравнит его с черновиком.

</details>

## Другие расширения

<p><a href="https://narimanisakhanov-creator.github.io/omp-settings-ru/#demo"><img src="./assets/key-settings.png" width="104" align="left" alt="Попробовать поиск настроек" /></a><strong><a href="https://github.com/narimanisakhanov-creator/omp-settings-ru">Settings RU</a></strong><br />
Ищи в <code>/settings</code> по-русски и сверяй перевод с оригиналом. Названия вкладок и групп остаются на английском.<br />
<!-- settings:start --><a href="https://github.com/narimanisakhanov-creator/omp-settings-ru/releases/tag/v0.75.0">v0.75.0</a> · OMP 19.8.14 &#8594; 19.8.15. Новые настройки на русском&#58; 1 &#8212; Действия в Tern для &#47;btw и побочных вопросов &#40;btw.ternActions&#41;. Переведено 549 из 549 записей.<br /><!-- settings:end -->
<a href="https://narimanisakhanov-creator.github.io/omp-settings-ru/#demo">Попробовать поиск</a><br clear="left" /></p>

<p><a href="https://narimanisakhanov-creator.github.io/flight/#nav-lens"><img src="./assets/key-search.png" width="104" align="left" alt="Разобрать повторный поиск" /></a><strong><a href="https://github.com/narimanisakhanov-creator/omp-nav-lens">Nav Lens</a></strong><br />
Посмотри, где агент дважды искал один и тот же код. По умолчанию Nav Lens только наблюдает.<br />
<!-- nav:start --><a href="https://github.com/narimanisakhanov-creator/omp-nav-lens/releases/tag/v0.5.1">v0.5.1</a> · Проверка grep перед свёрткой<br /><!-- nav:end -->
<a href="https://narimanisakhanov-creator.github.io/flight/#nav-lens">Разобрать пример</a> · <a href="https://github.com/narimanisakhanov-creator/omp-nav-lens/blob/main/README.ru.md#demo">Посмотреть отчёт</a><br clear="left" /></p>

<p><a href="https://narimanisakhanov-creator.github.io/flight/#workbook"><img src="./assets/key-sheet.png" width="104" align="left" alt="Открыть учебную таблицу" /></a><strong><a href="https://github.com/narimanisakhanov-creator/orca-xlsx-editor">XLSX Editor</a></strong><br />
Найди ячейку на другом листе, поправь значение и скопируй выделение как таблицу Markdown. Всё внутри Orca, без запуска Excel.<br />
<!-- xlsx:start --><a href="https://github.com/narimanisakhanov-creator/orca-xlsx-editor/releases/tag/v1.2.0">v1.2.0</a> · Вставка и очистка диапазона отменяются за один шаг даже после сохранения.<br /><!-- xlsx:end -->
<a href="https://narimanisakhanov-creator.github.io/flight/#workbook">Попробовать на примере</a> · <a href="https://orca.dev/plugins/narimanisakhanov-creator/orca-xlsx-editor">Открыть в Orca Plugins</a><br clear="left" /></p>

<!-- more:start -->
<!-- more:end -->

## Вклад в Open Source

**Почему поиск 17 байт читал весь индекс?** Я [воспроизвёл проблему](https://github.com/mksglu/context-mode/issues/1572) в `context-mode`. После исправления точный поиск по одному источнику занял **1,83 мс вместо 69,07 мс**. Это [медиана семи замеров разработчика](https://github.com/mksglu/context-mode/issues/1572#issuecomment-7878768175) при 345 000 фрагментах в соседнем источнике.

**Куда пропали 190 токенов?** В [моём примере](https://github.com/can1357/oh-my-pi/issues/23934) `omp stats --summary` показывал 30 вместо 220. Разработчики Oh My Pi [добавили в итог чтение и запись кеша](https://github.com/can1357/oh-my-pi/pull/23938).

<details>
<summary>Другие исправления по моим отчётам</summary>

- **Oh My Pi:** [пример с фильтрацией истории](https://github.com/can1357/oh-my-pi/issues/23936) помог найти случай, когда расширение не получало `onRewrite`. [Исправление принято](https://github.com/can1357/oh-my-pi/pull/23956).
- **context-mode:** в [2.2.23](https://github.com/mksglu/context-mode/releases/tag/v2.2.23) вместе с поиском исправили [установку из OMP Marketplace](https://github.com/mksglu/context-mode/issues/1574). В чистом профиле я проверил все 9 инструментов: дублей нет.
- **context-mode:** в [2.2.24](https://github.com/mksglu/context-mode/issues/1620#issuecomment-7960664688) подсказка для чтения большого файла в OMP указывает диапазон строк прямо в `path`.

</details>

### Мои отчёты и предложения

Разработчик `context-mode` [подтвердил исправление в `main`](https://github.com/mksglu/context-mode/issues/1662#issuecomment-8112294069): при чтении `skill://` модель получает инструкцию целиком. <!-- issue-1662:start -->Задача открыта<!-- issue-1662:end -->.

Предложил показывать [статус команды при сокращении вывода](https://github.com/mksglu/context-mode/issues/1661) (<!-- issue-1661:start -->открыто<!-- issue-1661:end -->) и [исход фоновых задач в архиве OMP](https://github.com/can1357/oh-my-pi/issues/24591) (<!-- issue-24591:start -->открыто<!-- issue-24591:end -->). Успешный `wait` не означает, что задача выполнена.

<details>
<summary>Другие предложения для OMP и context-mode</summary>

- [Подсказывать, как вернуться к задаче после сжатия контекста](https://github.com/mksglu/context-mode/issues/1621) · <!-- issue-1621:start -->открыто<!-- issue-1621:end -->
- [Различать пустую выдачу поиска и чтение по порядку](https://github.com/mksglu/context-mode/issues/1573) · <!-- issue-1573:start -->открыто<!-- issue-1573:end -->
- [Подсказать агенту, что он повторяет одну и ту же ошибку в аргументах](https://github.com/can1357/oh-my-pi/issues/24592) · <!-- issue-24592:start -->открыто<!-- issue-24592:end -->

</details>

## Проекты в цифрах

<!-- installs:start -->

[XLSX Editor: **129 установок**](https://orca.dev/plugins/narimanisakhanov-creator/orca-xlsx-editor) по данным каталога Orca на 2026-12-28.

<!-- installs:end -->

<!-- activity:start -->

Проектов: **4** · Звёзд на GitHub: **25** · Стабильных релизов: **117**

| Проект | Версия | Звёзды | Релиз |
| --- | --- | ---: | --- |
| [Settings RU](https://github.com/narimanisakhanov-creator/omp-settings-ru) | [v0.75.0](https://github.com/narimanisakhanov-creator/omp-settings-ru/releases/tag/v0.75.0) | 13 | 2026-12-29 |
| [Statusline Studio](https://github.com/narimanisakhanov-creator/omp-statusline-studio) | [v3.0.0](https://github.com/narimanisakhanov-creator/omp-statusline-studio/releases/tag/v3.0.0) | 8 | 2026-12-26 |
| [XLSX Editor](https://github.com/narimanisakhanov-creator/orca-xlsx-editor) | [v1.2.0](https://github.com/narimanisakhanov-creator/orca-xlsx-editor/releases/tag/v1.2.0) | 3 | 2026-12-28 |
| [Nav Lens](https://github.com/narimanisakhanov-creator/omp-nav-lens) | [v0.5.1](https://github.com/narimanisakhanov-creator/omp-nav-lens/releases/tag/v0.5.1) | 1 | 2026-12-22 |

<details>
<summary>Предыдущие релизы и время обновления</summary>

Statusline Studio [v2.3.0](https://github.com/narimanisakhanov-creator/omp-statusline-studio/releases/tag/v2.3.0) (2026-12-26) · Settings RU [v0.74.0](https://github.com/narimanisakhanov-creator/omp-settings-ru/releases/tag/v0.74.0) (2026-12-24)

_Данные на 2026-12-29 22:51 UTC_

</details>

<!-- activity:end -->

## Обратная связь

[Что мешает тебе в OMP или Orca?](https://github.com/narimanisakhanov-creator/narimanisakhanov-creator/issues/new) Напиши по-русски или по-английски. Достаточно примера и ожидаемого результата. Обсуждение публичное: не прикладывай рабочие файлы и ключи доступа.

<sub>Пишу на TypeScript, JavaScript и Python. Использую Bun. [Как обновляется профиль](https://github.com/narimanisakhanov-creator/narimanisakhanov-creator/blob/main/.github/activity.py)</sub>
