(() => {
  "use strict";

  // Dán toàn bộ file vào Console của tab Meta Business Agent đang mở Products.
  const catalogName = "Products for Giày Đá Bóng - Yêu Bóng Đá Shop";
  const panelId = "ybds-description-sync";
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
    throw new Error("Bảng đồng bộ Description đang mở.");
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

  function parseDescriptions(markdown) {
    const descriptions = new Map();
    let model = "";
    for (const section of markdown.replace(/\r\n/g, "\n").split(/(?=^#{2,3} )/m)) {
      const [heading, ...lines] = section.split("\n");
      if (heading.startsWith("## ")) model = heading.slice(3).trim();
      if (!heading.startsWith("### ")) continue;
      const body = normalize(lines.join("\n"));
      if (!body.startsWith("📏 Size còn hàng:") || body.length >= 1000) {
        throw new Error("Description hoặc dòng size không hợp lệ tại " + heading.slice(4));
      }
      for (const color of heading.slice(4).split(" / ")) {
        const key = draftKey(model, color);
        if (descriptions.has(key)) throw new Error("Màu trùng trong file " + model + " / " + color);
        descriptions.set(key, body);
      }
    }
    if (descriptions.size !== titles.length) throw new Error("File phải có đủ mô tả cho 23 thẻ.");
    return descriptions;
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

  async function saveDescription(item) {
    const current = readRows(getCatalog().table).get(item.name);
    if (!current || current.price !== item.price) throw new Error("Tên hoặc giá đã thay đổi sau khi xem trước.");
    if (current.description === item.after) return false;
    if (current.description !== item.before) throw new Error("Description đã thay đổi sau khi xem trước.");

    const editButton = button(current.row, "Edit");
    editButton.scrollIntoView({ block: "center" });
    editButton.click();
    const dialog = await waitFor(editor, "mở Edit product");
    const nameInput = field(dialog, "Name");
    const priceInput = field(dialog, "Price");
    const description = field(dialog, "Description");
    if (!(description instanceof HTMLTextAreaElement) ||
        normalize(nameInput.value) !== item.name ||
        normalize(priceInput.value) !== item.price ||
        normalize(description.value) !== item.before) {
      throw new Error("Nội dung trong Edit product khác bản xem trước.");
    }

    const setValue = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, "value").set;
    setValue.call(description, item.after);
    description.dispatchEvent(new Event("input", { bubbles: true }));
    const save = button(dialog, "Save");
    if (save.matches(":disabled,[aria-disabled=true]") || normalize(description.value) !== item.after) {
      throw new Error("Meta chưa nhận nội dung Description mới.");
    }
    save.click();
    await waitFor(() => {
      if (editor()) return false;
      const saved = readRows(getCatalog().table).get(item.name);
      return saved?.price === item.price && saved.description === item.after;
    }, "xác minh Meta đã lưu Description", 15000);
    return true;
  }

  const { modal } = getCatalog();
  if (editor()) throw new Error("Quay về bảng Products bằng Cancel rồi chạy lại script.");

  const panel = document.createElement("section");
  panel.id = panelId;
  panel.style.cssText = "position:fixed;top:12px;right:12px;z-index:2147483647;max-width:min(390px,90vw);padding:12px;background:#fff;color:#151515;border:1px solid #6b7280;border-radius:8px;font:14px system-ui;box-shadow:0 4px 16px #0004";
  const label = document.createElement("strong");
  label.textContent = "Đồng bộ Description";
  const status = document.createElement("p");
  status.setAttribute("role", "status");
  status.textContent = "Dán toàn bộ nội dung product-descriptions.md.";
  const source = document.createElement("textarea");
  source.rows = 3;
  source.spellcheck = false;
  source.placeholder = "Dán nội dung product-descriptions.md";
  source.setAttribute("aria-label", "Nội dung product-descriptions.md");
  const preview = document.createElement("button");
  preview.type = "button";
  preview.textContent = "Xem trước";
  preview.disabled = true;
  const apply = document.createElement("button");
  apply.type = "button";
  apply.textContent = "Lưu Description";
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

  preview.addEventListener("click", async () => {
    plan = [];
    apply.disabled = true;
    preview.disabled = true;
    source.disabled = true;
    try {
      if (editor()) throw new Error("Đóng Edit product trước khi xem trước.");
      const markdown = source.value;
      const descriptions = parseDescriptions(markdown);
      const rows = await loadRows();
      const changes = titles.map(([model, color, title]) => {
        const name = normalize(title);
        const row = rows.get(name);
        const after = descriptions.get(draftKey(model, color));
        if (!row || !after) throw new Error("Không đối chiếu được " + title);
        return { name, price: row.price, before: row.description, after };
      });
      plan = changes.filter(item => item.before !== item.after);
      const stamp = markdown.match(/\*\*(\d{2}\/\d{2}\/\d{4},? \d{2}:\d{2})/u)?.[1];
      console.table(plan.map(item => ({
        "Sản phẩm": item.name,
        "Size trên Meta": sizeLines(item.before),
        "Size từ file": sizeLines(item.after),
      })));
      status.textContent = "Đã đối chiếu 23 thẻ. " +
        (plan.length ? plan.length + " Description cần cập nhật. Chi tiết trong Console." : "Mô tả đã khớp.") +
        (stamp ? " Kho kiểm lúc " + stamp + "." : "");
      apply.disabled = plan.length === 0;
    } catch (error) {
      status.textContent = error.message;
      console.error(error);
    } finally {
      source.disabled = false;
      preview.disabled = false;
    }
  });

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
        status.textContent = (index + 1) + "/" + changes.length + " " + item.name;
        if (await saveDescription(item)) saved++;
      }
      status.textContent = "Đã kiểm tra " + changes.length + " thẻ. Đã lưu " + saved + " Description.";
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
})();
