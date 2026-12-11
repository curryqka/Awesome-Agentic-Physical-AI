const form = document.querySelector("#filters");
const search = form.querySelector("input");
const domain = form.querySelector("select");
const count = form.querySelector("output");
const groups = [...document.querySelectorAll("#comparison tbody")];
const normalize = s => s.toLowerCase().replace(/[·–—-]/g, " ").replace(/\s+/g, " ").trim();
const entries = groups.map(group => {
  const [heading, ...rows] = group.rows;
  return {
    group,
    label: heading.querySelector("span"),
    items: rows.map(row => ({
      row,
      domain: row.cells[1].textContent,
      text: normalize([heading.textContent, ...[...row.cells].map(cell => cell.textContent)].join(" "))
    }))
  };
});
const total = entries.reduce((n, entry) => n + entry.items.length, 0);

function filterRows() {
  const terms = normalize(search.value).split(" ");
  let shown = 0;
  for (const { group, label, items } of entries) {
    let matches = 0;
    for (const item of items) {
      item.row.hidden = (domain.value !== "" && item.domain !== domain.value)
        || !terms.every(term => item.text.includes(term));
      if (!item.row.hidden) matches++;
    }
    group.hidden = matches === 0;
    label.textContent = "(" + matches + ")";
    shown += matches;
  }
  count.value = shown + " of " + total + " systems";
  document.querySelector("#empty").hidden = shown > 0;
}

form.addEventListener("input", filterRows);
form.addEventListener("reset", () => requestAnimationFrame(filterRows));
form.addEventListener("submit", event => event.preventDefault());
form.hidden = false;
filterRows();
