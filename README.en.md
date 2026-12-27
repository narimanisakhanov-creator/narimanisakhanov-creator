<p><a href="https://narimanisakhanov-creator.github.io/flight/"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/flight.webp" />
  <img src="./assets/flight-motion.webp" width="100%" alt="Jimmy Neutron. Open Flight to try the extensions in Russian" />
</picture></a></p>

[Русский](https://github.com/narimanisakhanov-creator) · **English**　 [Demos](https://narimanisakhanov-creator.github.io/en.html#examples) · [Install](https://narimanisakhanov-creator.github.io/en.html#projects) · [Contact](https://github.com/narimanisakhanov-creator/narimanisakhanov-creator/issues/new)

**I’m Jimmy.** I build extensions for **Oh My Pi** and **Orca**. Most start with something that gets in my way, like hunting for a setting or opening Excel just to edit one cell.

<a name="my-tools"></a>

<!-- studio:start -->

## [Statusline Studio 3.0.0](https://github.com/narimanisakhanov-creator/omp-statusline-studio)

[A status line that fits your window](https://github.com/narimanisakhanov-creator/omp-statusline-studio/releases/tag/v3.0.0)

<!-- studio:end -->

Splitting your terminal? Press <kbd>W</kbd> to pick a compact status line for narrow windows. With a threshold of 90 columns, Studio switches to the compact layout at 89 and back to the full one at 90.

<p><a href="https://narimanisakhanov-creator.github.io/omp-statusline-studio/#builder"><picture>
  <source media="(max-width: 640px)" srcset="./assets/presets-mobile.png" />
  <img src="./assets/presets.png" width="100%" alt="Compare three OMP presets: Orbit shows the model, Forge shows the Git branch, and Flow shows token speed. Open the builder" />
</picture></a></p>

**[Build a preset in your browser](https://narimanisakhanov-creator.github.io/omp-statusline-studio/#builder)** · [Install Studio](https://narimanisakhanov-creator.github.io/omp-statusline-studio/#install)

<details>
<summary>More shortcuts in <code>/statusline en</code></summary>

- Press <kbd>O</kbd> to see what doesn’t fit and preview a shorter layout. Space moves the suggestion into your draft. <kbd>Z</kbd> undoes the change.
- <kbd>J</kbd> shows the last 10 layouts you applied successfully. <kbd>K</kbd> marks a preset as a favorite.
- <kbd>/</kbd> finds a preset and <kbd>A</kbd> compares it with your draft.

</details>

## More extensions

<p><a href="https://narimanisakhanov-creator.github.io/omp-settings-ru/en.html#demo"><img src="./assets/key-settings.png" width="104" align="left" alt="Try the settings search" /></a><strong><a href="https://github.com/narimanisakhanov-creator/omp-settings-ru">Settings RU</a></strong><br />
Search <code>/settings</code> in Russian and check the original text. Tab and group names stay in English.<br />
<!-- settings:start --><a href="https://github.com/narimanisakhanov-creator/omp-settings-ru/releases/tag/v0.74.0">v0.74.0</a> · OMP 19.8.13 &#8594; 19.8.14. No new translations were needed for this version. 548 of 548 entries translated.<br /><!-- settings:end -->
<a href="https://narimanisakhanov-creator.github.io/omp-settings-ru/en.html#demo">Try search</a><br clear="left" /></p>

<p><a href="https://narimanisakhanov-creator.github.io/en.html#nav-lens"><img src="./assets/key-search.png" width="104" align="left" alt="Replay a repeated search" /></a><strong><a href="https://github.com/narimanisakhanov-creator/omp-nav-lens">Nav Lens</a></strong><br />
See where your agent searched for the same code twice. By default, Nav Lens only observes.<br />
<!-- nav:start --><a href="https://github.com/narimanisakhanov-creator/omp-nav-lens/releases/tag/v0.5.1">v0.5.1</a> · Checking grep results before folding<br /><!-- nav:end -->
<a href="https://narimanisakhanov-creator.github.io/en.html#nav-lens">Replay a search</a> · <a href="https://github.com/narimanisakhanov-creator/omp-nav-lens#demo">View a sample report</a><br clear="left" /></p>

<p><a href="https://narimanisakhanov-creator.github.io/en.html#workbook"><img src="./assets/key-sheet.png" width="104" align="left" alt="View the sample workbook" /></a><strong><a href="https://github.com/narimanisakhanov-creator/orca-xlsx-editor">XLSX Editor</a></strong><br />
Find a cell on another sheet, edit it and copy the selection as a Markdown table. Stay in Orca without launching Excel.<br />
<!-- xlsx:start --><a href="https://github.com/narimanisakhanov-creator/orca-xlsx-editor/releases/tag/v1.1.6">v1.1.6</a> · Preview workbook search and row insertion before installing.<br /><!-- xlsx:end -->
<a href="https://narimanisakhanov-creator.github.io/en.html#workbook">View the sample sheet</a> · <a href="https://orca.dev/plugins/narimanisakhanov-creator/orca-xlsx-editor">Open in Orca Plugins</a><br clear="left" /></p>

<!-- more:start -->
<!-- more:end -->

## Open source contributions

**Why scan the whole index for 17 bytes?** I [reproduced the problem](https://github.com/mksglu/context-mode/issues/1572) in `context-mode`. After the fix, an exact lookup in one source took **1.83 ms instead of 69.07 ms**. That’s the [maintainer’s median over seven runs](https://github.com/mksglu/context-mode/issues/1572#issuecomment-7878768175) with 345,000 chunks in a neighboring source.

**Where did 190 tokens go?** In [my example](https://github.com/can1357/oh-my-pi/issues/23934), `omp stats --summary` reported 30 instead of 220. The Oh My Pi maintainers [included cache reads and writes in the total](https://github.com/can1357/oh-my-pi/pull/23938).

<details>
<summary>More fixes prompted by my reports</summary>

- **Oh My Pi:** [filtering message history](https://github.com/can1357/oh-my-pi/issues/23936) revealed that extensions could miss `onRewrite` events. [The fix was merged](https://github.com/can1357/oh-my-pi/pull/23956).
- **context-mode:** [v2.2.23](https://github.com/mksglu/context-mode/releases/tag/v2.2.23) fixed both the search issue and [OMP Marketplace installation](https://github.com/mksglu/context-mode/issues/1574). I verified that all nine tools loaded without duplicates in a clean profile.
- **context-mode:** as of [v2.2.24](https://github.com/mksglu/context-mode/issues/1620#issuecomment-7960664688), OMP’s large-file hint puts the line range directly in `path`.

</details>

### My reports and proposals

The `context-mode` maintainer [confirmed a fix on `main`](https://github.com/mksglu/context-mode/issues/1662#issuecomment-8112294069) so that `skill://` reads deliver the whole guide to the model. <!-- issue-1662:start -->Issue open<!-- issue-1662:end -->.

I proposed keeping [command status visible in shortened output](https://github.com/mksglu/context-mode/issues/1661) (<!-- issue-1661:start -->open<!-- issue-1661:end -->) and [background job outcomes in the OMP archive](https://github.com/can1357/oh-my-pi/issues/24591) (<!-- issue-24591:start -->open<!-- issue-24591:end -->). A successful `wait` doesn’t mean the job succeeded.

<details>
<summary>Other proposals for OMP and context-mode</summary>

- [Offer a reminder to resume a task after context compaction](https://github.com/mksglu/context-mode/issues/1621) · <!-- issue-1621:start -->open<!-- issue-1621:end -->
- [Distinguish a search with no matches from an ordered read](https://github.com/mksglu/context-mode/issues/1573) · <!-- issue-1573:start -->open<!-- issue-1573:end -->
- [Give the agent a hint after repeated validation errors](https://github.com/can1357/oh-my-pi/issues/24592) · <!-- issue-24592:start -->open<!-- issue-24592:end -->

</details>

## Project stats

<!-- installs:start -->

[XLSX Editor: **126 installs**](https://orca.dev/plugins/narimanisakhanov-creator/orca-xlsx-editor) in the Orca directory as of 2026-12-27.

<!-- installs:end -->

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

[What gets in your way in OMP or Orca?](https://github.com/narimanisakhanov-creator/narimanisakhanov-creator/issues/new) Write in English or Russian. An example and the result you expected are enough. Issues are public, so please leave out private workbooks and access keys.

<sub>I use TypeScript, JavaScript, Python and Bun. [How the profile updates](https://github.com/narimanisakhanov-creator/narimanisakhanov-creator/blob/main/.github/activity.py)</sub>
