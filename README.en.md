<p><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./cover.svg" />
  <img src="./cover.gif" width="100%" alt="Jimmy Neutron — developer tools for Oh My Pi and Orca" />
</picture></p>

[Русский](https://github.com/narimanisakhanov-creator) · **English**　 [Installation guides](https://narimanisakhanov-creator.github.io/en.html) · [Get in touch](https://github.com/narimanisakhanov-creator/narimanisakhanov-creator/issues/new)

**I’m Jimmy.** I build extensions for **Oh My Pi** and **Orca**. Most start with something that gets in my way: a setting I can’t find, an agent searching the same code twice, or having to open Excel to edit one cell.

## My tools

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/narimanisakhanov-creator/omp-settings-ru"><img src="./assets/omp-settings-ru.svg" width="100%" alt="Settings RU" /></a>
<p>Search <code>/settings</code> in Russian and compare translations with the original.</p>
<a href="https://narimanisakhanov-creator.github.io/omp-settings-ru/en.html#demo">Try search</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/narimanisakhanov-creator/omp-statusline-studio"><img src="./assets/omp-statusline-studio.svg" width="100%" alt="Statusline Studio" /></a>
<p>Design a status line in the browser and import it into your terminal.</p>
<a href="https://narimanisakhanov-creator.github.io/omp-statusline-studio/#builder">Build a preset</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/narimanisakhanov-creator/orca-xlsx-editor"><img src="./assets/orca-xlsx-editor.svg" width="100%" alt="XLSX Editor" /></a>
<p>Edit Excel workbooks and copy formatted cells without leaving Orca.</p>
<a href="https://www.onorca.dev/plugins/narimanisakhanov-creator/orca-xlsx-editor">View in Orca Plugins</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/narimanisakhanov-creator/omp-nav-lens"><img src="./assets/omp-nav-lens.svg" width="100%" alt="Nav Lens" /></a>
<p>Find out which searches your agent repeats as it explores a codebase.</p>
<a href="https://github.com/narimanisakhanov-creator/omp-nav-lens#demo">View a sample report</a>
</td>
</tr>
</table>

## Open source contributions

I tracked down two problems in **context-mode** and sent the maintainer reproducible reports. Both fixes shipped in [v2.2.23](https://github.com/mksglu/context-mode/releases/tag/v2.2.23).

- **[Searching a single source](https://github.com/mksglu/context-mode/issues/1572).** Even a 17-byte match made `ctx_search` scan the entire index. The same lookup took **1.83 ms instead of 69.07 ms** in the [maintainer’s benchmark](https://github.com/mksglu/context-mode/issues/1572#issuecomment-7878768175).
- **[Installing via OMP Marketplace](https://github.com/mksglu/context-mode/issues/1574).** I verified the fix in a clean profile: all 9 tools loaded without duplicates and the diagnostic check passed.

### What I’m working on

I’m testing how agents [pick up a task after context compaction](https://github.com/mksglu/context-mode/issues/1621) and [read large files by line range](https://github.com/mksglu/context-mode/issues/1620). Both reports include steps to reproduce the behavior.

<img src="./assets/toolchain.svg" width="560" alt="My stack: TypeScript, JavaScript, Python and Bun" />

## Project stats

**[XLSX Editor: 104 installs](https://www.onorca.dev/plugins/narimanisakhanov-creator/orca-xlsx-editor)** in the Orca directory as of December 21, 2026.

<!-- activity:start -->

Projects: **4** · GitHub stars: **25** · Stable releases: **115**

| Project | Version | Stars | Released |
| --- | --- | ---: | --- |
| [Settings RU](https://github.com/narimanisakhanov-creator/omp-settings-ru) | [v0.74.0](https://github.com/narimanisakhanov-creator/omp-settings-ru/releases/tag/v0.74.0) | 13 | 2026-12-24 |
| [Statusline Studio](https://github.com/narimanisakhanov-creator/omp-statusline-studio) | [v3.0.0](https://github.com/narimanisakhanov-creator/omp-statusline-studio/releases/tag/v3.0.0) | 8 | 2026-12-26 |
| [XLSX Editor](https://github.com/narimanisakhanov-creator/orca-xlsx-editor) | [v1.1.6](https://github.com/narimanisakhanov-creator/orca-xlsx-editor/releases/tag/v1.1.6) | 3 | 2026-12-17 |
| [Nav Lens](https://github.com/narimanisakhanov-creator/omp-nav-lens) | [v0.5.1](https://github.com/narimanisakhanov-creator/omp-nav-lens/releases/tag/v0.5.1) | 1 | 2026-12-22 |

<details>
<summary>Previous releases and snapshot time</summary>

Statusline Studio [v2.3.0](https://github.com/narimanisakhanov-creator/omp-statusline-studio/releases/tag/v2.3.0) (2026-12-26) · Settings RU [v0.73.0](https://github.com/narimanisakhanov-creator/omp-settings-ru/releases/tag/v0.73.0) (2026-12-24)

_Snapshot as of 2026-12-27 11:56 UTC_

</details>

<!-- activity:end -->

## Get in touch

[Ask a question or suggest an idea](https://github.com/narimanisakhanov-creator/narimanisakhanov-creator/issues/new) in English or Russian. Issues are public, so please leave out private workbooks and access keys.
