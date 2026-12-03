---
type: audit-artifact
phase: plan
slug: corpus-diploma-2026-12-03-v4
generated_at: 2026-12-03T12:00:00-05:00
audited_document: corpus total (10 archivos)
audited_document_title: Informe, README, storytelling, modelos, arquitectura, alcance, automatización, espacio, mapas y referencias
language: es
level: diploma
preset: Standard
destination: reviews/corpus-diploma-2026-12-03-v4.md
previous_iterations:
  - reviews/corpus-diploma-2026-11-28.md
  - reviews/corpus-diploma-2026-11-28-v2.md
  - reviews/corpus-diploma-2026-12-02-v3.md
---

# Plan de auditoría — nivel licenciatura, pasada 4

Revisión completa del corpus tras las fases A–E del plan de corrección
(commits `2e84fc3`, `1d75744`, `59138a5`, `c2dd98a`, `8b3db12`, `1cf6b86`,
`0fe0df6`, `a2a9bff`, `806dac4`). Misma nómina de 10 archivos que v3 para
comparabilidad; re-ejecución completa E1–E3 y V1–V9 con criterios `diploma`,
subagentes **uno por uno** (instrucción del usuario).

## Qué cambió desde v3 (para que §0 lo registre)

- Fase A: KW `n=1.248` vs `modelo_candidatas=1.018`; Welch ejecutado sobre 1.506+21; `hp=76`/`mileage_km=593`; principal sin `hp` n=593 vs completo n=30; «siete regresores» + intercepto; anomalías p1–p99.
- Fase B: índice global, nota de numeración, 249 placeholders eliminados, fila suelta, ancla `cuadro-2` única, `6.1/6.2/6.3`, glosario, captions, `marcas_cuba.md`, `gaceta65` citado, Resolución 14 declarada.
- Fase C: `VERSIONES` con dependencias/Python real/`commit_resultados`, manifiesto ampliado, `PYTHONHASHSEED`, lockfile, snapshot semanal, `mkdocs --strict` OK.
- Fase D: 44→58 referencias [45]–[58]; citas en prosa 21→35 (35/23/58); `[19]`, `[31]`, `[41]` corregidos.
- Fase E: contacto (`telefonos`, `contact_info`, `seller_name`) excluido de `data/compacto` versionada; 13 carpetas temporales borradas; chunks LFS conservados; análisis declarado exploratorio.
- Salvedades que la auditoría debe verificar: historial de git sin purgar; snapshot Parquet íntegro pendiente; cadencia del snapshot semanal no automatizada; `python3` sin pandas; `~=` vs entorno.

## Criterio

Contar `— polarity:` en el forensic v4 y comparar con v3 (**59 positive / 49 neutral / 63 negative**). No se forcejea ningún hallazgo a `positive`: si la limitación es inherente, se declara.
