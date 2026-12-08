import { execFileSync } from "node:child_process";
import { readFileSync, writeFileSync } from "node:fs";
import path from "node:path";
import { parse, version as acornVersion } from "acorn";

const REQUIRED_ACORN_VERSION = "8.19.0";
const EXTENSIONS = [".js", ".mjs", ".cjs"];

function literalString(node) {
  return node && node.type === "Literal" && typeof node.value === "string"
    ? node.value
    : null;
}

function declaredNames(node, output = []) {
  if (!node) return output;

  if (node.type === "Identifier") {
    output.push(node.name);
  } else if (node.type === "RestElement") {
    declaredNames(node.argument, output);
  } else if (node.type === "AssignmentPattern") {
    declaredNames(node.left, output);
  } else if (node.type === "ArrayPattern") {
    for (const item of node.elements) declaredNames(item, output);
  } else if (node.type === "ObjectPattern") {
    for (const item of node.properties) {
      if (item.type === "RestElement") declaredNames(item.argument, output);
      else declaredNames(item.value, output);
    }
  }

  return output;
}

export function resolveLocal(specifier, importer, knownFiles) {
  if (!specifier.startsWith(".")) return null;

  const base = path.posix.normalize(
    path.posix.join(path.posix.dirname(importer), specifier)
  );

  const candidates = [
    base,
    ...EXTENSIONS.map((ext) => base + ext),
    ...EXTENSIONS.map((ext) => path.posix.join(base, "index" + ext))
  ];

  return candidates.find((candidate) => knownFiles.has(candidate)) ?? null;
}

export function analyzeSource(source, file) {
  const ast = parse(source, {
    ecmaVersion: "latest",
    sourceType: "module",
    allowHashBang: true
  });

  const imports = [];
  const exports = new Set();
  const exportStars = [];
  const dynamicImports = [];
  const commonJsRequires = [];

  for (const node of ast.body) {
    if (node.type === "ImportDeclaration") {
      imports.push({
        kind: "static_import",
        specifier: node.source.value,
        importedNames: node.specifiers.map((item) => {
          if (item.type === "ImportDefaultSpecifier") return "default";
          if (item.type === "ImportNamespaceSpecifier") return "*";
          return item.imported.name ?? item.imported.value;
        })
      });
    }

    if (node.type === "ExportAllDeclaration") {
      exportStars.push(node.source.value);
      imports.push({
        kind: "export_all",
        specifier: node.source.value,
        importedNames: []
      });
    }

    if (node.type === "ExportNamedDeclaration") {
      if (node.source) {
        imports.push({
          kind: "named_re_export",
          specifier: node.source.value,
          importedNames: node.specifiers.map(
            (item) => item.local.name ?? item.local.value
          )
        });
      }

      if (node.declaration) {
        const declaration = node.declaration;
        if (declaration.id?.name) exports.add(declaration.id.name);

        if (declaration.type === "VariableDeclaration") {
          for (const item of declaration.declarations) {
            for (const name of declaredNames(item.id)) exports.add(name);
          }
        }
      }

      for (const item of node.specifiers) {
        exports.add(item.exported.name ?? item.exported.value);
      }
    }

    if (node.type === "ExportDefaultDeclaration") {
      exports.add("default");
    }
  }

  function walk(node) {
    if (!node || typeof node !== "object") return;

    if (node.type === "ImportExpression") {
      const specifier = literalString(node.source);
      dynamicImports.push({
        specifier,
        dynamic: specifier === null
      });
    }

    if (
      node.type === "CallExpression" &&
      node.callee?.type === "Identifier" &&
      node.callee.name === "require"
    ) {
      const specifier = literalString(node.arguments[0]);
      commonJsRequires.push({
        specifier,
        dynamic: specifier === null
      });
    }

    for (const [key, value] of Object.entries(node)) {
      if (key === "start" || key === "end") continue;
      if (Array.isArray(value)) {
        for (const child of value) {
          if (child && typeof child.type === "string") walk(child);
        }
      } else if (value && typeof value.type === "string") {
        walk(value);
      }
    }
  }

  walk(ast);

  return {
    file,
    imports,
    exports: [...exports].sort(),
    exportStars,
    dynamicImports,
    commonJsRequires
  };
}

export function analyzeFiles(root, files) {
  const knownFiles = new Set(files);
  const modules = [];
  const parseErrors = [];

  for (const file of files) {
    try {
      const source = readFileSync(path.join(root, file), "utf8");
      modules.push(analyzeSource(source, file));
    } catch (error) {
      parseErrors.push({
        file,
        error: String(error.message ?? error)
      });
    }
  }

  const moduleByFile = new Map(modules.map((item) => [item.file, item]));
  const unresolved = [];
  const missingNamedExports = [];
  const nonLiteralReferences = [];

  for (const module of modules) {
    const references = [
      ...module.imports,
      ...module.dynamicImports.map((item) => ({
        kind: "dynamic_import",
        specifier: item.specifier,
        dynamic: item.dynamic
      })),
      ...module.commonJsRequires.map((item) => ({
        kind: "commonjs_require",
        specifier: item.specifier,
        dynamic: item.dynamic
      }))
    ];

    for (const reference of references) {
      if (reference.dynamic || !reference.specifier) {
        nonLiteralReferences.push({
          file: module.file,
          kind: reference.kind
        });
        continue;
      }

      const target = resolveLocal(reference.specifier, module.file, knownFiles);
      if (!reference.specifier.startsWith(".")) continue;

      if (!target) {
        unresolved.push({
          file: module.file,
          specifier: reference.specifier,
          kind: reference.kind
        });
        continue;
      }

      const targetModule = moduleByFile.get(target);
      if (!targetModule) continue;

      for (const imported of reference.importedNames ?? []) {
        if (imported === "*" || imported === "default") {
          if (imported === "default" && !targetModule.exports.includes("default")) {
            missingNamedExports.push({
              file: module.file,
              target,
              imported: "default"
            });
          }
          continue;
        }

        if (!targetModule.exports.includes(imported)) {
          missingNamedExports.push({
            file: module.file,
            target,
            imported
          });
        }
      }
    }
  }

  return {
    mode: "ACORN_AST_STATIC_IMPORT_EXPORT_AUDIT",
    acorn_version: acornVersion,
    files_scanned: modules.length,
    parse_failures: parseErrors,
    unresolved_local_references: unresolved,
    missing_named_exports: missingNamedExports,
    non_literal_references: nonLiteralReferences,
    modules
  };
}

function main() {
  if (acornVersion !== REQUIRED_ACORN_VERSION) {
    throw new Error(
      `Expected Acorn ${REQUIRED_ACORN_VERSION}; found ${acornVersion}`
    );
  }

  const args = process.argv.slice(2);
  const valueAfter = (flag) => {
    const index = args.indexOf(flag);
    return index >= 0 ? args[index + 1] : null;
  };

  const root = path.resolve(valueAfter("--root") ?? ".");
  const expectedCommit = valueAfter("--expected-commit");
  const jsonOut = valueAfter("--json-out") ??
    "javascript_ast_import_export_audit_v1.json";
  const mdOut = valueAfter("--md-out") ??
    "javascript_ast_import_export_audit_v1.md";

  const actualCommit = execFileSync(
    "git", ["-C", root, "rev-parse", "HEAD"], { encoding: "utf8" }
  ).trim();

  if (expectedCommit && actualCommit !== expectedCommit) {
    throw new Error(
      `Commit mismatch: expected ${expectedCommit}, found ${actualCommit}`
    );
  }

  const tracked = execFileSync(
    "git", ["-C", root, "ls-files", "-z"], { encoding: "utf8" }
  ).split("\0").filter(Boolean);

  const files = tracked.filter((file) =>
    EXTENSIONS.includes(path.posix.extname(file))
  );

  const report = analyzeFiles(root, files);
  report.commit = actualCommit;
  report.expected_commit = expectedCommit ?? null;

  writeFileSync(
    path.join(root, jsonOut),
    JSON.stringify(report, null, 2) + "\n"
  );

  const markdown = [
    "# JavaScript AST Import/Export Audit",
    "",
    `- Commit: \`${actualCommit}\``,
    `- Acorn: \`${acornVersion}\``,
    `- Files parsed: ${report.files_scanned}`,
    `- Parse failures: ${report.parse_failures.length}`,
    `- Unresolved local references: ${report.unresolved_local_references.length}`,
    `- Missing named exports: ${report.missing_named_exports.length}`,
    `- Non-literal references: ${report.non_literal_references.length}`,
    "",
    "## Parse failures",
    ...report.parse_failures.map((item) => `- ${item.file}: ${item.error}`),
    "",
    "## Unresolved local references",
    ...report.unresolved_local_references.map(
      (item) => `- ${item.file} -> ${item.specifier} (${item.kind})`
    ),
    "",
    "## Missing named exports",
    ...report.missing_named_exports.map(
      (item) => `- ${item.file} imports ${item.imported} from ${item.target}`
    ),
    "",
    "## Non-literal references",
    ...report.non_literal_references.map(
      (item) => `- ${item.file} (${item.kind})`
    ),
    ""
  ].join("\n");

  writeFileSync(path.join(root, mdOut), markdown);
  console.log(markdown);
}

if (import.meta.url === `file://${process.argv[1]}`) {
  main();
}
