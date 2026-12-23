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
    color: /^#[0-9a-f]{6}$/i.test(saved.color) ? saved.color : initial,
    language:
      location.pathname === "/en"
        ? "en"
        : saved.language === "en"
          ? "en"
          : "pt",
  };

  function luminance(rgb) {
    return rgb
      .map((n) => n / 255)
      .map((c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4))
      .reduce((sum, c, i) => sum + c * [0.2126, 0.7152, 0.0722][i], 0);
  }
  function paint() {
    const light = settings.theme === "light";
    const rgb = settings.color.match(/\w\w/g).map((n) => parseInt(n, 16));
    let text = rgb;
    // Preserve a cor escolhida nos fundos e ajuste o contraste da tipografia.
    while (light ? luminance(text) > 0.137 : luminance(text) < 0.23) {
      text = text.map((c) => Math.round(light ? c * 0.92 : c * 0.92 + 20.4));
    }
    root.dataset.theme = settings.theme;
    root.style.setProperty("--accent", settings.color);
    root.style.setProperty("--mark", "rgb(" + text.join(" ") + ")");
    root.style.setProperty("--ink", luminance(rgb) > 0.179 ? "#000" : "#fff");
    document.querySelector('[name="theme-color"]').content = light
      ? "#fafafa"
      : "#000000";
  }
  function update(key, value) {
    settings[key] = value;
    paint();
    try {
      localStorage.setItem("el.preferences", JSON.stringify(settings));
    } catch {}
  }
  paint();
  return { settings, update, initial };
})();
