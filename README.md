<p><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./cover.svg" />
  <img src="./cover.gif" width="100%" alt="Jimmy Neutron — инструменты для Oh My Pi и Orca" />
</picture></p>

**Русский** · [English](https://github.com/narimanisakhanov-creator/narimanisakhanov-creator/blob/main/README.en.md)　 [Установка](https://narimanisakhanov-creator.github.io/?lang=ru) · [Написать мне](https://github.com/narimanisakhanov-creator/narimanisakhanov-creator/issues/new)

**Я Джимми.** Делаю расширения для **Oh My Pi** и **Orca**. Обычно начинаю с того, что мешает мне самому: настройку трудно найти, агент снова ищет тот же код, а ради одной ячейки приходится открывать Excel.

## Мои инструменты

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/narimanisakhanov-creator/omp-settings-ru"><img src="./assets/omp-settings-ru.svg" width="100%" alt="Settings RU" /></a>
<p>Найди настройку OMP по-русски и сравни перевод с оригиналом.</p>
<a href="https://narimanisakhanov-creator.github.io/omp-settings-ru/#demo">Попробовать поиск</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/narimanisakhanov-creator/omp-statusline-studio"><img src="./assets/omp-statusline-studio.svg" width="100%" alt="Statusline Studio" /></a>
<p>Собери строку состояния в браузере и перенеси её в терминал.</p>
<a href="https://narimanisakhanov-creator.github.io/omp-statusline-studio/ru.html#builder">Собрать пресет</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/narimanisakhanov-creator/orca-xlsx-editor"><img src="./assets/orca-xlsx-editor.svg" width="100%" alt="XLSX Editor" /></a>
<p>Редактируй Excel в Orca и копируй ячейки с форматированием.</p>
<a href="https://www.onorca.dev/plugins/narimanisakhanov-creator/orca-xlsx-editor">Открыть в каталоге Orca</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/narimanisakhanov-creator/omp-nav-lens"><img src="./assets/omp-nav-lens.svg" width="100%" alt="Nav Lens" /></a>
<p>Узнай, какие запросы агент повторяет при поиске по коду.</p>
<a href="https://github.com/narimanisakhanov-creator/omp-nav-lens/blob/main/README.ru.md#demo">Посмотреть отчёт</a>
</td>
</tr>
</table>

## Вклад в Open Source

В **context-mode** я нашёл две проблемы, воспроизвёл их и передал разработчику результаты. Оба исправления вошли в [версию 2.2.23](https://github.com/mksglu/context-mode/releases/tag/v2.2.23).

- **[Поиск по одному источнику](https://github.com/mksglu/context-mode/issues/1572).** Даже ради 17 байт `ctx_search` просматривал весь индекс. После исправления тот же поиск занял **1,83 мс вместо 69,07 мс** — [замеры разработчика](https://github.com/mksglu/context-mode/issues/1572#issuecomment-7878768175).
- **[Установка через OMP Marketplace](https://github.com/mksglu/context-mode/issues/1574).** После обновления проверил установку в чистом профиле: все 9 инструментов доступны без дублей, диагностика проходит.

### Сейчас в работе

Проверяю, как агент [возвращается к задаче после сжатия контекста](https://github.com/mksglu/context-mode/issues/1621) и [читает большие файлы по строкам](https://github.com/mksglu/context-mode/issues/1620). Для обоих сценариев опубликовал шаги проверки.

<img src="./assets/toolchain.svg" width="560" alt="Мой стек: TypeScript, JavaScript, Python и Bun" />

## Проекты в цифрах

**[XLSX Editor: 104 установки](https://www.onorca.dev/plugins/narimanisakhanov-creator/orca-xlsx-editor)** по данным каталога Orca на 21 декабря 2026 года.

<!-- activity:start -->

Проектов: **4** · Звёзд на GitHub: **25** · Стабильных релизов: **115**

| Проект | Версия | Звёзды | Релиз |
| --- | --- | ---: | --- |
| [Settings RU](https://github.com/narimanisakhanov-creator/omp-settings-ru) | [v0.74.0](https://github.com/narimanisakhanov-creator/omp-settings-ru/releases/tag/v0.74.0) | 13 | 2026-12-24 |
| [Statusline Studio](https://github.com/narimanisakhanov-creator/omp-statusline-studio) | [v3.0.0](https://github.com/narimanisakhanov-creator/omp-statusline-studio/releases/tag/v3.0.0) | 8 | 2026-12-26 |
| [XLSX Editor](https://github.com/narimanisakhanov-creator/orca-xlsx-editor) | [v1.1.6](https://github.com/narimanisakhanov-creator/orca-xlsx-editor/releases/tag/v1.1.6) | 3 | 2026-12-17 |
| [Nav Lens](https://github.com/narimanisakhanov-creator/omp-nav-lens) | [v0.5.1](https://github.com/narimanisakhanov-creator/omp-nav-lens/releases/tag/v0.5.1) | 1 | 2026-12-22 |

<details>
<summary>Предыдущие релизы и время обновления</summary>

Statusline Studio [v2.3.0](https://github.com/narimanisakhanov-creator/omp-statusline-studio/releases/tag/v2.3.0) (2026-12-26) · Settings RU [v0.73.0](https://github.com/narimanisakhanov-creator/omp-settings-ru/releases/tag/v0.73.0) (2026-12-24)

_Данные на 2026-12-27 11:56 UTC_

</details>

<!-- activity:end -->

## Обратная связь

[Задать вопрос или предложить идею](https://github.com/narimanisakhanov-creator/narimanisakhanov-creator/issues/new) можно на русском или английском. Это публичное обсуждение — не прикладывай рабочие файлы и ключи доступа.
