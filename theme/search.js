const query = (new URLSearchParams(location.search).get("q") ?? "").trim();
const results = document.getElementById("search-results");
document.querySelector(".searchBox").value = query;

// Lets "isdestymas" match "išdėstymas".
const fold = (text) => text.toLowerCase().normalize("NFD").replace(/\p{M}/gu, "");

function excerpt(text, position, length) {
	const start = Math.max(0, position - 60);
	const mark = document.createElement("mark");
	mark.textContent = text.slice(position, position + length);
	return [start ? "…" : "", text.slice(start, position), mark, text.slice(position + length, position + length + 100), "…"];
}

async function search() {
	const pages = await (await fetch("search.json")).json();
	const needle = fold(query);
	const matches = pages
		.map((page) => ({ ...page, position: fold(page.text).indexOf(needle), inTitle: fold(page.title).includes(needle) }))
		.filter((page) => page.inTitle || page.position >= 0)
		.sort((a, b) => b.inTitle - a.inTitle);
	const list = document.createElement("ul");
	for (const page of matches) {
		const item = document.createElement("li");
		const link = document.createElement("a");
		link.href = page.url;
		link.textContent = page.title;
		item.append(link);
		if (page.position >= 0) item.append(document.createElement("br"), ...excerpt(page.text, page.position, needle.length));
		list.append(item);
	}
	const summary = document.createElement("p");
	summary.textContent = `Rasta puslapių: ${matches.length} („${query}“)`;
	results.replaceChildren(summary, list);
}

if (query) search();
