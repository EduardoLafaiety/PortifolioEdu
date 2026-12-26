// Carregado antes da primeira pintura para evitar flashes de tema.
const preferences = (() => {
  const root = document.documentElement;
  const initial = root.dataset.default;
  let saved = {};
  try {
    saved = JSON.parse(localStorage.getItem("el.preferences")) || {};
  } catch {
    /* A página também funciona sem armazenamento. */
  }

  const settings = {
    theme: saved.theme === "light" ? "light" : "dark",
    editorTheme: saved.editorTheme === "dark" ? "dark" : "dracula",
    codeLanguage: ["python", "javascript", "typescript", "java", "csharp", "c", "cpp"].includes(saved.codeLanguage)
      ? saved.codeLanguage : "python",
    rgb: saved.rgb === true,
    color: /^#[0-9a-f]{6}$/i.test(saved.color) ? saved.color : initial,
    language:
      ["en", "es"].includes(root.lang)
        ? root.lang
        : ["pt", "en", "es"].includes(saved.language)
          ? saved.language
          : "pt",
  };

  function luminance(rgb) {
    return rgb
      .map((n) => n / 255)
      .map((c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4))
      .reduce((sum, c, i) => sum + c * [0.2126, 0.7152, 0.0722][i], 0);
  }
  function paint(color = settings.color) {
    const light = settings.theme === "light";
    const rgb = color.match(/\w\w/g).map((n) => parseInt(n, 16));
    let text = rgb;
    // Preserve a cor escolhida nos fundos e ajuste o contraste da tipografia.
    while (light ? luminance(text) > 0.137 : luminance(text) < 0.23) {
      text = text.map((c) => Math.round(light ? c * 0.92 : c * 0.92 + 20.4));
    }
    root.dataset.theme = settings.theme;
    root.dataset.editorTheme = settings.editorTheme;
    root.dataset.rgb = settings.rgb ? "on" : "off";
    root.style.setProperty("--accent", color);
    root.style.setProperty("--mark", "rgb(" + text.join(" ") + ")");
    root.style.setProperty("--ink", luminance(rgb) > 0.179 ? "#000" : "#fff");
    document.querySelector('[name="theme-color"]').content = light ? "#fafafa" : "#000000";
  }
  let rgbFrame = 0;
  const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)");

  function animateRgb(time) {
    const phase = time / 3500;
    const channels = [0, 2 * Math.PI / 3, 4 * Math.PI / 3]
      .map((offset) => Math.round(150 + 105 * Math.sin(phase + offset)));
    const color = "#" + channels.map((channel) => channel.toString(16).padStart(2, "0")).join("");
    paint(color);
    rgbFrame = requestAnimationFrame(animateRgb);
  }

  function render() {
    cancelAnimationFrame(rgbFrame);
    paint();
    if (settings.rgb && !reducedMotion.matches) {
      rgbFrame = requestAnimationFrame(animateRgb);
    }
  }

  function update(key, value) {
    settings[key] = value;
    render();
    try {
      localStorage.setItem("el.preferences", JSON.stringify(settings));
    } catch {}
  }
  reducedMotion.addEventListener("change", render);
  render();
  return { settings, update, initial };
})();
