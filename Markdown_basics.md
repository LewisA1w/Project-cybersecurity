# 📘 Complete Markdown Cheatsheet

A comprehensive reference for **CommonMark + GitHub Flavored Markdown (GFM)** — from basics to advanced features.

---

## 📌 Table of Contents

* [Headings](#headings)
* [Text Formatting](#text-formatting)
* [Paragraphs & Line Breaks](#paragraphs--line-breaks)
* [Lists](#lists)
* [Links](#links)
* [Images](#images)
* [Blockquotes](#blockquotes)
* [Code](#code)
* [Tables](#tables)
* [Horizontal Rules](#horizontal-rules)
* [Escaping Characters](#escaping-characters)
* [HTML in Markdown](#html-in-markdown)
* [Task Lists](#task-lists)
* [Footnotes](#footnotes)
* [Definition Lists](#definition-lists)
* [Math](#math)
* [Diagrams (Mermaid)](#diagrams-mermaid)
* [Collapsible Sections](#collapsible-sections)
* [Badges](#badges)
* [Best Practices](#best-practices)
* [Markdown Variants](#markdown-variants)

---

## Headings

```md
# H1
## H2
### H3
#### H4
##### H5
###### H6
```

**Tips:**

* Use only one `#` (H1) per document
* Don’t skip heading levels

---

## Text Formatting

```md
*Italic* or _Italic_
**Bold** or __Bold__
***Bold Italic***
~~Strikethrough~~
```

---

## Paragraphs & Line Breaks

```md
This is a paragraph.

This is another paragraph.
```

Hard line break:

```md
Line one.  
Line two.
```

---

## Lists

### Unordered

```md
- Item
- Item
  - Nested item
```

### Ordered

```md
1. First
1. Second
1. Third
```

---

## Links

### Inline

```md
[OpenAI](https://openai.com)
```

### With Title

```md
[OpenAI](https://openai.com "AI Research")
```

### Reference Style

```md
[OpenAI][link]

[link]: https://openai.com
```

---

## Images

```md
![Alt text](image.png)
```

With title:

```md
![Alt text](image.png "Title")
```

---

## Blockquotes

```md
> This is a quote
>> Nested quote
```

---

## Code

### Inline Code

```md
Use `git status` to check state.
```

### Fenced Code Block

````md
```js
console.log("Hello World");
```
````

Supported languages include: `js`, `ts`, `python`, `bash`, `json`, `html`, `css`, `yaml`.

---

## Tables

```md
| Name | Age | Role |
|------|-----|------|
| Alex | 24  | Dev  |
| Sam  | 30  | PM   |
```

Alignment:

```md
| Left | Center | Right |
|:-----|:------:|------:|
| A    | B      | C     |
```

---

## Horizontal Rules

```md
---
```

or

```md
***
```

---

## Escaping Characters

```md
\*Not italic\*
\# Not a heading
```

---

## HTML in Markdown

```md
<p align="center">
  <img src="logo.png" width="200" />
</p>
```

⚠️ Platform dependent

---

## Task Lists (GFM)

```md
- [x] Completed task
- [ ] Pending task
```

---

## Footnotes (Platform Dependent)

```md
Here is a statement.[^1]

[^1]: This is the footnote.
```

---

## Definition Lists

```md
Term
: Definition of the term
```

---

## Math (LaTeX Style)

Inline:

```md
$E = mc^2$
```

Block:

```md
$$
a^2 + b^2 = c^2
$$
```

---

## Diagrams (Mermaid)

````md
```mermaid
graph TD
  A --> B
  B --> C
```
````

---

## Collapsible Sections (GitHub)

```md
<details>
<summary>Click to expand</summary>

Hidden content here.

</details>
```

---

## Badges

```md
![Build](https://img.shields.io/badge/build-passing-brightgreen)
```

---

## Best Practices

* Use blank lines around blocks
* Prefer fenced code blocks
* Use meaningful headings
* Be consistent with list markers
* Write one sentence per line for Git diffs

---

## Markdown Variants

| Variant                  | Usage            |
| ------------------------ | ---------------- |
| CommonMark               | Standard         |
| GitHub Flavored Markdown | GitHub           |
| Markdown Extra           | Documentation    |
| MDX                      | React + Markdown |

---

✅ End of Cheatsheet
