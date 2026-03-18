#!/usr/bin/env node

const fs = require("node:fs");
const path = require("node:path");

function outlinePython(lines) {
  const results = [];
  lines.forEach((line, index) => {
    const trimmed = line.trim();
    if (/^class\s+[A-Za-z_][A-Za-z0-9_]*/.test(trimmed)) {
      results.push({ line: index + 1, type: "class", text: trimmed });
    }
    if (/^def\s+[A-Za-z_][A-Za-z0-9_]*/.test(trimmed)) {
      results.push({ line: index + 1, type: "function", text: trimmed });
    }
  });
  return results;
}

function outlineJs(lines) {
  const results = [];
  lines.forEach((line, index) => {
    const trimmed = line.trim();
    if (/^class\s+[A-Za-z_][A-Za-z0-9_]*/.test(trimmed)) {
      results.push({ line: index + 1, type: "class", text: trimmed });
    }
    if (/^function\s+[A-Za-z_][A-Za-z0-9_]*/.test(trimmed)) {
      results.push({ line: index + 1, type: "function", text: trimmed });
    }
    if (/^(const|let|var)\s+[A-Za-z_][A-Za-z0-9_]*\s*=\s*\(/.test(trimmed)) {
      results.push({ line: index + 1, type: "callable", text: trimmed });
    }
  });
  return results;
}

function buildOutline(filePath) {
  const text = fs.readFileSync(filePath, "utf8");
  const lines = text.split(/\r?\n/);
  const ext = path.extname(filePath).toLowerCase();
  if (ext === ".py") {
    return outlinePython(lines);
  }
  return outlineJs(lines);
}

function main() {
  const target = process.argv[2];
  if (!target) {
    console.error("用法: node tools/tree_parser.js <file>");
    process.exit(1);
  }
  if (!fs.existsSync(target)) {
    console.error(`文件不存在: ${target}`);
    process.exit(1);
  }
  const outline = buildOutline(target);
  if (!outline.length) {
    console.log("未发现可识别的结构。若需要完整 AST，请额外安装 tree-sitter。");
    return;
  }
  outline.forEach((item) => {
    console.log(`${item.line}\t${item.type}\t${item.text}`);
  });
}

main();
