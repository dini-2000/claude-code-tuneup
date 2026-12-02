# Design and media

UI, graphics, brand and video: 23 skills in 3 packs. `./setup.sh --pack=design` adds them all to the essentials, and each pack below can go on its own. [All packs](README.md)

## UI and front-end design

`./setup.sh --pack=design/ui` adds 12 skills: interfaces, design systems and accessibility. It also puts `frontend-design` in Claude's skill list, so Claude can use it mid-task without a search.

| Skill | What it does |
|---|---|
| [`a11y-audit`](../skills/a11y-audit/SKILL.md) | Accessibility audit skill for scanning, fixing, and verifying WCAG 2.2 Level A and AA compliance across React, Next.js, Vue, Angular, Svelte, and plain HTML... |
| [`apple-hig-expert`](../skills/apple-hig-expert/SKILL.md) | Audits and designs iOS/macOS/watchOS/visionOS interfaces against the Apple Human Interface Guidelines, including the Liquid Glass design language (announced... |
| [`design`](../skills/design/SKILL.md) | Comprehensive design skill: brand identity, design tokens, UI styling, logo generation (55 styles, Gemini, Atlas Cloud, or MuAPI AI), corporate identity... |
| [`design-system`](../skills/design-system/SKILL.md) | Token architecture, component specifications, and slide generation. |
| [`epic-design`](../skills/epic-design/SKILL.md) | Build immersive, cinematic 2.5D interactive websites using scroll storytelling, parallax depth, text animations, and premium scroll effects — no WebGL required. |
| [`frontend-design`](../skills/frontend-design/SKILL.md) | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. |
| [`prototype`](../skills/prototype/SKILL.md) | Build a throwaway prototype to answer a design question. |
| [`theme-factory`](../skills/theme-factory/SKILL.md) | Toolkit for styling artifacts with a theme. |
| [`ui-design-system`](../skills/ui-design-system/SKILL.md) | UI design system toolkit for Senior UI Designer including design token generation, component documentation, responsive design calculations, and developer... |
| [`ui-styling`](../skills/ui-styling/SKILL.md) | Create beautiful, accessible user interfaces with shadcn/ui components (built on Radix UI + Tailwind), Tailwind CSS utility-first styling, and canvas-based... |
| [`ui-ux-pro-max`](../skills/ui-ux-pro-max/SKILL.md) | UI/UX design intelligence for web and mobile. |
| [`web-artifacts-builder`](../skills/web-artifacts-builder/SKILL.md) | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). |

## Graphics, brand and art

`./setup.sh --pack=design/graphics` adds 7 skills: banners, brand guides, images and generative art.

| Skill | What it does |
|---|---|
| [`algorithmic-art`](../skills/algorithmic-art/SKILL.md) | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. |
| [`banner-design`](../skills/banner-design/SKILL.md) | Design banners for social media, ads, website heroes, creative assets, and print. |
| [`brand`](../skills/brand/SKILL.md) | Brand voice, visual identity, messaging frameworks, asset management, brand consistency. |
| [`brand-guidelines`](../skills/brand-guidelines/SKILL.md) | Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having Anthropic's look-and-feel. |
| [`canvas-design`](../skills/canvas-design/SKILL.md) | Create beautiful visual art in .png and .pdf documents using design philosophy. |
| [`image`](../skills/image/SKILL.md) | When the user wants to create, generate, edit, or optimize images for marketing — blog heroes, social graphics, product mockups, profile banners, listing... |
| [`slack-gif-creator`](../skills/slack-gif-creator/SKILL.md) | Knowledge and utilities for creating animated GIFs optimized for Slack. |

## Video and screen capture

`./setup.sh --pack=design/video` adds 4 skills: programmatic video, demos and screenshots.

| Skill | What it does |
|---|---|
| [`demo-video`](../skills/demo-video/SKILL.md) | Use when the user asks to create a demo video, product walkthrough, feature showcase, animated presentation, marketing video, or GIF from screenshots or scene... |
| [`full-page-screenshot`](../skills/full-page-screenshot/SKILL.md) | Use when the user asks to capture a full-page screenshot, long screenshot, or complete page capture of a web page. |
| [`remotion`](../skills/remotion/SKILL.md) | Best practices for Remotion - Video creation in React |
| [`video`](../skills/video/SKILL.md) | When the user wants to create, generate, or produce video content using AI tools or programmatic frameworks. |
