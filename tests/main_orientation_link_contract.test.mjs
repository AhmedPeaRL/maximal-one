import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

test(
  "Main Orientation link remains project-relative",
  async () => {
    const html = await readFile(
      new URL("../index.html", import.meta.url),
      "utf8"
    );

    assert.match(
      html,
      /href=["']\.\/orientation\/["']/
    );

    assert.doesNotMatch(
      html,
      /href=["']\/orientation\/["']/
    );
  }
);
