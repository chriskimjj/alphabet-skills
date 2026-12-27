"use strict";

const korean = document.documentElement.lang === "ko";
const keys = [...document.querySelectorAll(".board button")];
const board = document.querySelector(".board img");
const pager = document.querySelector(".pager span");
const locale = document.querySelector(".locale");
const keyNames = keys.map(button => button.dataset.key);
let current = 0;

// Preload each view of the same six-key model. Only local images are fetched.
const views = keyNames.map(key => {
  const img = new Image();
  img.src = new URL("key-" + key + ".webp", board.src);
  return img;
});

function select(index, focus = false) {
  current = (index + keys.length) % keys.length;
  const key = keyNames[current];
  board.src = views[current].src;
  pager.textContent = (current + 1) + " / " + keys.length;
  keys.forEach((button, i) => {
    button.setAttribute("aria-pressed", String(i === current));
    document.getElementById(button.getAttribute("aria-controls")).hidden = i !== current;
  });
  if (focus) keys[current].focus({ preventScroll: true });
  const query = current ? "?key=" + key : "";
  locale.search = query;
  if (location.search !== query && location.protocol !== "file:") {
    history.replaceState(null, "", location.pathname + query + location.hash);
  }
}

keys.forEach((button, index) => {
  button.hidden = false;
  button.addEventListener("click", () => select(index));
});
for (const button of document.querySelectorAll("[data-step]")) {
  button.addEventListener("click", () => select(current + Number(button.dataset.step)));
}
document.querySelector(".pager").hidden = false;
document.querySelector(".hint").hidden = false;

const aliases = ["ㄱ", "ㄷ", "ㅜ", "ㅇ", "ㅎ", "ㅣ"];
document.querySelector(".demo").addEventListener("keydown", event => {
  if (event.altKey || event.metaKey || event.ctrlKey || event.isComposing) return;
  const key = event.key.toLowerCase();
  const index = Math.max(keyNames.indexOf(key), aliases.indexOf(key));
  const step = { arrowleft: -1, arrowright: 1, arrowup: -3, arrowdown: 3 }[key];
  if (index < 0 && !step) return;
  event.preventDefault();
  select(index >= 0 ? index : current + step, true);
});

const requested = new URLSearchParams(location.search).get("key");
select(Math.max(0, keyNames.indexOf(requested)));

const toast = document.querySelector(".toast");
let dismiss;
for (const button of document.querySelectorAll("[data-copy]")) {
  button.hidden = false;
  button.addEventListener("click", async () => {
    const target = document.getElementById(button.dataset.copy);
    try {
      await navigator.clipboard.writeText(target.textContent.trim());
      button.classList.add("copied");
      toast.textContent = korean ? "복사했어요" : "Copied";
      setTimeout(() => button.classList.remove("copied"), 1800);
    } catch {
      // A browser or permission setting may prevent clipboard access.
      const range = document.createRange();
      range.selectNodeContents(target);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      toast.textContent = korean ? "선택한 문장을 직접 복사하세요" : "Copy the selected text manually";
    }
    clearTimeout(dismiss);
    dismiss = setTimeout(() => { toast.textContent = ""; }, 2200);
  });
}
