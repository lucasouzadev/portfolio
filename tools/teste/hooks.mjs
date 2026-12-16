// Resolve "three" e "three/addons/" para a cópia em src/dist/vendor, como o importmap do site.
import { pathToFileURL } from "node:url";
import path from "node:path";
const vendor = path.resolve(import.meta.dirname, "../../src/dist/vendor/three");
export async function resolve(specifier, context, next) {
  if (specifier === "three") return next(pathToFileURL(path.join(vendor, "three.module.min.js")).href, context);
  if (specifier.startsWith("three/addons/")) return next(pathToFileURL(path.join(vendor, "addons", specifier.slice(13))).href, context);
  return next(specifier, context);
}
