# My Blog

技术博客，使用纯 Markdown 管理文章。

## 目录结构

```
posts/
  ├── frontend/       # 前端 (React, Vue, CSS, Browser...)
  ├── backend/        # 后端 (Node.js, Go, Java, Database...)
  ├── devops/         # 运维部署 (Docker, CI/CD, Cloud...)
  ├── tools/          # 开发工具 (Git, IDE, CLI...)
  ├── architecture/   # 架构设计 (Design Patterns, System Design...)
  └── misc/           # 其他技术话题
templates/
  └── post-template.md
```

## 文章命名规则

`YYYY-MM-DD-article-slug.md`

示例: `2026-06-09-getting-started-with-rust.md`

## 文章格式

每篇文章使用 YAML frontmatter 记录元信息，正文使用 Markdown 撰写。详见 [模板](templates/post-template.md)。

## 语言 / Language

文章以中文或英文撰写，在 frontmatter 中通过 `lang` 字段标注。
