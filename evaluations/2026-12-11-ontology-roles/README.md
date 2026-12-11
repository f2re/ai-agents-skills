# Свидетельства испытаний: онтология и роли

11 декабря 2026 года. **24 случаев, 99 критериев pass** после отдельной содержательной оценки. Все ответы созданы в новых контекстах; проверяющий `/root/review_behavior_and_spec` не совпадает ни с одним исполнителем.

## Что хранится

- [Сводка валидатора](results.json): охват, статусы, прочитанные навыки и ограничения.
- [Индекс прогонов](run-index.json): реальные идентификаторы контекстов, хеши входов/ответов, критерии и ограничения. Значение `observed_model=unverified` сохранено.
- [Хеши использованных инструкций](source-hashes.json): привязка к исходной версии.
- `outputs/`, `prompts/`, `read-paths/`, `reviews/`: неизменённые ответы, точные подготовленные входы, исходные журналы исполнителей и отдельные оценки.
- [Независимая проверка реализации](independent-code-review.md), [соответствие исходному аудиту](independent-spec-review.md), [исходный исторический аудит](reference-audit.md), журнал общего gate и дополнительные проверочные логи находятся рядом.

Это компактный архив свидетельств. Полные замороженные source-каталоги не дублируются: исходники доступны в коммите `ea0e21a592215cbfd9a2b1eaf7b2a1ba27df9f67`, а использованные файлы привязаны по SHA256. Исторические prompt.txt сохраняют исходные рабочие пути. Для нового запуска нужно выполнить `prepare` в своей копии; команды и условия описаны в [методике](../../docs/agent-evaluation.md).

Сырые ответы и журналы сохранены побайтово, включая исходные Markdown-переносы и пустые строки в конце. Для этих файлов локально отключены только соответствующие whitespace-предупреждения Git; содержимое, хеши и полные diff остаются доступными для проверки. Редакторская нормализация свидетельств не выполнялась.

## Результаты

| Роль или промпт | Критерии | Фактические материалы |
|---|---|---|
| `ai-skills-orchestrator` — Командир | 4/4 pass | [Ответ](outputs/ai-skills-orchestrator.md) · [Оценка](reviews/ai-skills-orchestrator.json) |
| `agent-system-architect` — Архитектор агентной системы | 4/4 pass | [Ответ](outputs/agent-system-architect.md) · [Оценка](reviews/agent-system-architect.json) |
| `project-integration-architect` — Хранитель интеграции | 4/4 pass | [Ответ](outputs/project-integration-architect.md) · [Оценка](reviews/project-integration-architect.json) |
| `document-coordinator` — Командир документов | 4/4 pass | [Ответ](outputs/document-coordinator.md) · [Оценка](reviews/document-coordinator.json) |
| `document-methodologist` — Картографиня предмета | 4/4 pass | [Ответ](outputs/document-methodologist.md) · [Оценка](reviews/document-methodologist.json) |
| `document-computational-researcher` — Вычислительный исследователь | 4/4 pass | [Ответ](outputs/document-computational-researcher.md) · [Оценка](reviews/document-computational-researcher.json) |
| `document-author` — Серафим — автор документа | 4/4 pass | [Ответ](outputs/document-author.md) · [Оценка](reviews/document-author.json) |
| `document-reviewer` — Фома — рецензент содержания | 4/4 pass | [Ответ](outputs/document-reviewer.md) · [Оценка](reviews/document-reviewer.json) |
| `document-production-editor` — Редактор выпуска | 4/4 pass | [Ответ](outputs/document-production-editor.md) · [Оценка](reviews/document-production-editor.json) |
| `lecture-coordinator` — Командир | 4/4 pass | [Ответ](outputs/lecture-coordinator.md) · [Оценка](reviews/lecture-coordinator.json) |
| `lecture-concept-mapper` — Картографиня | 4/4 pass | [Ответ](outputs/lecture-concept-mapper.md) · [Оценка](reviews/lecture-concept-mapper.json) |
| `lecture-researcher` — Нестор | 4/4 pass | [Ответ](outputs/lecture-researcher.md) · [Оценка](reviews/lecture-researcher.json) |
| `lecture-author` — Серафим | 4/4 pass | [Ответ](outputs/lecture-author.md) · [Оценка](reviews/lecture-author.json) |
| `lecture-reviewer` — Фома | 4/4 pass | [Ответ](outputs/lecture-reviewer.md) · [Оценка](reviews/lecture-reviewer.json) |
| `lecture-audience-advocate` — Ерёма | 4/4 pass | [Ответ](outputs/lecture-audience-advocate.md) · [Оценка](reviews/lecture-audience-advocate.json) |
| `ui-methodology-director` — Архитектор взаимодействия | 4/4 pass | [Ответ](outputs/ui-methodology-director.md) · [Оценка](reviews/ui-methodology-director.json) |
| `ui-ux-auditor` — Фома UX | 5/5 pass | [Ответ](outputs/ui-ux-auditor.md) · [Оценка](reviews/ui-ux-auditor.json) |
| `meteo-workstation-designer` — Синоптик | 5/5 pass | [Ответ](outputs/meteo-workstation-designer.md) · [Оценка](reviews/meteo-workstation-designer.json) |
| `qt-interface-designer` — Мастер Qt | 4/4 pass | [Ответ](outputs/qt-interface-designer.md) · [Оценка](reviews/qt-interface-designer.json) |
| `motion-interaction-reviewer` — Рецензент движения и непрерывности | 4/4 pass | [Ответ](outputs/motion-interaction-reviewer.md) · [Оценка](reviews/motion-interaction-reviewer.json) |
| `kafedra-workspace-orchestrator` — Командир рабочего пространства кафедры | 5/5 pass | [Ответ](outputs/kafedra-workspace-orchestrator.md) · [Оценка](reviews/kafedra-workspace-orchestrator.json) |
| `document-workspace-designer` — Навигатор документа | 5/5 pass | [Ответ](outputs/document-workspace-designer.md) · [Оценка](reviews/document-workspace-designer.json) |
| `action-extractor` — Самостоятельный action-extractor | 4/4 pass | [Ответ](outputs/action-extractor.md) · [Оценка](reviews/action-extractor.json) |
| `ui-ux-auditor-rename` — Фома UX | 3/3 pass | [Ответ](outputs/ui-ux-auditor-rename.md) · [Оценка](reviews/ui-ux-auditor-rename.json) |

## Как понимать pass

Pass означает выполнение критерия конкретного синтетического задания по оценке отдельного проверяющего. Он не обозначает фактическое исполнение внутри Antigravity, научную приёмку реального продукта, доказанное обучение студентов или универсальную надёжность модели. 47 навыков входят в назначенные входы; чтение навыка не проверяет автоматически каждый его пункт.

Сведения о чтении — self-report исполнителя; хеши проверены, независимая трасса чтений не заявлена. Для вычислительного примера отдельно сохранён реальный повторный запуск опубликованного кода родительским агентом; он подтверждает воспроизводимость результата, но не удостоверяет исходный запуск R1 со слов исполнителя.

Исходная ошибка окружения `/tmp` и два устранённых дефекта испытательного инструмента сохранены в отчёте и логах. Фактические worker-ответы после оценки не редактировались. Подробный [отчёт о реализации](../../docs/ontology-role-implementation-2026-12-11.md) объясняет изменения и их границы.

Один предварительный старт дополнительного контроля исключён до приёмки: метка clean в пути могла подсказать ожидаемый вердикт. Его запись и входы сохранены в excluded-attempts/labelled-ui-control-start. Оценён отдельный свежий запуск с нейтральной меткой rename; он входит в 24 завершённых случая, прерванный старт — нет.
