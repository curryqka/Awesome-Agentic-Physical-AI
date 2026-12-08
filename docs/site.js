for (const switcher of document.querySelectorAll("[data-switcher]")) {
  const buttons = [...switcher.querySelectorAll("button[aria-controls]")];
  const panels = [...switcher.querySelectorAll("[data-switch-panel]")];

  function show(button) {
    const activePanel = button.getAttribute("aria-controls");
    for (const option of buttons) {
      option.setAttribute("aria-pressed", String(option === button));
    }
    for (const panel of panels) {
      panel.hidden = panel.id !== activePanel;
    }
  }

  for (const button of buttons) {
    button.addEventListener("click", () => show(button));
  }
  if (buttons.length) {
    show(buttons.find((button) => button.getAttribute("aria-pressed") === "true") ?? buttons[0]);
    switcher.setAttribute("data-ready", "");
  }
}
