# Правила развития AI Agents Skills

Этот репозиторий — библиотека инженерных инструкций для coding agents. Общие interaction-принципы переиспользуются между доменами, но platform/domain semantics подключаются только по фактическому проекту.

## Вход по задаче

Сначала выбери требуемый результат через [TASKS.md](TASKS.md); машинный источник маршрутов — `catalog/tasks.json`. Открой только выбранный skill и подходящий профиль.
«Сделай лекцию» → `create-lecture`; метеорологическая тема добавляет `meteorology-lecture` и `profiles/meteorology-lectures/`. Статья → `create-research-article`, регламент/инструкция → `create-regulation`, учебник/пособие → `create-textbook`; общий профиль — `profiles/professional-documents/`. «Спроектируй агентов для лекций/статей» → `build-agent-system`. Метеорологическая тема и формат DOCX сами по себе не означают работу над интерфейсом.

Для лекций читайте ROLE_MAP выбранного профиля и полный промпт нужной именованной функции: Командир, Картографиня, Нестор, Серафим, Фома, Ерёма. Не заменяйте контракт одной командой с именем: передавайте адресата, аудиторию, предмет, текущую стадию и содержательные входы. После изменения ядер/предметных слоёв выполните sync-lecture-agents, затем sync-native-agents; копии должны соответствовать каноническим промптам.
Сохраняй пользовательский мандат и локальные правила. Несколько результатов раздели по зависимостям; при отсутствии подходящего маршрута используй обычные возможности среды и явно обозначь недостающие возможности. Чтение URL не регистрирует агентов: задействуй фактические инструменты делегирования или честно опиши последовательный режим.

Для остальных ролей загружай полное каноническое ядро из `agents/` и [карточку назначения](agents/contracts/task-assignment.md): конкретный человек/адресат, предмет, версии, полномочия, единственный писатель, выход и критерий. Основной агент восстанавливает известное из запроса; дочерний передаёт существенные вопросы родителю. После правки нелекторских ядер/карточки выполняй `python3 scripts/sync-role-agents.py --write`, затем `python3 scripts/sync-native-agents.py --write`. Полнота и hashes адаптеров проверяются общим gate; совпадение файлов не означает живой запуск платформы.

При создании или изменении skill:

1. Не превращай субъективное впечатление в правило. Отделяй универсальный принцип, продуктовый контракт и локальное предпочтение.
2. Любое правило должно быть сформулировано как действие агента и, где возможно, иметь проверяемый критерий.
3. Для UI обязательно описывай пользовательский intent, trigger, immediate feedback, pending, success, partial/error, cancellation/recovery и keyboard path.
4. В каждом skill должны быть явные `## Patterns` и `## Anti-patterns` (или русские эквиваленты), а размер `SKILL.md` не должен превышать `20 000` байт (детальные таблицы и примеры выносить в `references/` или `profiles/`).
5. Не переносить web/mobile/Qt-компоненты буквально между стеками. Переносить interaction principle и затем отображать его на фактические primitives проекта.
6. Не добавлять декоративную анимацию без purpose/frequency анализа. Частые и keyboard-driven действия должны быть мгновенными или почти мгновенными.
7. Для профессионального интерфейса сначала оптимизировать понимание, плотность и скорость работы, потом декоративность.
8. Метеорологические данные всегда должны иметь явную временную семантику, источник/модель/цикл, статус свежести и состояние загрузки.
9. Если метеоинтерфейс меняет данные вследствие zoom/time/navigation, сохранять пространственный и временной контекст, отменять устаревшие запросы и не блокировать уже доступные данные.
10. В document-automation интерфейсе сохранять явную идентичность источника/шаблона/версии/контекста выпуска и результата; минимализм не должен скрывать provenance, expected output или stale/current state.
11. Browser preview документа является projection, а не источником истины для Office. DOM selector, HTML/CSS и pixel geometry не заменяют server-validated Document IR/binding coordinates и не сериализуются обратно в DOCX/XLSX без отдельного безопасного контракта.
12. Для document generation любой preflight/preview привязан к входной revision; изменение template/audience/mode/relevant data обязано инвалидировать устаревший результат до запуска.
13. Для extraction/import automatic proposal и user corrections разделены; preview/read не создаёт user data. Ошибки рождаются machine-readable с row/column/raw value/action и не восстанавливаются regexp-ом из локализованного текста.
14. Offline/local web проекты не переводить на Qt или новый frontend framework только потому, что библиотека содержит соответствующий skill. Реальный stack, CSP, tokens, offline constraints и project-local architecture имеют приоритет.
15. Любой новый skill должен быть добавлен в `.agents/skills/README.md` и при необходимости в agent compositions.
16. Существенный новый/redesigned primary UI surface должен пройти concept gate (`anti-slop-ui-direction`) до implementation routing; не применять этот ритуал к локальным правкам с уже определённым interaction concept.
17. Anti-slop — decision system, не визуальный стиль: genericity/templateability tests применяются к organizing logic и primary work surface, а не для изобретения нестандартных замен обычным platform controls.
18. Интеграция в существующий репозиторий обязана быть project-first: не переписывать `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `DESIGN.md`, локальные skills/agents/rules ради регистрации пакета; сначала inventory и authority map, затем native discovery, а semantic merge — только минимальный и обоснованный.

## Разработка агентов и промптов

Для создания или улучшения агентных систем использовать `build-agent-system`: цель и критерии → адаптивные вопросы → минимальная архитектура → промпты/контракты → испытания версии. Сохранять ответы и полномочия пользователя, различать происхождение кейса и его исход. Не выдавать синтетические примеры за успешные внедрения, структурную проверку за проверку поведения или проектный комплект за развёрнутую систему. UI/domain-навыки подключать по фактической задаче.

Готовые спецификации используют schema v3: блок `ontology` связывает предметную модель, роль-владельца, политику версий, критерии и условия пересмотра. Документная предметная модель отдельна от карты редакционных изменений; у учебника отдельные `subject_review` и `learning_review`. Для метеосравнений применять `profiles/meteo-workstation/PRODUCT_CONTRACT.md`; для перехода извлечения в рабочее назначение — `profiles/kafedra-planner/AUTHORITY_TRANSITIONS.md`. Не добавлять подтверждений сверх действующего мандата. Аудит без edit scope даёт рекомендации; ноль обоснованных замечаний допустим.

## Docomator profile

При работе с Docomator-подобным продуктом сначала проверить фактический проект. Для текущего Docomator canonical interaction spine — `Данные → Шаблон → Выпуск → Результат`; пространство — persistent context, а не дополнительный wizard step. Визуальный template editor организуется вокруг document canvas + contextual inspector; generation — вокруг exact composition/preflight/result; extraction — automatic-first с focused correction.

Конкретная реализация Docomator — local offline web UI. Использовать `offline-web-interface-engineering`, а не `qt-cpp-design-system`, если проект сам не изменил stack. Проверять 320/768/1440, 200% text zoom, keyboard/focus, light/dark, reduced motion, отсутствие page-level horizontal overflow и внешних runtime assets.

## Qt, Meteorological и Kafedra profiles (`profiles/`)

- `profiles/qt-desktop-ui/` + `qt-ui-ux-flows`: сквозные Qt Widgets/QML/C++ флоу (неблокирующий GUI-поток, revision tokens, `QAbstractItemModel`, рекомпозиция панелей, `Qt::Popup`/`QDockWidget`, нормализация `QWheelEvent`, HiDPI 100–200% и keyboard completeness).
- `profiles/meteo-workstation/` + `meteo-operational-flows`: оперативные метеорологические флоу для Qt/Qwt и offline WebUI карт (valid-time spine + derived `lead`, честные пропуски радара, граница `Факт | Nowcast | Прогноз`, zoom/LOD с гистерезисом, локальный per-layer retry, Qwt LOD с сохранением экстремумов, сравнение моделей/сеток и опасные явления).
- `profiles/kafedra-planner/`: документно-плановый workspace кафедры без переноса метео-семантик; внутри `kafedra-planner` локальные правила и GRACE имеют приоритет.
