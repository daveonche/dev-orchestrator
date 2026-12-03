# Architecture Design Consolidated Rules

1. Focus on core scaffolding decisions that are hard to change later.
2. Never assume a specific application type (UI/CLI/Service); confirm with the user first.
3. Always compare at least two structurally distinct shapes before selecting one (design-twice).
4. Screen the selected shape against all eight architecture red flags before closing `[STEP 3]`.
5. Document realistic failure modes, data flow edge paths (nil, empty, error), concrete security boundaries, and rollback posture.
6. Explicitly list what is **NOT in scope** in the architecture document.
7. Complete all planning before implementation and generate all files in `/code` mode only.
8. Never embed Mermaid diagram source in documentation markdown; always render and link PNG images using `mmdc -p /home/puppeteer-config.json`.
9. Wait for explicit mode changes and never skip `[STOP]` points.
10. Loop for feedback until explicit `proceed` is received at each planning step.
