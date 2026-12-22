/* Project Salvage. The orbit is a sequence of orthographic Blender views.
   No analytics, remote scripts or image uploads. */
(() => {
  "use strict";
  const find = (id) => document.getElementById(id);
  const forAll = (selector, fn) => document.querySelectorAll(selector).forEach(fn);
  const press = (key, value) => forAll("[data-" + key + "]", (button) => {
    button.setAttribute("aria-pressed", String(button.dataset[key] === value));
  });
  const boatViews = {
    spin: "Drag the boat to turn it. Switch lengths to compare the same angle at the same scale.",
    beam: "Same-scale profile. The ten extra feet go into the middle of the hull. The bow, stern and house keep their shapes.",
    afloat: "The waterline, rig, lights and paint pattern are guesses. No draft or sea state is known from this illustration.",
    above: "The deck seen from above. Compare the space between the winch and the reel. The hatch location is a guess.",
    stern: "The intact propeller, trawl supports and cable runs are illustrative. The propeller is missing on the wreck.",
    deck: "A possible working deck with a winch, hatch and net reel. The actual equipment layout is unknown.",
    roof: "Look just above the two center windows for the small triangle. The larger radar, lights, antennas and horn are imagined.",
    hero: "A bow view of the boat. The framing adapts to its length. Choose Profile or Rotate for a fixed scale."
  };
  const wreckViews = {
    plan: ["Plan", "North is up. Positions follow NOAA’s sketch. The scattered fragments, sand and distance between pieces are illustrative."],
    hero: ["Oblique", "An angled view across the same model. The roof, overturned stern and reel stand clear of the sand. Their heights are uncertain."],
    house: ["Wheelhouse", "The model groups four openings around the front. Their placement on the wreck is uncertain. The small triangle is modeled near the roof edge. Check it against both photographs below."],
    plate: ["Hull", "Part of the hull projects from the sand. The extent of burial, the opening, the broken edges and the internal structure are uncertain."],
    stern: ["Stern", "NOAA describes an inverted stern with a bent shaft and no propeller. The amount of bending and the shape of the break are guesses."],
    gear: ["Reel", "Two end plates and a smaller divider suggest two bays. The drive, winding arrangement and real dimensions remain unknown."],
    door: ["Assumed entry", "The AI model puts an entrance at the back. Photos suggest possible side entrances. The arrangement remains unconfirmed."],
    helm: ["Helm", "A partial wheel and possible control levers. Their mountings and positions are illustrative. No maker, radio model or gear setting has been established."]
  };
  const orbit = (length, index) => "spin/" + length + "-" + String((index + 36) % 36).padStart(2, "0") + ".webp";
  // Only load adjacent frames for a visitor who has chosen to rotate.
  const nearby = new Map();
  function warm(src) {
    if (nearby.has(src)) return;
    const im = new Image();
    im.decoding = "async";
    im.fetchPriority = "low";
    im.src = src;
    nearby.set(src, im);
    if (nearby.size > 14) nearby.delete(nearby.keys().next().value);
  }
  // Preserve the old frame until the requested one is ready. A slower earlier
  // request must never overwrite a newer choice, including a length change.
  const requests = new WeakMap();
  function show(img, src, link, error, paint) {
    const pending = new Image();
    requests.set(img, pending);
    img.setAttribute("aria-busy", "true");
    error.hidden = true;
    pending.onload = () => {
      if (requests.get(img) !== pending) return;
      img.src = src;
      link.href = src;
      img.setAttribute("aria-busy", "false");
      paint();
    };
    pending.onerror = () => {
      if (requests.get(img) !== pending) return;
      img.setAttribute("aria-busy", "false");
      error.textContent = "This view could not load. The previous image is still shown. Select the view to try again.";
      error.hidden = false;
    };
    pending.src = src;
  }
  const turn = find("turn"), knob = find("turn-angle");
  let length = "65", view = "spin", index = 0;
  function renderBoat() {
    const rotating = view === "spin";
    const src = rotating ? orbit(length, index) : "views/" + length + "-" + view + ".webp";
    const angle = index * 10;
    const name = document.querySelector('[data-view="' + view + '"]').textContent;
    press("length", length);
    press("view", view);
    knob.value = String(index);
    knob.setAttribute("aria-valuetext", angle + " degrees from the starting view");
    find("angle").textContent = String(angle).padStart(3, "0") + "\u00b0";
    find("turn-controls").hidden = !rotating;
    turn.dataset.spin = rotating ? "on" : "off";
    const img = find("boat-img");
    show(img, src, find("enlarge"), find("boat-error"), () => {
      turn.toggleAttribute("data-afloat", view === "afloat");
      find("boat-size").textContent = length + " ft";
      const caption = find("boat-caption");
      if (caption.textContent !== boatViews[view]) caption.textContent = boatViews[view];
      img.alt = "AI reconstruction of the " + length + "-foot trawler. " +
        (rotating ? "Rotation " + angle + " degrees from the port bow." : name + " view.") +
        " A forward wheelhouse and open working deck with a reel at the stern.";
      if (rotating && !navigator.connection?.saveData) {
        for (const delta of [-1, 1, -2, 2]) warm(orbit(length, index + delta));
      }
    });
  }
  function rotate(to) {
    const pos = ((to % 36) + 36) % 36;
    if (index !== pos) { index = pos; renderBoat(); }
  }
  forAll("[data-length]", (btn) => btn.addEventListener("click", () => {
    length = btn.dataset.length;
    renderBoat();
  }));
  forAll("[data-view]", (btn) => btn.addEventListener("click", () => {
    view = btn.dataset.view;
    renderBoat();
  }));
  find("prev").addEventListener("click", () => rotate(index - 1));
  find("next").addEventListener("click", () => rotate(index + 1));
  knob.addEventListener("input", () => rotate(knob.valueAsNumber));
  let drag = null;
  turn.addEventListener("pointerdown", (e) => {
    if (view !== "spin" || e.target.closest("a") || e.button || !e.isPrimary) return;
    drag = {id: e.pointerId, start: index, x: e.clientX, step: turn.clientWidth / 36};
    turn.setPointerCapture(e.pointerId);
  });
  turn.addEventListener("pointermove", (e) => {
    if (view === "spin" && drag?.id === e.pointerId) rotate(drag.start + Math.round((e.clientX - drag.x) / drag.step));
  });
  turn.addEventListener("lostpointercapture", () => { drag = null; });

  const img = find("wreck-img"), pins = find("pins"), back = find("return");
  let lastPin;
  function choosePiece(key, source) {
    const [title, caption] = wreckViews[key];
    const plan = key === "plan";
    show(img, "views/site-" + key + ".webp", find("wreck-large"), find("site-error"), () => {
      press("piece", key);
      pins.hidden = !plan;
      back.hidden = plan;
      img.alt = "AI reconstruction. " + title + ". " + caption;
      find("site-caption").textContent = caption;
      find("site-name").textContent = title;
      if (source.dataset.go) {
        lastPin = source;
        back.focus({preventScroll: true});
      } else if (source === back) {
        (lastPin || document.querySelector('[data-piece="plan"]')).focus({preventScroll: true});
      } else {
        lastPin = null;
      }
    });
  }
  forAll("[data-piece],[data-go]", (btn) => btn.addEventListener("click", () => {
    choosePiece(btn.dataset.piece || btn.dataset.go, btn);
  }));
  back.addEventListener("click", () => choosePiece("plan", back));

  forAll(".compare", (mask) => {
    const slider = mask.querySelector("input");
    const buttons = mask.parentElement.querySelectorAll("[data-show]");
    function update(value) {
      slider.value = String(value);
      mask.style.setProperty("--cut", value + "%");
      mask.toggleAttribute("data-end", value === 0 || value === 100);
      slider.setAttribute("aria-valuetext", value + " percent NOAA photograph, " + (100 - value) + " percent AI model");
      buttons.forEach((btn) => btn.setAttribute("aria-pressed", String(Number(btn.dataset.show) === value)));
    }
    slider.addEventListener("input", () => update(slider.valueAsNumber));
    buttons.forEach((btn) => btn.addEventListener("click", () => update(Number(btn.dataset.show))));
    update(50);
  });
  document.body.classList.add("ready");
})();
