(() => {
  "use strict";

  const flowers = [
    {
      slug: "lavender-bouquet",
      name: "Lavender Bouquet",
      filename: "lavender_bouquet.py",
      kind: "lavender",
      palette: ["#17241d", "#9b7bdb", "#dfcbff", "#d8bf83", "#738d63", "#4b557f"],
      description: "A lavender bunch in violet mist, gathered with a little twine and a paper tag.",
      caption: "Tiny florets rise one by one, then sway together in the evening air.",
    },
    {
      slug: "sunflower-bouquet",
      name: "Sunflower Bouquet",
      filename: "sunflower_bouquet.py",
      kind: "sunflower",
      palette: ["#292015", "#e5a331", "#ffe49a", "#d2a456", "#8a9a52", "#9e7650"],
      description: "Golden sunflowers tucked into a folded paper wrap, warm as a late summer afternoon.",
      caption: "Each little seed catches the light as the blooms turn toward the sun.",
    },
    {
      slug: "starlit-roses",
      name: "Starlit Roses",
      filename: "starlit_roses.py",
      kind: "rose",
      palette: ["#1b1726", "#bb6680", "#f7c2d0", "#e2a57c", "#526c53", "#88718f"],
      description: "Velvety roses and satin ribbon, gathered beneath a sky full of small stars.",
      caption: "A ribbon of light circles the roses; petals open in its wake.",
    },
    {
      slug: "lily-of-the-valley",
      name: "Lily of the Valley",
      filename: "lily_of_the_valley.py",
      kind: "bells",
      palette: ["#1b2824", "#d9dfb1", "#fff6d8", "#d8bf83", "#7e9a69", "#9d9c8d"],
      description: "A delicate spray of bell-shaped flowers, caught in a soft beam of honeyed light.",
      caption: "One falling spark rings the little bells in a wave.",
    },
    {
      slug: "butterfly-blossoms",
      name: "Butterfly Blossoms",
      filename: "butterfly_blossoms.py",
      kind: "butterfly",
      palette: ["#211c24", "#e3b8a5", "#fff0ce", "#d9b676", "#77866c", "#b79c8b"],
      description: "Champagne-colored blossoms and sheer ribbon, with a few bright wings nearby.",
      caption: "A butterfly lands; where it rests, another blossom opens.",
    },
    {
      slug: "luminous-peonies",
      name: "Luminous Peonies",
      filename: "luminous_peonies.py",
      kind: "luminous",
      palette: ["#211523", "#df80a6", "#ffd4e5", "#f2b4c8", "#6e8e70", "#755177"],
      description: "Translucent pink peonies traced with threads of light against the dark.",
      caption: "Fine glowing lines sketch each petal before color fills the center.",
    },
    {
      slug: "peony-bouquet",
      name: "Peony Bouquet",
      filename: "peony_bouquet.py",
      kind: "peony",
      palette: ["#26171e", "#da7085", "#ffd4cb", "#e7a3a1", "#657957", "#b37979"],
      description: "Full pink peonies wrapped in soft salmon paper, with petals floating around them.",
      caption: "The blooms draw in like a breath, then open into the light again.",
    },
    {
      slug: "daisy-bouquet",
      name: "Daisy Bouquet",
      filename: "daisy_bouquet.py",
      kind: "daisy",
      palette: ["#1b241b", "#eee4c8", "#fff6d3", "#e4b942", "#7f9b56", "#b39877"],
      description: "A little gathering of bright daisies tied with a champagne-colored ribbon.",
      caption: "The centers warm to gold, then the petals wake with the morning.",
    },
    {
      slug: "ribbon-heart",
      name: "Ribbon Heart",
      filename: "ribbon_heart.py",
      kind: "heart",
      palette: ["#241421", "#ed72ab", "#ffd1e9", "#e9a7be", "#778268", "#83516e"],
      description: "A heart-shaped tangle of rose-pink ribbons and tiny drifting lights.",
      caption: "The glow gathers slowly, like a small wish finding its shape.",
    },
    {
      slug: "kokina-bouquet",
      name: "Kokina Bouquet",
      filename: "kokina_bouquet.py",
      kind: "kokina",
      palette: ["#18232a", "#c94f59", "#f9d8d7", "#e3b96f", "#71886a", "#927b70"],
      description: "Bright red kokina berries, evergreen leaves and a small winter-red bow.",
      caption: "A dusting of frost melts away as the berries glow from within.",
    },
    {
      slug: "opal-tulips",
      name: "Opal Tulips",
      filename: "opal_tulips.py",
      kind: "opal",
      palette: ["#1a1d2b", "#bc8bdd", "#e5deff", "#8bd9dc", "#6f936d", "#8a6e9d"],
      description: "Tulips with a mother-of-pearl shimmer, shifting from lilac to blue and peach.",
      caption: "A wash of color travels from the stem to each open petal.",
    },
    {
      slug: "moonlit-sakura",
      name: "Moonlit Sakura",
      filename: "moonlit_sakura.py",
      kind: "sakura",
      palette: ["#1b1728", "#de9bc8", "#fff0ee", "#c8a4e6", "#75876b", "#765879"],
      description: "Blush-pink cherry blossoms gathered beneath a quiet, pale moon.",
      caption: "Five-petal blooms turn open while a few petals drift past.",
    },
    {
      slug: "tulip-bouquet",
      name: "Tulip Bouquet",
      filename: "tulip_bouquet.py",
      kind: "tulip",
      palette: ["#241b1d", "#dc718d", "#ffe2c5", "#f1bd82", "#708c5c", "#aa806d"],
      description: "Pink tulips rising from cream paper, held together with a soft ribbon.",
      caption: "The stems sway as the buds open, one little bloom at a time.",
    },
    {
      slug: "glowing-lilies",
      name: "Glowing Lilies",
      filename: "glowing_lilies.py",
      kind: "lily",
      palette: ["#211722", "#e66a9d", "#ffd2e4", "#f4a8ba", "#6e8968", "#81526e"],
      description: "Pink lilies glowing from within, with long stems curling through the dark.",
      caption: "A thread of light reaches the flowers; then the lilies bloom.",
    },
    {
      slug: "lily-bouquet",
      name: "Lily Bouquet",
      filename: "lily_bouquet.py",
      kind: "mixed-lily",
      palette: ["#1a2229", "#df8ba5", "#ffe4dd", "#9eb9d0", "#748d70", "#a47c92"],
      description: "Pink lilies and small roses wrapped in paper, with a blue-winged visitor.",
      caption: "A butterfly lifts through the bouquet, leaving a trail of light.",
    },
  ];

  const svgNamespace = "http://www.w3.org/2000/svg";
  const gardenView = document.querySelector("#garden-view");
  const bouquetView = document.querySelector("#bouquet-view");
  const finaleView = document.querySelector("#finale-view");
  const wheel = document.querySelector("#flower-wheel");
  const title = document.querySelector("#bouquet-title");
  const description = document.querySelector("#scene-description");
  const caption = document.querySelector("#scene-caption");
  const stage = document.querySelector("#art-stage");
  const currentTitle = document.querySelector("#selection-title");
  const currentCopy = document.querySelector("#selection-copy");
  const currentDot = document.querySelector("#selection-dot");
  const surpriseButton = document.querySelector("#surprise-button");
  const signatureCanvas = document.querySelector("#signature-canvas");
  const signatureStatus = document.querySelector("#signature-status");
  const signatureContext = signatureCanvas.getContext("2d");
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  let previewIndex = 0;
  let signatureStrokes = null;
  let signatureStart = 0;
  let signatureFrame = 0;
  let sceneTimer = 0;
  const thumbnailUrls = [];

  function svgElement(tag, attributes = {}) {
    const element = document.createElementNS(svgNamespace, tag);
    for (const [name, value] of Object.entries(attributes)) {
      element.setAttribute(name, value);
    }
    return element;
  }

  function polar(radius, angle) {
    return [250 + radius * Math.cos(angle), 250 + radius * Math.sin(angle)];
  }

  function sectorPath(index) {
    const step = (Math.PI * 2) / flowers.length;
    const gap = 0.011;
    const start = -Math.PI / 2 + index * step + gap;
    const end = -Math.PI / 2 + (index + 1) * step - gap;
    const outerStart = polar(220, start);
    const outerEnd = polar(220, end);
    const innerEnd = polar(79, end);
    const innerStart = polar(79, start);
    return [
      `M ${outerStart[0]} ${outerStart[1]}`,
      `A 220 220 0 0 1 ${outerEnd[0]} ${outerEnd[1]}`,
      `L ${innerEnd[0]} ${innerEnd[1]}`,
      `A 79 79 0 0 0 ${innerStart[0]} ${innerStart[1]}`,
      "Z",
    ].join(" ");
  }

  function setPreview(index) {
    previewIndex = index;
    const flower = flowers[index];
    currentTitle.textContent = flower.name;
    currentCopy.textContent = flower.description;
    currentDot.style.backgroundColor = flower.palette[3];
    currentDot.style.color = flower.palette[3];
    wheel.querySelectorAll(".pie-slice").forEach((slice, sliceIndex) => {
      slice.setAttribute("aria-current", String(sliceIndex === index));
    });
  }

  function openFlower(index) {
    window.location.hash = `bouquet/${flowers[index].slug}`;
  }

  function buildWheel() {
    const step = (Math.PI * 2) / flowers.length;
    flowers.forEach((flower, index) => {
      const middle = -Math.PI / 2 + (index + 0.5) * step;
      const marker = polar(188, middle);
      const bouquetMarker = polar(143, middle);
      const slice = svgElement("path", {
        d: sectorPath(index),
        class: "pie-slice",
        fill: flower.palette[1],
        "fill-opacity": "0.34",
        role: "button",
        tabindex: "0",
        "aria-label": `${String(index + 1).padStart(2, "0")}, ${flower.name}. ${flower.description}`,
        "aria-current": "false",
      });
      slice.style.setProperty("--slice-glow", flower.palette[2]);
      const tip = svgElement("title");
      tip.textContent = `${flower.name} — ${flower.description}`;
      slice.append(tip);
      slice.addEventListener("pointerenter", () => setPreview(index));
      slice.addEventListener("focus", () => setPreview(index));
      slice.addEventListener("click", () => openFlower(index));
      slice.addEventListener("keydown", (event) => {
        if (event.key === "Enter" || event.key === " ") {
          event.preventDefault();
          openFlower(index);
        }
      });
      wheel.append(slice);

      const number = svgElement("text", {
        x: marker[0],
        y: marker[1],
        class: "slice-number",
        "aria-hidden": "true",
      });
      number.textContent = String(index + 1).padStart(2, "0");
      wheel.append(number);

      const thumbnail = svgElement("image", {
        x: bouquetMarker[0] - 28,
        y: bouquetMarker[1] - 36,
        width: 56,
        height: 72,
        preserveAspectRatio: "xMidYMid meet",
        "aria-hidden": "true",
      });
      const imageUrl = URL.createObjectURL(
        new Blob([bouquetSvg(flower, index, true)], { type: "image/svg+xml;charset=utf-8" }),
      );
      thumbnailUrls.push(imageUrl);
      thumbnail.setAttribute("href", imageUrl);
      thumbnail.style.pointerEvents = "none";
      wheel.append(thumbnail);
    });
    setPreview(0);
  }

  const headPositions = [
    [224, 311, 36],
    [275, 241, 40],
    [320, 190, 46],
    [365, 241, 40],
    [416, 311, 36],
    [174, 372, 33],
    [228, 392, 39],
    [280, 356, 42],
    [360, 356, 42],
    [414, 392, 39],
    [468, 372, 33],
    [234, 282, 32],
    [406, 282, 32],
    [320, 298, 40],
  ];

  function petalPath(kind, radius) {
    const r = radius;
    if (kind === "tulip" || kind === "opal") {
      return `M 0 2 C ${-r * 0.72} ${-r * 0.12}, ${-r * 0.72} ${-r * 0.78}, ${-r * 0.35} ${-r * 0.98} C ${-r * 0.1} ${-r * 0.9}, ${-r * 0.08} ${-r * 0.56}, 0 ${-r * 0.49} C ${r * 0.08} ${-r * 0.74}, ${r * 0.31} ${-r * 1.12}, ${r * 0.49} ${-r * 0.82} C ${r * 0.76} ${-r * 0.36}, ${r * 0.48} ${-r * 0.04}, 0 2 Z`;
    }
    if (kind === "lily" || kind === "mixed-lily") {
      return `M 0 2 C ${-r * 0.52} ${-r * 0.27}, ${-r * 0.37} ${-r * 0.83}, 0 ${-r} C ${r * 0.42} ${-r * 0.76}, ${r * 0.48} ${-r * 0.25}, 0 2 Z`;
    }
    if (kind === "sakura") {
      return `M 0 1 C ${-r * 0.65} ${-r * 0.16}, ${-r * 0.63} ${-r * 0.69}, ${-r * 0.12} ${-r * 0.87} Q 0 ${-r * 0.64} ${r * 0.12} ${-r * 0.87} C ${r * 0.64} ${-r * 0.7}, ${r * 0.63} ${-r * 0.15}, 0 1 Z`;
    }
    if (kind === "heart") {
      return `M 0 3 C ${-r * 0.18} ${-r * 0.2}, ${-r * 0.76} ${-r * 0.5}, ${-r * 0.45} ${-r * 0.88} C ${-r * 0.17} ${-r * 1.12}, 0 ${-r * 0.78}, 0 ${-r * 0.67} C 0 ${-r * 0.82}, ${r * 0.18} ${-r * 1.12}, ${r * 0.46} ${-r * 0.87} C ${r * 0.77} ${-r * 0.49}, ${r * 0.19} ${-r * 0.12}, 0 3 Z`;
    }
    if (kind === "daisy" || kind === "sunflower") {
      return `M 0 2 C ${-r * 0.34} ${-r * 0.19}, ${-r * 0.29} ${-r * 0.76}, 0 ${-r} C ${r * 0.32} ${-r * 0.72}, ${r * 0.35} ${-r * 0.18}, 0 2 Z`;
    }
    return `M 0 2 C ${-r * 0.62} ${-r * 0.2}, ${-r * 0.45} ${-r * 0.79}, ${-r * 0.06} ${-r * 0.92} C ${r * 0.5} ${-r * 0.86}, ${r * 0.62} ${-r * 0.17}, 0 2 Z`;
  }

  function petalGlints(radius, flower, index, petal, ring, thumbnail) {
    return Array.from({ length: thumbnail ? 2 : 5 }, (_, point) => {
      const seed = index * 29 + petal * 17 + ring * 11 + point * 7;
      const offset = ((seed % 19) / 19 - 0.5) * radius * 0.52;
      const rise = radius * (0.26 + ((seed * 3) % 47) / 100);
      const sparkleSize = 1.1 + (seed % 3) * 0.36;
      const delay = 130 + (seed % 9) * 105;
      const color = point % 3 === 0 ? flower.palette[3] : flower.palette[2];
      return `<circle class="bloom-glitter" style="--glitter-delay:${delay}ms" cx="${offset}" cy="${-rise}" r="${sparkleSize}" fill="${color}" opacity=".84"/>`;
    }).join("");
  }

  function flowerHead(kind, x, y, radius, flower, index, thumbnail) {
    const slug = flower.slug;
    const petalCount = kind === "sunflower" ? 24 : kind === "daisy" ? 20 : kind === "sakura" ? 5 : kind === "lily" || kind === "mixed-lily" ? 6 : 14;
    const rings = kind === "rose" || kind === "peony" ? 3 : kind === "luminous" || kind === "butterfly" ? 2 : 1;
    const petals = [];

    if (kind === "tulip" || kind === "opal") {
      [-0.32, 0, 0.32].forEach((offset, petal) => {
        const size = radius * (petal === 1 ? 1 : 0.86);
        const delay = index * 95 + petal * 75;
        petals.push(
          `<g transform="translate(${offset * radius} 0)"><path class="petal" style="--petal-delay:${delay}ms" d="${petalPath(kind, size)}" fill="url(#petal-${slug})" stroke="${flower.palette[2]}" stroke-opacity=".78" stroke-width="1.2"/><path d="M 0 0 Q ${-size * 0.08} ${-size * 0.42} 0 ${-size * 0.83}" fill="none" stroke="${flower.palette[2]}" stroke-opacity=".62" stroke-width="1.1" stroke-linecap="round"/>${petalGlints(size, flower, index, petal, 0, thumbnail)}</g>`,
        );
      });
    } else {
      for (let ring = rings - 1; ring >= 0; ring--) {
        const count = ring === 0 ? petalCount : Math.max(5, Math.round(petalCount * (0.68 ** ring)));
        const size = radius * (0.72 ** ring);
        for (let petal = 0; petal < count; petal++) {
          const angle = (360 * petal) / count + ring * 17 + ((index * 13) % 29);
          const delay = index * 95 + petal * 18 + ring * 95;
          const opacity = kind === "luminous" ? "0.52" : ring === 0 ? "0.93" : "0.88";
          petals.push(
            `<g transform="rotate(${angle})"><path class="petal" style="--petal-delay:${delay}ms" d="${petalPath(kind, size)}" fill="${ring === 0 ? `url(#petal-${slug})` : `url(#petal-light-${slug})`}" fill-opacity="${opacity}" stroke="${flower.palette[2]}" stroke-opacity="${kind === "luminous" ? "0.94" : "0.58"}" stroke-width="${kind === "luminous" ? "1.7" : "1.1"}"/><path d="M 0 1 Q ${-size * 0.04} ${-size * 0.38} 0 ${-size * 0.77}" fill="none" stroke="${flower.palette[2]}" stroke-opacity=".32" stroke-width=".8"/>${petalGlints(size, flower, index, petal, ring, thumbnail)}</g>`,
          );
        }
      }
    }

    const center = kind === "sunflower" || kind === "daisy"
      ? `<circle r="${radius * 0.26}" fill="#694220"/><circle r="${radius * 0.21}" fill="#bd8b3e"/><circle r="${radius * 0.1}" fill="#50331c"/>${seedSpots(radius, flower, index)}`
      : kind === "sakura"
        ? `<circle r="${radius * 0.11}" fill="${flower.palette[3]}"/>${Array.from({ length: 7 }, (_, i) => `<circle cx="${Math.cos(i * 0.9) * radius * 0.16}" cy="${Math.sin(i * 0.9) * radius * 0.16}" r="1.9" fill="${flower.palette[2]}"/>`).join("")}`
        : kind === "lily" || kind === "mixed-lily"
          ? `<circle r="${radius * 0.12}" fill="${flower.palette[3]}"/>${Array.from({ length: 5 }, (_, i) => `<path d="M 0 0 Q ${Math.cos(i * 1.25) * radius * 0.27} ${Math.sin(i * 1.25) * radius * 0.27} ${Math.cos(i * 1.25) * radius * 0.42} ${Math.sin(i * 1.25) * radius * 0.42}" fill="none" stroke="${flower.palette[3]}" stroke-width="2.1" stroke-linecap="round"/>`).join("")}`
          : kind === "rose" || kind === "peony"
            ? `<circle r="${radius * 0.18}" fill="${flower.palette[3]}"/><path d="M -${radius * 0.12} ${radius * 0.05} Q 0 -${radius * 0.14} ${radius * 0.12} 0 Q 0 ${radius * 0.15} -${radius * 0.12} ${radius * 0.05}" fill="none" stroke="${flower.palette[2]}" stroke-width="2" stroke-linecap="round"/>`
        : kind === "luminous"
          ? `<circle r="${radius * 0.18}" fill="${flower.palette[3]}" opacity=".7"/><circle r="${radius * 0.1}" fill="#fff0e8" opacity=".9"/>`
          : `<circle r="${radius * 0.19}" fill="${flower.palette[3]}"/><circle r="${radius * 0.1}" fill="${flower.palette[2]}" opacity=".82"/>`;

    return `<g class="flower-head" style="--arrival:${index * 125}ms" transform="translate(${x} ${y})" filter="url(#glow-${slug})">${petals.join("")}${center}</g>`;
  }

  function seedSpots(radius, flower, index) {
    let output = "";
    for (let i = 0; i < 15; i++) {
      const angle = i * 2.39996 + index * 0.2;
      const distance = radius * (0.035 + (i % 4) * 0.042);
      output += `<circle cx="${Math.cos(angle) * distance}" cy="${Math.sin(angle) * distance}" r="1.45" fill="${i % 2 ? flower.palette[2] : "#49301e"}"/>`;
    }
    return output;
  }

  function leafMark(x, y, angle, scale, color, delay) {
    return `<g class="leaf" style="--arrival:${delay}ms" transform="rotate(${angle} ${x} ${y})"><path d="M ${x} ${y} C ${x - 29 * scale} ${y - 38 * scale}, ${x - 35 * scale} ${y - 71 * scale}, ${x + 11 * scale} ${y - 83 * scale} C ${x + 33 * scale} ${y - 52 * scale}, ${x + 22 * scale} ${y - 18 * scale}, ${x} ${y} Z" fill="${color}" fill-opacity=".82" stroke="#c4d19a" stroke-opacity=".46" stroke-width="1.2"/><path d="M ${x} ${y} Q ${x + 5 * scale} ${y - 43 * scale} ${x + 11 * scale} ${y - 79 * scale}" fill="none" stroke="#dce4a9" stroke-opacity=".5" stroke-width="1"/></g>`;
  }

  function makeLavender(flower) {
    const sprigs = [];
    for (let i = 0; i < 9; i++) {
      const x = 210 + i * 27;
      const top = 150 + (i % 4) * 26;
      const lean = ((i % 3) - 1) * 19;
      sprigs.push(`<path class="stem" d="M 320 632 Q ${x + lean} 390 ${x} ${top + 100}" fill="none" stroke="${flower.palette[4]}" stroke-width="3.5" stroke-linecap="round"/>`);
      sprigs.push(leafMark(x - 6, top + 260, i % 2 ? 54 : -52, 0.48, flower.palette[4], i * 40));
      for (let b = 0; b < 11; b++) {
        const y = top + b * 12;
        const bx = x + lean * (1 - b / 13);
        const width = 4 + (b % 3);
        const arrival = i * 45 + b * 28;
        sprigs.push(`<ellipse class="floret" style="--arrival:${arrival}ms" cx="${bx - width}" cy="${y}" rx="4" ry="8" transform="rotate(-24 ${bx - width} ${y})" fill="${flower.palette[b % 3 === 0 ? 2 : 1]}" opacity=".88"/>`);
        sprigs.push(`<ellipse class="floret" style="--arrival:${arrival + 35}ms" cx="${bx + width}" cy="${y + 3}" rx="4" ry="8" transform="rotate(24 ${bx + width} ${y + 3})" fill="${flower.palette[b % 3 === 1 ? 2 : 1]}" opacity=".84"/>`);
      }
    }
    return sprigs.join("");
  }

  function makeBells(flower) {
    const sprays = [];
    for (let i = 0; i < 5; i++) {
      const x = 225 + i * 48;
      const y = 225 + (i % 2) * 35;
      sprays.push(`<path class="stem" d="M 320 620 Q ${x + 20} 414 ${x} ${y}" fill="none" stroke="${flower.palette[4]}" stroke-width="3.2"/>`);
      for (let bell = 0; bell < 6; bell++) {
        const bx = x - 38 + bell * 14;
        const by = y + 58 + bell * 20;
        sprays.push(`<path class="scene-star" style="--star-delay:${(bell * 0.2 + i * 0.14).toFixed(2)}s" d="M ${bx} ${by - 28} Q ${bx - 14} ${by - 12} ${bx - 11} ${by + 2} Q ${bx} ${by + 12} ${bx + 11} ${by + 2} Q ${bx + 14} ${by - 12} ${bx} ${by - 28}Z" fill="${bell % 2 ? flower.palette[2] : "#e8e8c8"}" stroke="${flower.palette[3]}" stroke-opacity=".36" stroke-width="1.2"/>`);
      }
    }
    return sprays.join("");
  }

  function makeKokina(flower) {
    const branches = [];
    for (let i = 0; i < 11; i++) {
      const x = 186 + (i % 6) * 27;
      const y = 202 + Math.floor(i / 6) * 34 + (i % 3) * 9;
      const side = i % 2 ? 1 : -1;
      branches.push(`<path class="stem" d="M 320 635 Q ${x + side * 50} 420 ${x} ${y + 88}" fill="none" stroke="${flower.palette[4]}" stroke-width="3.8"/>`);
      branches.push(`<path class="leaf" style="--arrival:${i * 55}ms" d="M ${x} ${y + 69} Q ${x + side * 38} ${y + 38} ${x + side * 42} ${y + 9} Q ${x + side * 6} ${y + 23} ${x} ${y + 69}Z" fill="${flower.palette[4]}" stroke="#bed08c" stroke-opacity=".34"/>`);
      for (let berry = 0; berry < 5; berry++) {
        const bx = x + (berry % 2) * 14 - 6;
        const by = y + Math.floor(berry / 2) * 13;
        branches.push(`<circle class="flower-head" style="--arrival:${i * 40 + berry * 50}ms" cx="${bx}" cy="${by}" r="${5 + (berry % 2)}" fill="${flower.palette[1]}" stroke="${flower.palette[2]}" stroke-opacity=".68" stroke-width="1"/><circle cx="${bx - 1.5}" cy="${by - 2}" r="1.5" fill="#fff2dd" opacity=".72"/>`);
      }
    }
    return branches.join("");
  }

  function makeHeart(flower) {
    let ribbons = "";
    for (let i = 0; i < 9; i++) {
      const offset = i * 12;
      ribbons += `<path d="M ${320 + offset * 0.28} ${380 + offset} C ${195 - offset * 0.35} ${300 - offset * 0.1}, ${221 + offset * 0.15} ${185 - offset * 0.32}, 320 ${260 + offset * 0.18} C ${422 - offset * 0.12} ${170 + offset * 0.2}, ${465 - offset * 0.24} ${302 + offset * 0.1}, ${320 - offset * 0.12} ${390 + offset}" fill="none" stroke="${i % 2 ? flower.palette[1] : flower.palette[2]}" stroke-width="${i % 3 === 0 ? 4 : 2.4}" stroke-linecap="round" opacity="${i % 2 ? ".68" : ".45"}"/>`;
    }
    return ribbons;
  }

  function bouquetSvg(flower, index, thumbnail = false) {
    const slug = flower.slug;
    const kind = flower.kind;
    const isHeart = kind === "heart";
    const glows = Array.from({ length: 72 }, (_, i) => {
      const x = 70 + ((i * 83 + index * 31) % 500);
      const y = 70 + ((i * 47 + index * 17) % 650);
      const delay = ((i % 7) * 0.48).toFixed(2);
      return `<circle class="scene-star" style="--star-delay:${delay}s" cx="${x}" cy="${y}" r="${i % 11 === 0 ? 2.2 : 0.9}" fill="${i % 3 === 0 ? flower.palette[2] : flower.palette[3]}" opacity=".72"/>`;
    }).join("");

    let stems = "";
    let leaves = "";
    let heads = "";
    if (kind === "lavender") {
      heads = makeLavender(flower);
    } else if (kind === "bells") {
      heads = makeBells(flower);
    } else if (kind === "kokina") {
      heads = makeKokina(flower);
    } else if (isHeart) {
      heads = makeHeart(flower);
    } else {
      const bloomCounts = {
        butterfly: 12,
        daisy: 12,
        lily: 9,
        "mixed-lily": 10,
        luminous: 8,
        opal: 12,
        peony: 8,
        rose: 7,
        sakura: 12,
        sunflower: 10,
        tulip: 12,
      };
      const count = bloomCounts[kind] || 8;
      for (let i = 0; i < count; i++) {
        const [baseX, baseY, baseRadius] = headPositions[i];
        const x = baseX + ((index * 13 + i * 7) % 17) - 8;
        const y = baseY + ((index * 11 + i * 5) % 19) - 9;
        const radius = baseRadius * (0.9 + ((index + i * 2) % 5) * 0.045);
        const species = kind === "mixed-lily" && i % 2 ? "rose" : kind === "opal" ? "opal" : kind === "luminous" ? "luminous" : kind;
        const tipY = y + radius * 0.56;
        const bend = (x - 320) * 0.28;
        stems += `<path d="M ${320 + (x - 320) * 0.22} 642 C ${320 + bend} 552 ${x + bend * 0.4} ${tipY + 115} ${x} ${tipY}" fill="none" stroke="${flower.palette[4]}" stroke-width="${i % 3 === 0 ? 4 : 3}" stroke-linecap="round"/>`;
        if (i % 2 === 0) {
          leaves += leafMark(x - (x - 320) * 0.28, 546 - (i % 3) * 15, x > 320 ? 66 : -66, 0.7, flower.palette[4], i * 110);
          leaves += leafMark(320 + (x - 320) * 0.42, 594 - (i % 2) * 18, x > 320 ? -72 : 72, 0.55, flower.palette[4], i * 80 + 150);
        }
        heads += flowerHead(species, x, y, radius, flower, i, thumbnail);
      }
    }
    const wrapping = kind === "lavender" || kind === "bells" || kind === "kokina" || isHeart
      ? ""
      : `<g class="wrap-paper"><path d="M 178 492 L 245 530 Q 320 560 395 530 L 462 492 L 424 654 Q 372 710 320 756 Q 268 710 216 654 Z" fill="url(#wrap-${slug})" stroke="${flower.palette[2]}" stroke-opacity=".62" stroke-width="1.6"/><path d="M 178 492 L 245 530 Q 274 609 320 756 Q 264 708 216 654Z" fill="${flower.palette[5]}" fill-opacity=".35"/><path d="M 462 492 L 395 530 Q 366 609 320 756 Q 376 708 424 654Z" fill="${flower.palette[3]}" fill-opacity=".21"/><path d="M 245 531 Q 276 601 320 744 M 395 531 Q 365 602 320 744 M 214 606 Q 264 632 320 646 Q 377 632 426 606" fill="none" stroke="${flower.palette[2]}" stroke-opacity=".34" stroke-width="1.5"/><path d="M 197 529 Q 245 555 278 606 M 443 529 Q 395 555 362 606" fill="none" stroke="#fff4df" stroke-opacity=".25" stroke-width="1.1"/></g>`;

    const butterflies = kind === "butterfly" || kind === "mixed-lily"
      ? `<g class="drifting-petal" style="--drift-delay:-2s" transform="translate(460 246) rotate(-18)"><ellipse cx="-9" cy="0" rx="12" ry="7" fill="${flower.palette[2]}" opacity=".82"/><ellipse cx="9" cy="0" rx="12" ry="7" fill="${flower.palette[3]}" opacity=".78"/><path d="M0 -3v16" stroke="${flower.palette[4]}" stroke-width="2"/></g>`
      : "";
    const drifting = Array.from({ length: 7 }, (_, i) => {
      const x = 150 + ((i * 71 + index * 19) % 330);
      const y = 170 + ((i * 67 + index * 11) % 330);
      return `<path class="drifting-petal" style="--drift-delay:-${(i * 0.8).toFixed(1)}s" d="M ${x} ${y} q 9 -12 17 0 q -7 13 -17 0" fill="${flower.palette[2]}" opacity=".55"/>`;
    }).join("");

    const viewBox = thumbnail ? "70 70 500 700" : "0 0 640 800";
    return `<svg xmlns="${svgNamespace}" width="640" height="800" viewBox="${viewBox}" role="img" aria-label="An original illustration of ${flower.name}" class="${thumbnail ? "" : `bouquet-art kind-${kind}`}">
      <defs>
        <radialGradient id="petal-${slug}" cx="38%" cy="18%" r="86%"><stop stop-color="${flower.palette[2]}"/><stop offset=".42" stop-color="${flower.palette[1]}"/><stop offset="1" stop-color="${flower.palette[1]}" stop-opacity=".76"/></radialGradient>
        <radialGradient id="petal-light-${slug}" cx="40%" cy="18%" r="90%"><stop stop-color="${flower.palette[2]}"/><stop offset=".56" stop-color="${flower.palette[2]}" stop-opacity=".9"/><stop offset="1" stop-color="${flower.palette[1]}" stop-opacity=".72"/></radialGradient>
        <linearGradient id="wrap-${slug}" x1="0" y1="0" x2="1" y2="1"><stop stop-color="${flower.palette[5]}"/><stop offset=".5" stop-color="${flower.palette[5]}" stop-opacity=".64"/><stop offset="1" stop-color="${flower.palette[3]}" stop-opacity=".54"/></linearGradient>
        <linearGradient id="ribbon-${slug}" x1="0" y1="0" x2="1" y2="0"><stop stop-color="${flower.palette[3]}"/><stop offset=".48" stop-color="${flower.palette[2]}"/><stop offset="1" stop-color="${flower.palette[3]}"/></linearGradient>
        <radialGradient id="light-${slug}"><stop stop-color="${flower.palette[2]}" stop-opacity=".25"/><stop offset="1" stop-color="${flower.palette[2]}" stop-opacity="0"/></radialGradient>
        <filter id="glow-${slug}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur in="SourceAlpha" stdDeviation="3.5" result="blur"/><feFlood flood-color="${flower.palette[1]}" flood-opacity=".42" result="tint"/><feComposite in="tint" in2="blur" operator="in" result="glow"/><feMerge><feMergeNode in="glow"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
      </defs>
      <ellipse cx="320" cy="419" rx="238" ry="286" fill="url(#light-${slug})"/>
      ${glows}
      <g class="bouquet-sway">
        <g class="stems">${stems}</g>
        <g class="foliage">${leaves}</g>
        ${wrapping}
        ${heads}
        ${butterflies}
        <g class="bouquet-bow" fill="none" stroke="url(#ribbon-${slug})" stroke-linecap="round" stroke-linejoin="round">
          <path d="M 319 609 C 280 573 233 575 251 615 C 267 649 298 624 320 612 C 346 585 394 574 386 612 C 378 648 342 632 320 612" stroke-width="10"/>
          <path d="M 311 619 C 297 670 278 706 265 735 M 329 619 C 349 663 368 703 382 729" stroke-width="9"/>
          <path d="M 320 601 Q 302 616 320 633 Q 340 616 320 601Z" fill="${flower.palette[3]}" stroke-width="2"/>
          <path d="M 265 735 l 10 -15 M 382 729 l -11 -15" stroke-width="6"/>
        </g>
      </g>
      ${drifting}
      <path d="M 285 748 Q 320 760 355 748" fill="none" stroke="${flower.palette[3]}" stroke-opacity=".5"/>
    </svg>`;
  }

  function stopScene() {
    if (sceneTimer) {
      window.clearTimeout(sceneTimer);
      sceneTimer = 0;
    }
  }

  function renderFlower(index) {
    const flower = flowers[index];
    stopScene();
    title.textContent = flower.name;
    description.textContent = flower.description;
    caption.textContent = flower.caption;
    stage.style.setProperty("--flower-glow", `${flower.palette[3]}35`);
    stage.innerHTML = bouquetSvg(flower, index);
    stage.setAttribute("aria-label", `${flower.name}, an original animated flower illustration`);
    gardenView.hidden = true;
    finaleView.hidden = true;
    bouquetView.hidden = false;
    window.scrollTo(0, 0);
    sceneTimer = window.setTimeout(() => {
      if (!bouquetView.hidden && window.location.hash === `#bouquet/${flower.slug}`) {
        window.location.hash = "birthday";
      }
    }, reducedMotion.matches ? 180 : 8250);
  }

  function showGarden() {
    stopScene();
    stopSignature();
    gardenView.hidden = false;
    bouquetView.hidden = true;
    finaleView.hidden = true;
    setPreview(previewIndex);
    window.scrollTo(0, 0);
  }

  function showFinale() {
    stopScene();
    gardenView.hidden = true;
    bouquetView.hidden = true;
    finaleView.hidden = false;
    window.scrollTo(0, 0);
    beginSignature();
  }

  function route() {
    const value = window.location.hash.slice(1);
    if (value === "birthday") {
      showFinale();
      return;
    }
    if (value.startsWith("bouquet/")) {
      const index = flowers.findIndex((flower) => flower.slug === value.slice("bouquet/".length));
      if (index !== -1) {
        previewIndex = index;
        renderFlower(index);
        return;
      }
      window.location.hash = "garden";
      return;
    }
    if (/^\d+$/.test(value)) {
      const legacyIndex = Number(value) - 1;
      if (legacyIndex >= 0 && legacyIndex < flowers.length) {
        window.location.replace(`#bouquet/${flowers[legacyIndex].slug}`);
        return;
      }
    }
    previewIndex = Math.min(previewIndex, flowers.length - 1);
    showGarden();
  }

  function splitStrokes(points) {
    if (!Array.isArray(points) || points.length < 2) {
      throw new Error("The signature file has no usable stroke points.");
    }
    const strokes = [];
    for (const point of points) {
      if (
        !Number.isFinite(point.x)
        || !Number.isFinite(point.y)
        || !Number.isFinite(point.t)
        || typeof point.newStroke !== "boolean"
      ) {
        throw new Error("The signature file contains an invalid point.");
      }
      if (point.newStroke || strokes.length === 0) {
        strokes.push([]);
      }
      strokes[strokes.length - 1].push(point);
    }
    return strokes;
  }

  function partialStroke(points, time) {
    const visible = [];
    if (points[0].t <= time) {
      visible.push(points[0]);
    }
    for (let i = 1; i < points.length; i++) {
      const previous = points[i - 1];
      const current = points[i];
      if (current.t <= time) {
        visible.push(current);
        continue;
      }
      if (previous.t < time) {
        const amount = (time - previous.t) / (current.t - previous.t || 1);
        visible.push({
          x: previous.x + (current.x - previous.x) * amount,
          y: previous.y + (current.y - previous.y) * amount,
        });
      }
      break;
    }
    return visible;
  }

  function paintSignature(now) {
    const context = signatureContext;
    const pixelRatio = Math.min(window.devicePixelRatio || 1, 2);
    if (
      signatureCanvas.width !== Math.round(640 * pixelRatio)
      || signatureCanvas.height !== Math.round(254 * pixelRatio)
    ) {
      signatureCanvas.width = Math.round(640 * pixelRatio);
      signatureCanvas.height = Math.round(254 * pixelRatio);
    }
    context.setTransform(pixelRatio, 0, 0, pixelRatio, 0, 0);
    context.clearRect(0, 0, 640, 254);
    if (!signatureStrokes) {
      return;
    }

    const elapsed = Math.max(0, now - signatureStart);
    const drawDuration = 7000;
    const sourceDuration = signatureStrokes.flat().at(-1).t;
    const sourceTime = reducedMotion.matches
      ? sourceDuration
      : Math.min(1, elapsed / drawDuration) * sourceDuration;
    const gradient = context.createLinearGradient(92, 30, 586, 204);
    gradient.addColorStop(0, "#f7dc9f");
    gradient.addColorStop(0.46, "#fff2c6");
    gradient.addColorStop(0.72, "#e6be70");
    gradient.addColorStop(1, "#fff0c0");
    context.lineCap = "round";
    context.lineJoin = "round";
    context.strokeStyle = gradient;
    context.lineWidth = 3.2;
    context.shadowColor = "rgba(239, 202, 126, .8)";
    context.shadowBlur = 13;

    const glitterPoints = [];
    signatureStrokes.forEach((stroke) => {
      const points = partialStroke(stroke, sourceTime);
      if (points.length < 2) {
        return;
      }
      context.beginPath();
      context.moveTo(points[0].x, points[0].y);
      points.slice(1).forEach((point) => context.lineTo(point.x, point.y));
      context.stroke();
      for (let i = 0; i < points.length; i += 9) {
        glitterPoints.push(points[i]);
      }
      glitterPoints.push(points[points.length - 1]);
    });

    context.shadowBlur = 0;
    glitterPoints.forEach((point, index) => {
      const phase = now / 460 + index * 2.17;
      const shine = 0.2 + ((Math.sin(phase) + 1) * 0.4);
      context.globalAlpha = shine;
      context.fillStyle = index % 3 === 0 ? "#fff8dc" : "#e9c675";
      context.beginPath();
      context.arc(point.x, point.y, index % 4 === 0 ? 1.7 : 1, 0, Math.PI * 2);
      context.fill();
      if (index % 4 === 0) {
        context.strokeStyle = `rgba(255, 244, 199, ${shine})`;
        context.lineWidth = 0.8;
        context.beginPath();
        context.moveTo(point.x - 3.5, point.y);
        context.lineTo(point.x + 3.5, point.y);
        context.moveTo(point.x, point.y - 3.5);
        context.lineTo(point.x, point.y + 3.5);
        context.stroke();
      }
    });
    context.globalAlpha = 1;
    context.shadowBlur = 0;
    signatureFrame = window.requestAnimationFrame(paintSignature);
  }

  function beginSignature() {
    window.cancelAnimationFrame(signatureFrame);
    signatureStart = performance.now();
    if (!signatureStrokes) {
      signatureStatus.textContent = "Your handwritten note could not be loaded. Try refreshing the page.";
      return;
    }
    signatureStatus.textContent = "A little note, written just for you.";
    signatureFrame = window.requestAnimationFrame(paintSignature);
  }

  function stopSignature() {
    if (signatureFrame) {
      window.cancelAnimationFrame(signatureFrame);
      signatureFrame = 0;
    }
  }

  async function loadSignature() {
    const response = await fetch("/assets/signature-strokes.json");
    if (!response.ok) {
      throw new Error(`Signature file request failed with status ${response.status}.`);
    }
    signatureStrokes = splitStrokes(await response.json());
    if (!finaleView.hidden) {
      beginSignature();
    }
  }

  buildWheel();
  route();
  window.addEventListener("hashchange", route);
  surpriseButton.addEventListener("click", () => {
    const index = Math.floor(Math.random() * flowers.length);
    openFlower(index);
  });
  window.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && !gardenView.hidden) {
      window.location.hash = "garden";
    }
  });
  window.addEventListener("pagehide", () => {
    thumbnailUrls.forEach((url) => URL.revokeObjectURL(url));
  }, { once: true });

  loadSignature().catch((error) => {
    signatureStatus.textContent = "Your handwritten note could not be loaded. Try refreshing the page.";
    console.error("Could not load the supplied signature strokes.", error);
  });
})();
