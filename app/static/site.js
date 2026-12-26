"use strict";

const $ = (selector, parent = document) => parent.querySelector(selector);
const all = (selector, parent = document) => [
  ...parent.querySelectorAll(selector),
];
const view = $("#view");
const viewer = $("#viewer");
const { settings, update, initial } = preferences;
let gallery = null;
let timer;

function syncCodeLanguage() {
  const language = settings.codeLanguage;
  const extensions = { python: "py", javascript: "js", typescript: "ts", java: "java", csharp: "cs", c: "c", cpp: "cpp" };
  const classLanguage = ["java", "csharp", "cpp"].includes(language);
  const filename = (classLanguage ? "Developer." : "developer.") + extensions[language];
  const editor = $(".editor");
  editor.dataset.codeLanguage = language;
  editor.setAttribute("aria-label", editor.dataset.editorLabel + " " + filename);
  $("[data-setting=codeLanguage]", editor).value = language;
  $("[data-code-filename]", editor).textContent = filename;
  $(".editor-file use", editor).setAttribute("href", "#i-" + language);
  const prelude = language === "c" ? [
    "struct Developer {",
    "    const char *name, *role, *color;",
    "    const char *theme, *language, *rgb;",
    "};",
  ] : [];
  $("[data-code-prelude]", editor).replaceChildren(...prelude.map((text) => {
    const line = document.createElement("span");
    line.className = text.startsWith("    ") ? "line indent-code" : "line";
    line.textContent = text.trimStart();
    return line;
  }));
  $("[data-code-prefix]", editor).textContent = language === "c" ? "struct Developer " : language === "cpp" ? "struct " : classLanguage ? "class " : language === "python" ? "" : "const ";
  $("[data-code-identifier]", editor).textContent = classLanguage ? "Developer" : "eduardo";
  $("[data-code-assignment]", editor).textContent = classLanguage ? " " : " = ";
  for (const field of all("[data-code-field]", editor)) {
    $("[data-code-type]", field).textContent = language === "java" ? "String " : language === "csharp" ? "string " : language === "cpp" ? "const char *" : "";
    $("[data-code-key]", field).textContent = language === "c" ? "." + field.dataset.codeField : classLanguage ? field.dataset.codeField : JSON.stringify(field.dataset.codeField);
    $("[data-code-separator]", field).textContent = classLanguage || language === "c" ? " = " : ": ";
    $("[data-code-terminator]", field).textContent = classLanguage ? ";" : ",";
  }
  $("[data-code-suffix]", editor).textContent =
    language === "typescript" ? " as const;" : ["javascript", "c", "cpp"].includes(language) ? ";" : "";
}

function syncControls() {
  syncCodeLanguage();
  $("input[type=color]").value = settings.color;
  $("[data-value=color]").textContent = settings.color;
  $("[data-value=theme]").textContent = settings.editorTheme;
  $("[data-setting=editorTheme]").value = settings.editorTheme;
  $("[data-theme-toggle]").setAttribute("aria-pressed", String(settings.theme === "dark"));
  const rgbSelect = $("[data-setting=rgb]");
  rgbSelect.value = settings.rgb ? "on" : "off";
  $("[data-value=rgb]").textContent = rgbSelect.selectedOptions[0].textContent;
  $("[data-reset]").hidden = settings.color === initial && settings.editorTheme === "dracula" && !settings.rgb && settings.codeLanguage === "python";
  for (const select of all("[data-setting=language]")) select.value = settings.language;
}

function switchLanguage(lang, focusSelector) {
  const previousLanguage = $("header").dataset.lang;
  if (previousLanguage === lang) return;
  const translation = $('template[data-translation="' + lang + '"]');
  const old = document.createDocumentFragment();
  const section = $(activeSection());
  const offset = section.getBoundingClientRect().top;
  old.append(...view.childNodes);
  view.append(translation.content);
  translation.content.append(old);
  translation.dataset.translation = previousLanguage;
  document.documentElement.lang = lang === "pt" ? "pt-BR" : lang;
  const header = $("header").dataset;
  document.title = header.title;
  $("[name=description]").content = header.description;
  if (["http:", "https:"].includes(location.protocol)) {
    const { sitePath, pagePaths } = document.documentElement.dataset;
    const path = (sitePath || "") + JSON.parse(pagePaths)[lang];
    history.replaceState(
      null,
      "",
      path + location.search + location.hash,
    );
  }
  syncControls();
  markActive();
  if (focusSelector) $(focusSelector).focus({ preventScroll: true });
  window.scrollBy({
    top: $("#" + section.id).getBoundingClientRect().top - offset,
    behavior: "instant",
  });
}

function activeSection() {
  if (scrollY + innerHeight >= document.documentElement.scrollHeight - 3) {
    const educationTop = $("#formacao").getBoundingClientRect().top;
    if (
      location.hash === "#formacao" &&
      educationTop >= $("header").offsetHeight - 2
    )
      return "#formacao";
    return "#contato";
  }
  const top = $("header").offsetHeight + Math.min(innerHeight * 0.28, 200);
  const current = all("main section")
    .filter((s) => s.getBoundingClientRect().top <= top)
    .pop();
  return "#" + (current?.id || "inicio");
}
function markActive() {
  const id = activeSection();
  for (const link of all("nav a")) {
    if (link.hash === id) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
}
function menu(open) {
  $("#navigation").classList.toggle("open", open);
  $("#menu").setAttribute("aria-expanded", String(open));
  if (open) $("nav a").focus();
}

function notify(message) {
  clearTimeout(timer);
  $("#notice").textContent = message;
  timer = setTimeout(() => ($("#notice").textContent = ""), 2300);
}
async function copyValue(button) {
  const content =
    button.dataset.copy === "email"
      ? $(".email a").textContent.trim()
      : all(".line")
          .map((line) => {
            const clone = line.cloneNode(true);
            all("input, select, svg", clone).forEach((el) => el.remove());
            return (
              (line.classList.contains("indent-code") ? "    " : "") +
              clone.textContent.replace(/\s*\n\s*/g, "").trim()
            );
          })
          .join("\n");
  try {
    await navigator.clipboard.writeText(content);
  } catch {
    const area = document.createElement("textarea");
    area.value = content;
    area.style.position = "fixed";
    area.style.top = "0";
    document.body.append(area);
    area.select();
    const copied = document.execCommand("copy");
    area.remove();
    button.focus({ preventScroll: true });
    if (!copied) {
      window.prompt(
        $("header").dataset.copyPrompt,
        content,
      );
      return;
    }
  }
  notify($("header").dataset.copied);
  const use = $("use", button);
  use.setAttribute("href", "#i-check");
  setTimeout(() => use.setAttribute("href", "#i-copy"), 1600);
}

function showPhoto(image) {
  const full = $("img", viewer);
  full.src = image.src;
  full.alt = image.alt;
  viewer.setAttribute("aria-label", image.alt);
  const controls = $(".controls", viewer);
  controls.replaceChildren();
  if (gallery)
    controls.append(...$(".controls", gallery).cloneNode(true).childNodes);
  controls.classList.toggle("flex", Boolean(gallery));
  controls.hidden = !gallery;
}
function step(container, direction) {
  const images = all("img", container);
  const index =
    (images.findIndex((i) => !i.hidden) + direction + images.length) %
    images.length;
  images.forEach((img, i) => (img.hidden = i !== index));
  $(".controls span", container).textContent =
    index + 1 + " / " + images.length;
  if (viewer.open) {
    const focus = document.activeElement.dataset.step;
    showPhoto(images[index]);
    if (focus) $('[data-step="' + focus + '"]', viewer).focus();
  }
}

const logoAnimations = new WeakMap();
function spinLogo(button) {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const image = $("img", button);
  if (logoAnimations.get(image)?.playState === "running") return;
  button.classList.add("is-spinning");
  const animation = image.animate(
    [{ transform: "rotateY(0deg)" }, { transform: "rotateY(360deg)" }],
    { duration: 950, easing: "cubic-bezier(.22,.61,.36,1)" },
  );
  logoAnimations.set(image, animation);
  animation.finished.finally(() => button.classList.remove("is-spinning"));
}
document.addEventListener("pointerover", (event) => {
  const button = event.target.closest("[data-logo-spin]");
  if (button && !button.contains(event.relatedTarget)) spinLogo(button);
});
document.addEventListener("focusin", (event) => {
  if (event.target.matches("[data-logo-spin]:focus-visible")) spinLogo(event.target);
});

document.addEventListener("click", (event) => {
  const el = event.target.closest("button, a, dialog");
  if (!event.target.closest("header") || el?.matches("header a")) menu(false);
  if (!el) return;
  if (el.matches("[data-logo-spin]")) spinLogo(el);
  if (el.id === "menu") menu(el.getAttribute("aria-expanded") === "false");
  if (el.matches("[data-theme-toggle]")) {
    update("theme", settings.theme === "dark" ? "light" : "dark");
    syncControls();
  }
  if (el.matches("[data-reset]")) {
    update("color", initial);
    update("editorTheme", "dracula");
    update("codeLanguage", "python");
    update("rgb", false);
    syncControls();
    $("input[type=color]").focus();
  }
  if (el.matches("[data-copy]")) copyValue(el);
  if (el.matches("[data-view]")) {
    gallery = el.closest("[data-gallery]");
    const close = $("[data-close]", viewer);
    close.setAttribute("aria-label", $("header").dataset.closeLabel);
    close.replaceChildren($("#menu svg:last-child").cloneNode(true));
    showPhoto($("img:not([hidden])", el));
    viewer.showModal();
  }
  if (el.matches("[data-step]"))
    step(el.closest("[data-gallery]") || gallery, Number(el.dataset.step));
  if (el.matches("[data-close]") || event.target === viewer) viewer.close();
});
document.addEventListener("input", ({ target }) => {
  if (target.type === "color") {
    update("color", target.value);
    syncControls();
  }
});
document.addEventListener("change", ({ target }) => {
  const key = target.dataset.setting;
  if (!key) return;
  update(key, key === "rgb" ? target.value === "on" : target.value);
  if (key === "language") {
    const focus = target.closest("header")
      ? "header select"
      : ".editor [data-setting=language]";
    switchLanguage(target.value, focus);
  } else syncControls();
});
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && $("#navigation").classList.contains("open")) {
    menu(false);
    $("#menu").focus();
  }
  if (
    viewer.open &&
    gallery &&
    ["ArrowLeft", "ArrowRight"].includes(event.key)
  ) {
    event.preventDefault();
    step(gallery, event.key === "ArrowLeft" ? -1 : 1);
  }
});
document.addEventListener("focusin", (e) => {
  if (!e.target.closest("header")) menu(false);
});
window.addEventListener("scroll", markActive, { passive: true });
window.addEventListener("resize", markActive);
window.addEventListener("hashchange", markActive);
switchLanguage(settings.language);
syncControls();
markActive();
