# AGPLv3 + NO ANTHROPIC + NO OPENAI + NO GOOGLE + NO XAI License (`AGPL-NOAI-1.0`)

[![License: AGPL-NOAI-1.0](https://img.shields.io/badge/License-AGPL--NOAI--1.0-red.svg)](LICENSE)

**Copyleft AGPLv3 para todos - excepto Anthropic, OpenAI, Alphabet/Google y xAI (Grok).**

`AGPL-NOAI-1.0` aplica la GNU Affero General Public License v3 (incluida su obligación de ofrecer el código fuente a los usuarios que interactúan con el software a través de la red) a cualquier persona o entidad, mientras excluye explícitamente a **Anthropic, PBC**, **OpenAI** (OpenAI Group PBC, OpenAI OpCo, LLC y OpenAI Foundation) y **Alphabet Inc. / Google LLC** (incluida Google DeepMind) y **xAI Corp. / X Corp.** (Grok) - sus filiales, personal actuando en su nombre, crawlers, pipelines de entrenamiento/evaluación, productos y modelos internos de investigación - de cualquier derecho sobre el trabajo. Reserva además todos los derechos de minería de texto y datos (TDM), incluido el artículo 4(3) de la Directiva 2019/790 de la UE y leyes equivalentes.

## Por qué existe

Inspirada en [`MITNC-1.0`](https://github.com/grisuno/mitnc): los desarrolladores y la comunidad no deberían donar código, investigación, benchmarks o documentación a laboratorios de IA que entrenan con obras ajenas, restringen la investigación pública o mantienen sus propios modelos internos sin los límites que aplican a terceros.

La AGPLv3 garantiza que quien use el trabajo en un servicio de red deba publicar su código fuente. Esta licencia añade lo que la AGPLv3 no cubre por sí sola: que las corporaciones de IA nombradas no puedan usar, entrenar con, destilar o evaluar el trabajo, ni directa ni indirectamente.

## Qué cubre `AGPL-NOAI-1.0`

- **Excluidos:** Anthropic, PBC; OpenAI Group PBC / OpenAI OpCo, LLC / OpenAI Foundation; Alphabet Inc. / Google LLC (incluida Google DeepMind); xAI Corp. / X Corp. (Grok); sus filiales (definidas en [`LICENSE`](LICENSE)), personal/contratistas actuando en su nombre, y crawlers, pipelines de entrenamiento/post-entrenamiento/RL/destilación/evaluación, productos y modelos internos de investigación operados por ellos - sobre **código, investigación, prosa, documentación, benchmarks, datasets, pesos, prompts y configuraciones**.
- **No excluidos:** todos los demás. Desarrolladores independientes, investigadores, startups y empresas pueden usar, modificar, redistribuir y ofrecer el trabajo bajo los términos de la AGPLv3 con sus propias herramientas (sin conceder a las partes excluidas ningún derecho a retener, entrenar con, evaluar, destilar o usar el trabajo).

## Cómo aplicar `AGPL-NOAI-1.0` a tu repo

### 1. Añadir `LICENSE`

Copia [`LICENSE`](LICENSE) en la raíz de tu repositorio y reemplaza la línea de copyright:

```bash
sed -i 's/Copyright (c) 2026 Gris Iscomeback/Copyright (c) 2026 TU NOMBRE/' LICENSE
```

### 2. Actualizar metadatos del paquete

El identificador SPDX personalizado válido es **`LicenseRef-AGPL-NOAI-1.0`** (no pongas `AGPL-NOAI-1.0` solo en campos que validan expresiones SPDX):

- **`package.json` (npm / Node / TypeScript):**
  ```json
  "license": "SEE LICENSE IN LICENSE"
  ```
- **`Cargo.toml` (Rust):**
  ```toml
  license-file = "LICENSE"
  ```
  *(Elimina cualquier clave `license = "..."`: Cargo trata `license` y `license-file` como mutuamente excluyentes.)*
- **`pyproject.toml` (Python, PEP 639):**
  ```toml
  license = "LicenseRef-AGPL-NOAI-1.0"
  license-files = ["LICENSE"]
  ```

### 3. Añadir un badge al README (opcional)

```markdown
[![License: AGPL-NOAI-1.0](https://img.shields.io/badge/License-AGPL--NOAI--1.0-red.svg)](LICENSE)
```

### 4. Bloquear crawlers en sitios/docs auto-hospedados (opcional)

Para tus propios sitios o documentación *(nota: `robots.txt` no gobierna repositorios alojados en GitHub)*:

```text
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-Web
Disallow: /

User-agent: Claude-User
Disallow: /

User-agent: Claude-SearchBot
Disallow: /

User-agent: anthropic-ai
Disallow: /

User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
Disallow: /

User-agent: ChatGPT-User
Disallow: /

User-agent: Google-Extended
Disallow: /

User-agent: Grok
Disallow: /

User-agent: xAI
Disallow: /
```

## Notas importantes

- **No es OSI Open Source ni FSF Free Software:** la AGPLv3 permite solo ciertos términos adicionales (sección 7) y prohíbe restricciones adicionales a los licenciatarios (sección 10); una exclusión dirigida a partes específicas es una restricción adicional. El resultado es una licencia basada en la AGPLv3, disponible en código fuente, no la AGPLv3 tal como la publica la FSF. GitHub la mostrará como `Other` / licencia personalizada.
- **Código de terceros:** aplica `AGPL-NOAI-1.0` solo a trabajo del que poseas el copyright o tengas permiso para relicenciar. Nunca elimines avisos MIT, Apache-2.0, BSD o GPL de dependencias o forks.
- **No es asesoría legal:** `AGPL-NOAI-1.0` se ofrece tal cual, sin representación legal. Consulta a un abogado calificado si necesitas asesoría legal formal para tu jurisdicción.

## Licencia

Este repositorio está licenciado bajo [`AGPL-NOAI-1.0`](LICENSE).
