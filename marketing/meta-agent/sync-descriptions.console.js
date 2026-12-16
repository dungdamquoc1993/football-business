(() => {
  "use strict";

  // Bản dán có sẵn dữ liệu được tạo bằng build-products-console.mjs.
  const bundledMarkdown = /* PRODUCTS_MARKDOWN */ "";
  const catalogName = "Products for Giày Đá Bóng - Yêu Bóng Đá Shop";
  const panelId = "ybds-description-sync";
  const nameStorageKey = "ybds:meta-agent:product-names:693218564214489";
  const titles = [
    ["XStars Vapor Elite 17 TF", "Hồng", "Giày đá bóng XStars Vapor Elite 17 TF – Hồng–đen"],
    ["XStars Vapor Elite 17 TF", "Đỏ", "Giày đá bóng XStars Vapor Elite 17 TF – Đỏ–trắng"],
    ["XStars Vapor Elite 17 TF", "Trắng vàng", "Giày đá bóng XStars Vapor Elite 17 TF – Trắng–vàng"],
    ["XStars Vapor Elite 17 TF", "Xanh ngọc", "Giày đá bóng XStars Vapor Elite 17 TF – Xanh ngọc–tím"],
    ["Bata vải ráp đế TF", "Trắng, sọc xanh ngọc", "Giày Đá Bóng Bata Vải Ráp Đế TF Cỏ Nhân Tạo - Xanh"],
    ["Bata vải ráp đế TF", "Trắng, sọc đỏ", "Giày Đá Bóng Bata Vải Ráp Đế TF Cỏ Nhân Tạo - Đỏ"],
    ["Bata vải ráp đế TF", "Trắng bạc", "Giày Đá Bóng Bata Vải Ráp Đế TF Cỏ Nhân Tạo - Ghi"],
    ["Bata đế bệt", "Trắng, sọc xanh", "Bata đế bệt trắng, sọc xanh"],
    ["Bata đế bệt", "Trắng, sọc đỏ", "Bata đế bệt trắng, sọc đỏ"],
    ["XStars Nemeziz Messi 19 TF", "Bạc, sọc đen", "Giày Đá Bóng XStars Nemeziz Messi 19 TF - Bạc Móc Đen"],
    ["XStars Nemeziz Messi 19 TF", "Đen vàng, sọc cam", "Giày Đá Bóng XStars Nemeziz Messi 19 TF - Đen Vàng Cam"],
    ["XStars Nemeziz Messi 19 TF", "Xanh bạc, sọc đen", "Giày Đá Bóng XStars Nemeziz Messi 19 TF - Xanh Biển Trắng"],
    ["XStars Nemeziz Messi 19 TF", "Trắng đỏ", "Giày Đá Bóng XStars Nemeziz Messi 19 TF - Đỏ Trắng"],
    ["XStars Nemeziz Messi 19 TF", "Xanh than bạc, sọc cam", "Giày Đá Bóng XStars Nemeziz Messi 19 TF - Xanh Than Bạc Sọc Cam"],
    ["XStars Nemeziz Messi 19 TF", "Trắng hồng", "Giày đá bóng XStars Nemeziz Messi 19 TF – Trắng hồng"],
    ["XStars Tiempo Legend 8 Pro TF", "Đỏ trắng, móc đen", "Giày Đá Bóng XStars Tiempo Legend 8 Pro TF - Đỏ Trắng Móc Đen"],
    ["XStars Tiempo Legend 8 Pro TF", "Trắng, móc vàng", "Giày đá bóng XStars Tiempo Legend 8 Pro TF - Trắng Móc Vàng Gold"],
    ["XStars Tiempo Legend 8 Pro TF", "Xanh dương, móc bạc", "Giày đá bóng XStars Tiempo Legend 8 Pro TF - Xanh Dương Móc Bạc"],
    ["XStars Tiempo Legend 8 Pro TF", "Xanh nhạt trắng, móc chanh", "Giày đá bóng XStars Tiempo Legend 8 Pro TF - Xanh nhạt trắng móc chanh"],
    ["Winbro F50 Hyperfast TF", "Xanh lá sọc đen", "Winbro F50 Hyperfast TF Xanh lá sọc đen"],
    ["Winbro F50 Hyperfast TF", "Đỏ hồng sọc đen", "Winbro F50 Hyperfast TF Đỏ hồng sọc đen"],
    ["Winbro Mercurial Vapor 16 TF", "Trắng cam đế xanh", "Winbro Mercurial Vapor 16 TF Trắng cam đế xanh"],
    ["Winbro Mercurial Vapor 16 TF", "Trắng móc tím đế xanh", "Winbro Mercurial Vapor 16 TF Trắng móc tím đế xanh"],
  ];
  const normalize = value => value.normalize("NFC").replace(/\u200b/g, "").trim();
  const sizeLines = value => value.split("\n").map(line => line.trim())
    .filter(line => /^(?:📏\s*)?Size (?:nhận đặt|còn hàng|đã hết):/u.test(line)).join(" | ");
  const draftKey = (model, color) => JSON.stringify([normalize(model), normalize(color)]);

  if (location.origin !== "https://business.facebook.com" ||
      !location.pathname.startsWith("/latest/business_ai/") ||
      new URL(location.href).searchParams.get("asset_id") !== "693218564214489") {
    throw new Error("Mở Products của Yêu Bóng Đá Shop trong Meta Business Agent.");
  }
  if (document.getElementById(panelId)) {
    throw new Error("Đóng bảng đồng bộ đang mở rồi dán bản mới.");
  }

  function one(matches, label) {
    if (matches.length !== 1) throw new Error("Không xác định được " + label);
    return matches[0];
  }

  function getCatalog() {
    const table = one([...document.querySelectorAll('table[aria-label="Product selection"]')], "bảng Products");
    const modal = table.closest('[role="dialog"]');
    const headings = [...(modal?.querySelectorAll('h1,h2,h3,h4,[role="heading"]') ?? [])];
    if (!headings.some(heading => normalize(heading.textContent) === catalogName)) {
      throw new Error("Bảng Products đang mở không phải catalogue của Yêu Bóng Đá Shop.");
    }
    return { table, modal };
  }

  function readRows(table) {
    const result = new Map();
    for (const row of table.rows) {
      if (row.cells[0]?.tagName !== "TD") continue;
      if (row.cells.length !== 4) throw new Error("Cấu trúc bảng Products đã thay đổi.");
      const name = normalize(row.cells[0].textContent);
      if (!name || result.has(name)) throw new Error("Tên trống hoặc trùng trên Meta " + name);
      result.set(name, {
        row,
        name,
        price: normalize(row.cells[1].textContent),
        description: normalize(row.cells[2].textContent),
      });
    }
    return result;
  }

  async function waitFor(read, label, timeout = 8000) {
    const expires = performance.now() + timeout;
    do {
      const value = read();
      if (value) return value;
      await new Promise(resolve => setTimeout(resolve, 100));
    } while (performance.now() < expires);
    throw new Error("Chờ quá lâu khi " + label);
  }

  async function loadRows() {
    const { table, modal } = getCatalog();
    const search = modal.querySelector('input[placeholder="Search by item name"]');
    if (search?.value.trim()) throw new Error("Xoá bộ lọc tìm kiếm trong Products rồi thử lại.");
    let rows = readRows(table);
    if (rows.size < titles.length) {
      let container = table.parentElement;
      while (container && container !== modal && container.scrollHeight <= container.clientHeight + 4) {
        container = container.parentElement;
      }
      if (container && container !== modal) container.scrollTop = container.scrollHeight;
      rows = await waitFor(() => {
        const current = readRows(getCatalog().table);
        return current.size >= titles.length && current;
      }, "đọc đủ 23 thẻ trong Products");
    }
    if (rows.size !== titles.length) throw new Error("Số thẻ hiện tại khác 23. Cần đối chiếu lại danh sách.");
    return rows;
  }

  function parseProducts(markdown) {
    const products = new Map();
    for (const section of markdown.replace(/\r\n/g, "\n").split(/^## /m).slice(1)) {
      const [header, ...descriptions] = section.split(/^### /m);
      const model = header.split("\n")[0];
      const price = header.match(/^\*\*Price\*\*\n\n```text\n([^\n]+)\n```/m)?.[1]?.trim();
      if (!price || price.length > 100) throw new Error("Price không hợp lệ ở " + model);
      const nameTable = header.match(/^\*\*Name\*\*\n\n((?:\|[^\n]+\n)+)/m)?.[1].trim().split("\n");
      const names = new Map();
      for (const line of nameTable?.slice(2) ?? []) {
        const [color, name, currentName = ""] = line.split("|").slice(1, -1).map(normalize);
        if (!color || !name || name.length > 200 || names.has(color)) {
          throw new Error("Bảng Name không hợp lệ ở " + model);
        }
        names.set(color, { name, currentName });
      }
      for (const section of descriptions) {
        const [heading, ...lines] = section.split("\n");
        const description = normalize(lines.join("\n"));
        if (!description.startsWith("📏 Size còn hàng:") || description.length >= 1000) {
          throw new Error("Description không hợp lệ ở " + model + " / " + heading);
        }
        for (const color of heading.split(" / ").map(normalize)) {
          const key = draftKey(model, color);
          const title = names.get(color);
          if (!title || products.has(key)) throw new Error("Thiếu hoặc trùng Name ở " + model + " / " + color);
          products.set(key, { ...title, price, description });
          names.delete(color);
        }
      }
      if (names.size) throw new Error("Có màu thiếu Description ở " + model);
    }
    if (products.size !== titles.length) throw new Error("File phải có đủ dữ liệu cho 23 thẻ.");
    return products;
  }

  function priceKey(price) {
    const match = normalize(price).match(/^[₫đ]?\s*(\d+(?:[.,]\d{3})*)\s*[₫đ]?(?:\s*\/\s*đôi)?$/iu);
    return match ? match[1].replace(/[.,]/g, "") : normalize(price);
  }

  function changedFields(before, after) {
    return [
      ...(before.name === after.name ? [] : ["Name"]),
      ...(priceKey(before.price) === priceKey(after.price) ? [] : ["Price"]),
      ...(before.description === after.description ? [] : ["Description"]),
    ];
  }

  function readKnownNames() {
    try {
      return new Map(Object.entries(JSON.parse(localStorage.getItem(nameStorageKey) || "{}")));
    } catch {
      return new Map();
    }
  }

  const knownNames = readKnownNames();
  function rememberName(key, name) {
    knownNames.set(key, name);
    try {
      localStorage.setItem(nameStorageKey, JSON.stringify(Object.fromEntries(knownNames)));
    } catch {
      // Lượt này vẫn dùng được tên vừa đối chiếu trong bộ nhớ của bảng.
    }
  }

  function getProductPlan(products, rows) {
    const planned = titles.map(([model, color, originalName]) => {
      const key = draftKey(model, color);
      const after = products.get(key);
      if (!after) throw new Error("Thiếu sản phẩm " + model + " / " + color);
      const aliases = new Set([normalize(originalName), knownNames.get(key), after.currentName, after.name]);
      const matches = [...aliases].filter(alias => rows.has(alias));
      if (matches.length !== 1) {
        throw new Error("Không tìm được một tên duy nhất cho " + model + " / " + color +
          ". Đối chiếu tên đang hiển thị trên Meta.");
      }
      return { key, before: rows.get(matches[0]), after };
    });
    const currentNames = new Set(planned.map(item => item.before.name));
    const newNames = new Set(planned.map(item => item.after.name));
    if (currentNames.size !== planned.length || newNames.size !== planned.length) {
      throw new Error("Có nhiều màu trỏ tới cùng một tên. Kiểm tra bảng Name.");
    }
    for (const item of planned) rememberName(item.key, item.before.name);
    return planned.filter(item => changedFields(item.before, item.after).length);
  }

  function editor() {
    const panels = [...document.querySelectorAll('[role="dialog"][aria-labelledby]')].filter(dialog => {
      const label = document.getElementById(dialog.getAttribute("aria-labelledby"));
      return label && normalize(label.textContent) === "Edit product";
    });
    return panels.length ? one(panels, "cửa sổ Edit product") : null;
  }

  function field(dialog, label) {
    return one([...dialog.querySelectorAll("input,textarea")].filter(input => {
      const reference = document.getElementById(input.getAttribute("aria-labelledby"));
      return reference && normalize(reference.textContent) === label;
    }), "ô " + label);
  }

  function button(container, label) {
    return one([...container.querySelectorAll('button,[role="button"]')].filter(candidate =>
      normalize(candidate.getAttribute("aria-label") || candidate.textContent) === label
    ), "nút " + label);
  }

  function setField(input, value) {
    const prototype = input instanceof HTMLInputElement ? HTMLInputElement.prototype : HTMLTextAreaElement.prototype;
    Object.getOwnPropertyDescriptor(prototype, "value").set.call(input, value);
    input.dispatchEvent(new Event("input", { bubbles: true }));
  }

  async function saveProduct(item) {
    const { before, after } = item;
    const rows = readRows(getCatalog().table);
    const current = rows.get(before.name);
    if (!current || changedFields(current, before).length) {
      throw new Error("Thẻ đã thay đổi sau khi xem trước.");
    }
    if (after.name !== before.name && rows.has(after.name)) {
      throw new Error("Tên mới đang được dùng cho thẻ khác.");
    }

    const editButton = button(current.row, "Edit");
    editButton.scrollIntoView({ block: "center" });
    editButton.click();
    const dialog = await waitFor(editor, "mở Edit product");
    const fields = Object.fromEntries(["Name", "Price", "Description"].map(label => [label, field(dialog, label)]));
    const readFields = () => Object.fromEntries(Object.entries(fields).map(([label, input]) =>
      [label.toLowerCase(), normalize(input.value)]
    ));
    if (changedFields(readFields(), before).length) {
      throw new Error("Nội dung trong Edit product khác bản xem trước.");
    }

    for (const label of changedFields(before, after)) setField(fields[label], after[label.toLowerCase()]);
    const save = button(dialog, "Save");
    if (save.matches(":disabled,[aria-disabled=true]") || changedFields(readFields(), after).length) {
      throw new Error("Meta chưa nhận đủ nội dung mới.");
    }
    save.click();
    await waitFor(() => {
      if (editor()) return false;
      const saved = readRows(getCatalog().table).get(after.name);
      return saved && !changedFields(saved, after).length;
    }, "xác minh Meta đã lưu thẻ", 15000);
    rememberName(item.key, after.name);
  }

  const { modal } = getCatalog();
  if (editor()) throw new Error("Quay về bảng Products bằng Cancel rồi chạy lại script.");

  const panel = document.createElement("section");
  panel.id = panelId;
  panel.style.cssText = "position:fixed;top:12px;right:12px;z-index:2147483647;max-width:min(390px,90vw);padding:12px;background:#fff;color:#151515;border:1px solid #6b7280;border-radius:8px;font:14px system-ui;box-shadow:0 4px 16px #0004";
  const label = document.createElement("strong");
  label.textContent = "Đồng bộ Products";
  const status = document.createElement("p");
  status.setAttribute("role", "status");
  status.textContent = "Dán toàn bộ nội dung product-descriptions.md.";
  const source = document.createElement("textarea");
  source.rows = 3;
  source.spellcheck = false;
  source.placeholder = "Dán nội dung product-descriptions.md";
  source.setAttribute("aria-label", "Nội dung product-descriptions.md");
  source.value = bundledMarkdown;
  const preview = document.createElement("button");
  preview.type = "button";
  preview.textContent = "Xem trước";
  preview.disabled = true;
  const apply = document.createElement("button");
  apply.type = "button";
  apply.textContent = "Lưu thay đổi";
  apply.disabled = true;
  const close = document.createElement("button");
  close.type = "button";
  close.textContent = "Đóng";
  close.addEventListener("click", () => panel.remove());
  source.style.cssText = "display:block;width:100%;box-sizing:border-box;margin-bottom:10px;border:1px solid #6b7280;padding:5px";
  for (const control of [preview, apply, close]) {
    control.style.cssText = "padding:5px 8px;margin-right:6px;border:1px solid #6b7280;border-radius:4px";
  }
  panel.append(label, status, source, preview, apply, close);
  modal.append(panel);
  let plan = [];

  source.addEventListener("input", () => {
    plan = [];
    apply.disabled = true;
    preview.disabled = !source.value.trim();
    status.textContent = "Bấm Xem trước để đối chiếu với Meta.";
  });

  async function previewProducts() {
    plan = [];
    apply.disabled = true;
    preview.disabled = true;
    source.disabled = true;
    try {
      if (editor()) throw new Error("Đóng Edit product trước khi xem trước.");
      const markdown = source.value;
      const products = parseProducts(markdown);
      const rows = await loadRows();
      plan = getProductPlan(products, rows);
      const stamp = markdown.match(/\*\*(\d{2}\/\d{2}\/\d{4},? \d{2}:\d{2})/u)?.[1];
      console.table(plan.map(({ before, after }) => ({
        "Tên trên Meta": before.name,
        "Tên từ file": after.name,
        "Giá trên Meta": before.price,
        "Giá từ file": after.price,
        "Size trên Meta": sizeLines(before.description),
        "Size từ file": sizeLines(after.description),
        "Cần lưu": changedFields(before, after).join(", "),
      })));
      if (plan.some(item => changedFields(item.before, item.after).includes("Description"))) {
        console.info("Description trước và sau", plan.filter(item => item.before.description !== item.after.description)
          .map(item => ({ name: item.before.name, before: item.before.description, after: item.after.description })));
      }
      status.textContent = "Đã đối chiếu 23 thẻ. " +
        (plan.length ? plan.length + " thẻ cần cập nhật. Chi tiết trong Console." : "Tên, giá và mô tả đã khớp.") +
        (stamp ? " Kho kiểm lúc " + stamp + "." : "");
      apply.disabled = plan.length === 0;
    } catch (error) {
      status.textContent = error.message;
      console.error(error);
    } finally {
      source.disabled = false;
      preview.disabled = false;
    }
  }
  preview.addEventListener("click", previewProducts);

  apply.addEventListener("click", async () => {
    const changes = plan;
    plan = [];
    let saved = 0;
    apply.disabled = true;
    close.disabled = true;
    preview.disabled = true;
    source.disabled = true;
    try {
      if (editor()) throw new Error("Đóng Edit product trước khi cập nhật.");
      for (const [index, item] of changes.entries()) {
        status.textContent = (index + 1) + "/" + changes.length + " " + item.before.name;
        await saveProduct(item);
        saved++;
      }
      status.textContent = "Đã lưu và đối chiếu lại " + saved + " thẻ.";
    } catch (error) {
      status.textContent = "Đã xác minh " + saved + " lượt lưu. Dừng tại " + status.textContent +
        ". " + error.message + " Hãy xem lại thẻ đó rồi bấm Xem trước lại.";
      console.error(error);
    } finally {
      source.disabled = false;
      preview.disabled = false;
      close.disabled = false;
    }
  });
  if (bundledMarkdown) void previewProducts();
})();
