# 告别 tsconfig.json 配置焦虑

每次新建 TypeScript 项目，你是不是都要面对 `tsconfig.json` 发愁？选项太多，组合太杂，抄来的配置也不确定对不对。

[`@total-typescript/tsconfig`](https://github.com/total-typescript/tsconfig) 是 Matt Pocock 基于他广受欢迎的 [TSConfig 速查表](https://www.totaltypescript.com/tsconfig-cheat-sheet) 打包的预设配置库。它把决策简化为 2-3 个问题，帮你直接选出最合适的配置。

## 安装

```bash
npm install --save-dev @total-typescript/tsconfig
```

## 核心思路

这个库的设计哲学很简单：不存在一个万能的 tsconfig，但通过回答几个问题就能锁定你需要的那个：

1. **你是否用 `tsc` 转译代码？**（还是用外部打包工具如 Vite、Webpack）
2. **代码是否运行在 DOM 中？**（浏览器 vs Node.js）
3. **你在构建什么？**（应用 / 库 / monorepo 中的库）

## 配置一览

### 使用外部打包工具（Vite、Remix、Astro、Nuxt 等）

大多数前端框架项目属于这一类：

```jsonc
{
  // 代码运行在 DOM 中：
  "extends": "@total-typescript/tsconfig/bundler/dom/app",             // 应用
  "extends": "@total-typescript/tsconfig/bundler/dom/library",         // 库
  "extends": "@total-typescript/tsconfig/bundler/dom/library-monorepo" // monorepo 中的库
}
```

```jsonc
{
  // 代码不运行在 DOM 中（如 Node.js）：
  "extends": "@total-typescript/tsconfig/bundler/no-dom/app",             // 应用
  "extends": "@total-typescript/tsconfig/bundler/no-dom/library",         // 库
  "extends": "@total-typescript/tsconfig/bundler/no-dom/library-monorepo" // monorepo 中的库
}
```

### 使用 tsc 转译

如果你直接用 `tsc` 将 `.ts` 编译成 `.js`：

```jsonc
{
  // 代码运行在 DOM 中：
  "extends": "@total-typescript/tsconfig/tsc/dom/app",
  "extends": "@total-typescript/tsconfig/tsc/dom/library",
  "extends": "@total-typescript/tsconfig/tsc/dom/library-monorepo"
}
```

```jsonc
{
  // 代码不运行在 DOM 中：
  "extends": "@total-typescript/tsconfig/tsc/no-dom/app",
  "extends": "@total-typescript/tsconfig/tsc/no-dom/library",
  "extends": "@total-typescript/tsconfig/tsc/no-dom/library-monorepo"
}
```

## 实际用法示例

一个典型的 React + Vite 项目，只需要这样配置：

```json
{
  "extends": "@total-typescript/tsconfig/bundler/dom/app",
  "compilerOptions": {
    "jsx": "react-jsx"
  }
}
```

一个 Node.js CLI 工具用 tsc 编译：

```json
{
  "extends": "@total-typescript/tsconfig/tsc/no-dom/app",
  "compilerOptions": {
    "outDir": "dist"
  }
}
```

就这么简单。继承预设后，你只需要覆盖少量项目特有的选项。

## 额外选项说明

这个库不覆盖的几个选项，需要你自行按需添加：

| 选项 | 说明 |
|------|------|
| `jsx` | JSX 项目需要设置，如 `"react-jsx"`、`"preserve"` |
| `outDir` | 使用 tsc 转译时，指定输出目录（如 `"dist"`） |
| 框架特有选项 | Next.js、Nuxt 等框架各自的特殊配置仍需手动设置 |

## 与 @tsconfig/bases 的区别

你可能见过另一个流行的包 [`@tsconfig/bases`](https://github.com/tsconfig/bases)。两者的区别在于：

- `@tsconfig/bases` 按运行时环境划分（node16、node20 等），提供一个通用的"推荐配置"
- `@total-typescript/tsconfig` 按**决策维度**划分（转译方式 × 运行环境 × 产物类型），更精确地匹配你的实际场景

Matt Pocock 的观点是：不存在一个适合所有人的"推荐配置"，根据项目类型选择才是正确的做法。

## 总结

| 场景 | 配置路径 |
|------|----------|
| Vite/React 应用 | `bundler/dom/app` |
| Next.js 应用 | `bundler/dom/app` |
| Node.js 应用（bundler） | `bundler/no-dom/app` |
| Node.js 应用（tsc） | `tsc/no-dom/app` |
| npm 库（浏览器） | `bundler/dom/library` |
| npm 库（Node.js） | `tsc/no-dom/library` |
| Monorepo 子包 | `*/*/library-monorepo` |

记住核心决策路径：**转译方式 → 运行环境 → 产物类型**，三步搞定。

## 参考

- [GitHub: total-typescript/tsconfig](https://github.com/total-typescript/tsconfig)
- [npm: @total-typescript/tsconfig](https://www.npmjs.com/package/@total-typescript/tsconfig)
- [TSConfig Cheat Sheet 原文](https://www.totaltypescript.com/tsconfig-cheat-sheet)